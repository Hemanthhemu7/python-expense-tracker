
import json
import shutil
from pathlib import Path
from datetime import date, datetime

# Project files
DATA_FILE = Path(__file__).resolve().parent / "expenses.json"
BACKUP_FILE = Path(__file__).resolve().parent / "expenses_backup.json"
REPORT_FILE = Path(__file__).resolve().parent / "expense_report.txt"

# Load expenses from JSON
def load_expenses():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        print("Invalid expense data format.")
        return []

    except (json.JSONDecodeError, OSError):
        print("Could not read expenses.json.")
        return []


expenses = load_expenses()


# Save expenses to JSON
def save_expenses():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)
        return True
    except OSError:
        print("Error saving expenses.")
        return False


# Validate expense amount
def validate_amount(value):
    try:
        amount = float(value)

        if amount <= 0:
            return None

        return amount

    except ValueError:
        return None


# Add expense
def add_expense():
    print("\n--- Add Expense ---")

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    amount = validate_amount(input("Enter amount: "))

    if amount is None:
        print("Please enter a valid positive amount.")
        return

    description = input("Enter description: ").strip()

    expense = {
        "date": str(date.today()),
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)

    if save_expenses():
        print("Expense added successfully!")


# View expenses
def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print("Date:", expense.get("date", "N/A"))
        print("Category:", expense.get("category", "N/A"))
        print("Amount: Rs.", expense.get("amount", 0))
        print("Description:", expense.get("description", ""))


# Calculate total expenses
def total_expenses():
    total = sum(float(e.get("amount", 0)) for e in expenses)
    print("\nTotal Expenses: Rs.", total)


# Search expense by category
def search_expense():
    category = input("Enter category to search: ").strip().lower()

    found = False

    for expense in expenses:
        if expense.get("category", "").lower() == category:
            print(expense)
            found = True

    if not found:
        print("No expenses found in this category.")


# Delete expense
def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)

            if save_expenses():
                print("Deleted:", removed)
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


# Update expense
def update_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to update: "))

        if not 1 <= number <= len(expenses):
            print("Invalid expense number.")
            return

        expense = expenses[number - 1]

        print("Leave a field empty to keep its current value.")

        category = input(
            f"New category ({expense['category']}): "
        ).strip()

        amount_text = input(
            f"New amount ({expense['amount']}): "
        ).strip()

        description = input(
            f"New description ({expense['description']}): "
        ).strip()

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


# Monthly report
def monthly_report():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid format. Use YYYY-MM, e.g. 2026-12.")
        return

    monthly = [
        e for e in expenses
        if e.get("date", "").startswith(month)
    ]

    if not monthly:
        print("No expenses found for this month.")
        return

    print("\n--- Monthly Report:", month, "---")

    for expense in monthly:
        print(
            expense.get("category"),
            "- Rs.",
            expense.get("amount")
        )

    total = sum(float(e.get("amount", 0)) for e in monthly)
    print("Monthly Total: Rs.", total)


# Export report to TXT file
def export_report():
    try:
        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write("EXPENSE TRACKER REPORT\n")
            file.write("======================\n\n")

            for index, expense in enumerate(expenses, start=1):
                file.write(
                    f"{index}. Date: {expense.get('date')}\n"
                )
                file.write(
                    f"   Category: {expense.get('category')}\n"
                )
                file.write(
                    f"   Amount: Rs. {expense.get('amount')}\n"
                )
                file.write(
                    f"   Description: {expense.get('description')}\n\n"
                )

            total = sum(
                float(e.get("amount", 0)) for e in expenses
            )

            file.write(f"Total Expenses: Rs. {total}\n")

        print("Report exported to expense_report.txt")

    except OSError:
        print("Error exporting report.")


# Category-wise summary
def category_summary():
    summary = {}

    for expense in expenses:
        category = expense.get("category", "Other")
        amount = float(expense.get("amount", 0))

        summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses available.")
        return

    print("\n--- Category Summary ---")

    for category, amount in summary.items():
        print(category, ": Rs.", amount)


# Backup expenses
def backup_expenses():
    try:
        save_expenses()
        shutil.copy(DATA_FILE, BACKUP_FILE)
        print("Backup created: expenses_backup.json")

    except OSError:
        print("Backup failed.")


# Restore expenses
def restore_expenses():
    global expenses

    if not BACKUP_FILE.exists():
        print("Backup file not found.")
        return

    try:
        shutil.copy(BACKUP_FILE, DATA_FILE)
        expenses = load_expenses()
        print("Expenses restored successfully!")

    except OSError:
        print("Restore failed.")


# Main menu
def main():
    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Update Expense")
        print("7. Monthly Report")
        print("8. Exit")
        print("9. Export TXT Report")
        print("10. Category Summary")
        print("11. Backup Expenses")
        print("12. Restore Expenses")
        print("====================================")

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
            delete_expense()

        elif choice == "6":
            update_expense()

        elif choice == "7":
            monthly_report()

        elif choice == "8":
            print("Thank you for using Expense Tracker!")
            break

        elif choice == "9":
            export_report()

        elif choice == "10":
            category_summary()

        elif choice == "11":
            backup_expenses()

        elif choice == "12":
            restore_expenses()

        else:
            print("Invalid choice. Please enter 1-12.")


if __name__ == "__main__":
    main()
