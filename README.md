# FinanceFlow

A personal finance management system built with Python and SQLite.

FinanceFlow is a command-line application designed to help users manage their personal finances by recording income and expenses, tracking balances, organizing transactions, and generating financial reports.

## Features

- Register income and expenses.
- Categorize financial transactions.
- Check current financial balance.
- List transaction history.
- Edit and delete transactions.
- Search transactions by type and category.
- Filter transactions by date period.
- Export transactions to CSV.
- Generate monthly financial summaries.
- Generate expense reports by category.
- Display financial charts directly in the terminal.
- Store financial data using SQLite.
- Validate monetary values and user input.
- Automated tests using Python's unittest framework.

## Technologies

- Python
- SQLite
- CSV
- unittest
- Git and GitHub

## Project Structure

```text
FinanceFlow/
├── tests/
│   ├── test_database.py
│   ├── test_export.py
│   └── test_charts.py
├── exports/
├── .gitignore
├── main.py
├── database.py
├── transactions.py
├── reports.py
├── export.py
├── charts.py
└── README.md
```

## Requirements

- Python 3.10 or higher.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/WevertonGustavo/FinanceFlow.git
```

2. Enter the project directory:

```bash
cd FinanceFlow
```

3. Run the application:

```bash
python main.py
```

## Running Tests

To execute the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Database

FinanceFlow uses SQLite to store transactions locally.

The database is created automatically when the application starts.

Financial values are stored as integer cents to avoid floating-point precision issues.

## Project Status

Active development.

## Author

**Weverton Gustavo**

GitHub: [@WevertonGustavo](https://github.com/WevertonGustavo)