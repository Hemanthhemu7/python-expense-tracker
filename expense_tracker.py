"""Python Expense Tracker (CLI)

Command-line expense manager supporting CRUD operations, category summaries,
monthly reports, TXT export, and JSON backup/restore.
"""

import json
import math
import shutil
from datetime import date, datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "expenses.json"
BACKUP_FILE = BASE_DIR / "expenses_backup.json"
REPORT_FILE = BASE_DIR / "expense_report.txt"


def load_json_list(path):
    """Load and validate a JSON list from disk."""
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            return [item for item in data if isinstance(item, dict)]
        print(f"Invalid data format in {path.name}.")
        return None
    except (json.JSONDecodeError, OSError):
        print(f"Could not read {path.name}.")
        return None


def load_expenses():
    data = load_json_list(DATA_FILE)
    return data if data is not None else []


expenses = load_expenses()


def save_expenses():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)
        return True
    except OSError:
        print("Error saving expenses.")
        return False


def validate_amount(value):
    try:
        amount = float(value)
        if not math.isfinite(amount) or amount <= 0:
            return None
        return round(amount, 2)
    except ValueError:
        return None


def print_expense(expense, index=None):
    header = f"\nExpense {index}" if index is not None else ""
    if header:
        print(header)
    print(f"  Date       : {expense.get('date', 'N/A')}")
    print(f"  Category   : {expense.get('category', 'N/A')}")
    print(f"  Amount     : Rs. {float(expense.get('amount', 0)):.2f}")
    print(f"  Description: {expense.get('description', '')}")


def add_expense():
    print("\n--- Add Expense ---")
    category = input("Enter category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    amount = validate_amount(input("Enter amount: ").strip())
    if amount is None:
        print("Please enter a valid positive number.")
        return

    description = input("Enter description: ").strip()
    expense = {
        "date": str(date.today()),
        "category": category,
        "amount": amount,
        "description": description,
    }
    expenses.append(expense)

    if save_expenses():
        print("Expense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print_expense(expense, index)


def total_expenses():
    total = sum(float(e.get("amount", 0)) for e in expenses)
    print(f"\nTotal Expenses: Rs. {total:.2f}")


def search_expense():
    category = input("Enter category to search: ").strip().lower()
    if not category:
        print("Category cannot be empty.")
        return

    matches = [
        expense for expense in expenses
        if str(expense.get("category", "")).strip().lower() == category
    ]

    if not matches:
        print("No expenses found in this category.")
        return

    print(f"\n--- Expenses in '{category}' ---")
    for index, expense in enumerate(matches, start=1):
        print_expense(expense, index)


def delete_expense():
    view_expenses()
    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to delete: ").strip())
        if not 1 <= number <= len(expenses):
            print("Invalid expense number.")
            return

        target = expenses[number - 1]
        confirm = input(
            f"Delete '{target.get('category', 'N/A')}' (Rs. {float(target.get('amount', 0)):.2f})? (yes/no): "
        ).strip().lower()

        if confirm not in ("yes", "y"):
            print("Delete cancelled.")
            return

        removed = expenses.pop(number - 1)
        if save_expenses():
            print(f"Deleted: {removed.get('category', 'N/A')} - Rs. {float(removed.get('amount', 0)):.2f}")
    except ValueError:
        print("Please enter a valid number.")


def update_expense():
    view_expenses()
    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to update: ").strip())
        if not 1 <= number <= len(expenses):
            print("Invalid expense number.")
            return

        expense = expenses[number - 1]
        print("Leave a field empty to keep its current value.")

        category = input(f"New category ({expense.get('category', 'N/A')}): ").strip()
        amount_text = input(f"New amount ({expense.get('amount', 0)}): ").strip()
        description = input(f"New description ({expense.get('description', '')}): ").strip()

        if category:
            expense["category"] = category

        if amount_text:
            amount = validate_amount(amount_text)
            if amount is None:
                print("Invalid amount. Update cancelled.")
                return
            expense["amount"] = amount

        if description:
            expense["description"] = description

        if save_expenses():
            print("Expense updated successfully!")
    except ValueError:
        print("Please enter a valid number.")


def monthly_report():
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid format. Use YYYY-MM, e.g. 2026-12.")
        return

    monthly = [
        e for e in expenses
        if str(e.get("date", "")).startswith(month)
    ]

    if not monthly:
        print("No expenses found for this month.")
        return

    print(f"\n--- Monthly Report: {month} ---")
    for expense in monthly:
        print(f"  {expense.get('date', 'N/A')} | {expense.get('category', 'N/A')} - Rs. {float(expense.get('amount', 0)):.2f}")

    total = sum(float(e.get("amount", 0)) for e in monthly)
    print(f"Monthly Total: Rs. {total:.2f}")


def export_report():
    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write("EXPENSE TRACKER REPORT\n")
            file.write("======================\n\n")

            for index, expense in enumerate(expenses, start=1):
                file.write(f"{index}. Date: {expense.get('date', 'N/A')}\n")
                file.write(f"   Category: {expense.get('category', 'N/A')}\n")
                file.write(f"   Amount: Rs. {float(expense.get('amount', 0)):.2f}\n")
                file.write(f"   Description: {expense.get('description', '')}\n\n")

            total = sum(float(e.get("amount", 0)) for e in expenses)
            file.write(f"Total Expenses: Rs. {total:.2f}\n")

        print(f"Report exported to {REPORT_FILE.name}")
    except OSError:
        print("Error exporting report.")


def category_summary():
    summary = {}
    labels = {}

    for expense in expenses:
        raw_category = str(expense.get("category", "Other")).strip() or "Other"
        key = raw_category.lower()
        labels.setdefault(key, raw_category)
        summary[key] = summary.get(key, 0.0) + float(expense.get("amount", 0))

    if not summary:
        print("No expenses available.")
        return

    print("\n--- Category Summary ---")
    for key, amount in sorted(summary.items(), key=lambda item: item[1], reverse=True):
        print(f"  {labels[key]}: Rs. {amount:.2f}")


def backup_expenses():
    try:
        if not save_expenses():
            print("Backup cancelled because expenses could not be saved.")
            return
        shutil.copy(DATA_FILE, BACKUP_FILE)
        print(f"Backup created: {BACKUP_FILE.name}")
    except OSError:
        print("Backup failed.")


def restore_expenses():
    global expenses
    if not BACKUP_FILE.exists():
        print("Backup file not found.")
        return

    backup_data = load_json_list(BACKUP_FILE)
    if backup_data is None:
        print("Restore cancelled: backup file is invalid.")
        return

    confirm = input(
        f"Restore {len(backup_data)} record(s) from {BACKUP_FILE.name}? This overwrites current expenses. (yes/no): "
    ).strip().lower()
    if confirm not in ("yes", "y"):
        print("Restore cancelled.")
        return

    try:
        shutil.copy(BACKUP_FILE, DATA_FILE)
        expenses = backup_data
        print("Expenses restored successfully!")
    except OSError:
        print("Restore failed.")


def main():
    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search by Category")
        print("5. Update Expense")
        print("6. Delete Expense")
        print("7. Monthly Report")
        print("8. Category Summary")
        print("9. Export TXT Report")
        print("10. Backup Expenses")
        print("11. Restore Expenses")
        print("12. Exit")
        print("=====================================")

        choice = input("Enter your choice (1-12): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            search_expense()
        elif choice == "5":
            update_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            monthly_report()
        elif choice == "8":
            category_summary()
        elif choice == "9":
            export_report()
        elif choice == "10":
            backup_expenses()
        elif choice == "11":
            restore_expenses()
        elif choice == "12":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter 1-12.")


if __name__ == "__main__":
    main()
