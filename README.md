# Python Expense Tracker

[![CI](https://github.com/Hemanthhemu7/python-expense-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/Hemanthhemu7/python-expense-tracker/actions/workflows/ci.yml)

A command-line Expense Tracker built with Python 3 to record, view, search, update, delete, summarize, and back up daily expenses using JSON file storage.

## Features

- Add, view, update, and delete expenses (with delete confirmation)
- Calculate total expenses and category-wise summaries (case-insensitive grouping, sorted highest first)
- Search expenses by category with clean formatted output
- Generate monthly expense reports (`YYYY-MM`)
- Export formatted reports to `expense_report.txt`
- Backup and restore expense data via `expenses_backup.json` (with validation & confirmation)
- Input validation (rejects non-numeric, negative, zero, `inf`, and `nan` amounts)
- Persistent UTF-8 JSON storage using script-relative paths

## Technologies Used

- Python 3 standard library (`json`, `math`, `shutil`, `pathlib`, `datetime`)
- JSON & TXT file handling

## Project Structure

```text
python-expense-tracker/
├── .github/workflows/ci.yml
├── tests/test_expense_tracker.py
├── expense_tracker.py
├── expenses.json
├── expenses_backup.json
├── expense_report.txt
├── LICENSE
└── README.md
```

## Run Locally

```bash
git clone https://github.com/Hemanthhemu7/python-expense-tracker.git
cd python-expense-tracker
python expense_tracker.py
```

No external packages are required — Python 3.8 or newer is sufficient.

## Run Tests

```bash
pip install pytest
python -m pytest -v
```

## Sample Expense Record

```json
{
    "date": "2026-12-08",
    "category": "Food",
    "amount": 100.0,
    "description": "Lunch"
}
```

## Author

**Hemanth M** — Final-year BCA Student, University of Mysore

- GitHub: [github.com/Hemanthhemu7](https://github.com/Hemanthhemu7)
- Portfolio: [hemanthhemu7.github.io](https://hemanthhemu7.github.io)

## License

This project is licensed under the [MIT License](LICENSE).
