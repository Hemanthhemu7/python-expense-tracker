"""Unit tests for v2.0 analytics module."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from analytics import budget_status, category_totals, export_expenses_csv, monthly_totals, summary_report

SAMPLE = [
    {"date": "2026-11-05", "category": "Food", "description": "Lunch", "amount": 250},
    {"date": "2026-11-12", "category": "Travel", "description": "Bus pass", "amount": 600},
    {"date": "2026-12-01", "category": "Food", "description": "Groceries", "amount": 950},
]


def test_category_and_monthly_totals():
    cats = category_totals(SAMPLE)
    assert cats["Food"] == 1200.0
    assert cats["Travel"] == 600.0
    assert list(cats.keys())[0] == "Food"

    months = monthly_totals(SAMPLE)
    assert months == {"2026-11": 850.0, "2026-12": 950.0}


def test_budget_status_levels():
    assert budget_status(SAMPLE, 3000)["status"] == "HEALTHY"
    assert budget_status(SAMPLE, 2000)["status"] == "WARNING"
    assert budget_status(SAMPLE, 1500)["status"] == "EXCEEDED"


def test_summary_and_csv_export():
    rep = summary_report(SAMPLE, monthly_budget=2500)
    assert rep["count"] == 3
    assert rep["total_spent"] == 1800.0
    assert rep["top_category"]["name"] == "Food"
    assert rep["budget"]["remaining"] == 700.0

    csv_text = export_expenses_csv(SAMPLE)
    assert "Date,Category,Description,Amount" in csv_text
    assert "Groceries" in csv_text
