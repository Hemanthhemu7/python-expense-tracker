# Python Expense Tracker

A Python-based Expense Tracker application designed to manage daily expenses efficiently. The application allows users to record, view, search, update, and delete expenses while maintaining financial records using JSON file storage.

## Project Overview

The Python Expense Tracker is a command-line application developed to simplify personal expense management. It provides features for tracking daily spending, organizing expenses by category, generating monthly reports, and managing backup records.

## Project Information

- Details                | Description
- Project Name           | Python Expense Tracker
- Developer              | Hemanth M
- Programming Language   | Python 3
- Application Type       | Desktop Command-Line Application
- Development Environment| Python IDLE / VS Code / PyCharm
- Data Storage           | JSON
- Project Category       | BCA Portfolio Project
- Project Status         | Completed

## Key Features

- Add New Expenses
- View All Expenses
- Search Expenses by Category
- Update Existing Expenses
- Delete Expense Records
- Calculate Total Expenses
- Generate Monthly Expense Reports
- Display Category-Wise Expense Summaries
- Export Expense Reports to TXT Files
- Backup Expense Data
- Restore Expense Data
- Input Validation
- Exception Handling
- Persistent JSON-Based Data Storage

## Technologies and Tools

Technology| Purpose
Python 3| Core Programming Language
JSON| Data Storage
File Handling| Reading and Writing Files
Datetime| Date and Time Management
Shutil| Backup and Restore Operations
Python IDLE| Python Development Environment
Visual Studio Code| Code Editing and Execution
PyCharm| Python IDE

## Development Environment

This project is designed for development and execution on a laptop or desktop computer.

## Supported Python IDEs and Code Editors:

- Python IDLE
- Visual Studio Code (VS Code)
- PyCharm Community Edition

## System Requirements

- Windows / Linux / macOS
- Python 3.x
- Minimum 4 GB RAM recommended
- Python-compatible IDE or code editor
- No external Python packages required for the features described

## Installation and Setup

1. Install Python

Download and install Python 3 from the official website:

https://www.python.org/downloads/

For Windows, enable the Add Python to PATH option during installation.

2. Clone the Repository

Open Command Prompt or the VS Code terminal:

git clone https://github.com/Hemanthhemu7/python-expense-tracker.git

3. Open the Project Folder

cd python-expense-tracker

4. Run Using Python IDLE

1. Open Python IDLE.
2. Select File → Open.
3. Open "expense_tracker.py".
4. Select Run → Run Module.
5. Start managing your expenses.

5. Run Using Visual Studio Code

1. Open Visual Studio Code.
2. Open the project folder.
3. Install the official Python extension.
4. Open "expense_tracker.py".
5. Click Run Python File.

6. Run Using Command Prompt

python expense_tracker.py

## Project Structure

python-expense-tracker/
│
├── expense_tracker.py
│
├── expenses.json
│
├── expenses_backup.json
│
├── expense_report.txt
│
└── README.md

## Data Management

The application uses JSON-based file storage to maintain expense records.

File Name| Description
expense_tracker.py| Main Python application
expenses.json| Stores expense records
expenses_backup.json| Stores backup expense data
expense_report.txt| Stores exported expense reports
README.md| Project documentation

Expense records remain stored locally even after the application is closed.

## Sample Expense Record

{
    "date": "2026-12-08",
    "category": "Food",
    "amount": 100,
    "description": "Lunch"
}

## Learning Outcomes

Through this project, I gained practical experience in:

- Python Programming Fundamentals
- Functions and Modular Programming
- Lists and Dictionaries
- JSON Data Management
- File Handling Operations
- Exception Handling
- Input Validation
- Date and Time Operations
- Data Backup and Restoration
- Report Generation

## Author

Hemanth M

BCA Student | Python Developer | Fresher

GitHub: https://github.com/Hemanthhemu7

Portfolio: https://hemanthhemu7.github.io

## Project Status

Completed – Python Expense Tracker

Developed as a Python portfolio project to demonstrate practical programming, file management, and data handling skills.

## License

This project is intended for educational and personal learning purposes.
