# FinanceFlow

A command-line personal finance management system built with Python and SQLite.

FinanceFlow helps users manage personal finances by recording income and expenses, tracking balances, organizing transactions, and generating financial reports.

## Features

- Register income and expenses.
- Organize transactions by category.
- View current financial balance.
- List transaction history.
- Edit and delete transactions.
- Search transactions by type and category.
- Filter transactions by date period.
- Generate monthly financial summaries.
- Generate expense reports by category.
- Display financial charts directly in the terminal.
- Export transactions to CSV.
- Store financial data locally using SQLite.
- Validate user input and monetary values.
- Run automated tests using Python's `unittest` framework.

## Technologies

- **Python 3.10+**
- **SQLite**
- **CSV**
- **unittest**
- **Git and GitHub**

## Screenshots

### Transaction Registration

![Transaction Registration - Step 1](screenshots/transaction-registration-1.png)

![Transaction Registration - Step 2](screenshots/transaction-registration-2.png)

### Monthly Financial Summary
![Monthly Financial Summary](screenshots/monthly-summary.png)

### Financial Chart
![Financial Chart](screenshots/financial-chart.png)


## Project Structure

```text
FinanceFlow/
├── tests/
│   ├── test_database.py
│   ├── test_export.py
│   ├── test_charts.py
│   └── test_formatting.py
├── exports/
├── .gitignore
├── main.py
├── database.py
├── transactions.py
├── reports.py
├── export.py
├── charts.py
├── formatting.py
└── README.md
```

## Requirements

- Python 3.10 or higher.
- No external Python packages are required.

## Installation and Usage

1. Clone the repository:

```bash
git clone https://github.com/WevertonGustavo/FinanceFlow.git
```

2. Navigate to the project directory:

```bash
cd FinanceFlow
```

3. Run the application:

```bash
python main.py
```

The SQLite database is created automatically when the application starts.

## Running Tests

Run the automated test suite with:

```bash
python -m unittest discover -s tests -v
```

The project currently includes **20 automated tests** covering database operations, CSV export, financial charts, and monetary formatting.

## Data Handling

- Financial values are stored as integer cents to avoid floating-point precision issues.
- SQLite is used for local data persistence.
- CSV exports are saved in the `exports/` directory.
- The database and generated export files are excluded from version control.

## Project Status

**Version 1.0.0 — Initial release**

The core features are implemented, and the automated test suite is passing.

## Author

**Weverton Gustavo**

GitHub: [@WevertonGustavo](https://github.com/WevertonGustavo)