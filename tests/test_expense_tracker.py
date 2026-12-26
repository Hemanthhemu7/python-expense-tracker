"""Automated tests for Python Expense Tracker."""

import json
import pytest

import expense_tracker as et


@pytest.fixture
def isolated_tracker(tmp_path, monkeypatch):
    data_file = tmp_path / "expenses.json"
    backup_file = tmp_path / "expenses_backup.json"
    report_file = tmp_path / "expense_report.txt"
    monkeypatch.setattr(et, "DATA_FILE", data_file)
    monkeypatch.setattr(et, "BACKUP_FILE", backup_file)
    monkeypatch.setattr(et, "REPORT_FILE", report_file)
    monkeypatch.setattr(et, "expenses", [])
    return data_file, backup_file, report_file


@pytest.mark.parametrize("raw,expected", [("100", 100.0), ("45.678", 45.68), ("0", None), ("-5", None), ("inf", None), ("nan", None), ("abc", None)])
def test_validate_amount(raw, expected):
    assert et.validate_amount(raw) == expected


def test_load_json_list_missing_and_invalid(tmp_path):
    missing = tmp_path / "missing.json"
    assert et.load_json_list(missing) == []

    bad = tmp_path / "bad.json"
    bad.write_text("{not valid json", encoding="utf-8")
    assert et.load_json_list(bad) is None

    not_list = tmp_path / "obj.json"
    not_list.write_text('{"a": 1}', encoding="utf-8")
    assert et.load_json_list(not_list) is None


def test_add_save_and_total(isolated_tracker, monkeypatch, capsys):
    data_file, _, _ = isolated_tracker
    inputs = iter(["Food", "120.5", "Lunch"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    et.add_expense()

    assert len(et.expenses) == 1
    assert data_file.exists()
    saved = json.loads(data_file.read_text(encoding="utf-8"))
    assert saved[0]["category"] == "Food"
    assert saved[0]["amount"] == 120.5

    et.total_expenses()
    assert "Rs. 120.50" in capsys.readouterr().out


def test_category_summary_case_insensitive_sorted(isolated_tracker, capsys):
    et.expenses.extend([
        {"date": "2026-12-01", "category": "Food", "amount": 100.0, "description": "Breakfast"},
        {"date": "2026-12-02", "category": "food", "amount": 50.0, "description": "Tea"},
        {"date": "2026-12-03", "category": "Travel", "amount": 250.0, "description": "Bus"},
    ])
    et.category_summary()
    out = capsys.readouterr().out
    assert out.index("Travel: Rs. 250.00") < out.index("Food: Rs. 150.00")


def test_export_backup_and_restore(isolated_tracker, monkeypatch):
    data_file, backup_file, report_file = isolated_tracker
    et.expenses.append({"date": "2026-12-10", "category": "Books", "amount": 300.0, "description": "Python guide"})

    et.export_report()
    assert report_file.exists()
    assert "Total Expenses: Rs. 300.00" in report_file.read_text(encoding="utf-8")

    et.backup_expenses()
    assert backup_file.exists()

    # Modify live list, then restore from backup
    et.expenses.clear()
    et.save_expenses()
    monkeypatch.setattr("builtins.input", lambda _: "yes")
    et.restore_expenses()
    assert len(et.expenses) == 1
    assert json.loads(data_file.read_text(encoding="utf-8"))[0]["category"] == "Books"
