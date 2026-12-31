# Personal Finance Tracker

## Overview

A terminal-based income and expense transaction tracker utilising Python's sqlite3. The application allows users to add and remove transactions, as well as calculating financial summaries i.e. their overall balance. 

## Features
-Transactions can be either income or expense
-Transactions can be grouped by user-created categories
-Transactions can be deleted
-Overall income,expense and balance can be calculated
-Normalised database with rigid error checking and rollbacks to maintain data consistency
-Database contains foreign key relationships to maintain data integrity

## Technologies Used
Python 3 – Program logic and UI implementation.
SQLite – Relational database for persistent transaction and category storage.
unittest – Unit and integration testing.
unittest.mock – Simulating database functions and simulating user input during UI unit testing.

## Project Structure
```text
finance_tracker/
│
├── main.py                 # UI and application logic
├── database.py             # SQLite database initialisation and connections
├── transactions.py         # Adding, removing and fetching transactions
├── categories.py           # Fetching and creating categories
├── reports.py              # Calculate balance, income and expenses
│
├── .gitignore              # Files excluded from Git
├── README.md               # Project documentation
│
└── finance.db              # Local SQLite database (generated automatically)
```

## Installation
1. git clone https://github.com/tim20135/finance-tracker.git
2. cd finance-tracker
3. Run python main.py

## Usage
Main Menu Options

Add Income – Record an income transaction by entering an amount (in pence), date, and optional category and description.

Add Expense – Record an expense transaction using the same input format as income.

View Transactions – Display all recorded transactions, including their IDs, amounts, types, categories, descriptions and dates.

Delete Transaction – Remove an existing transaction using its unique transaction ID.

View Financial Summary – Calculate and display total income, total expenses and overall balance.

Manage Categories – View existing categories or create new categories to organise transactions.

Exit – Close the application.
------------------------------------------------------------------------------------------------------------------------------
Input Format

When adding a transaction, enter the required amount and date separated by a space:

5000 2026-12-31

Amounts must be entered in pence.

Dates must use the ISO format YYYY-MM-DD.

Category IDs and descriptions are optional.

For example, 5000 represents £50.00.

## Testing
The application includes an automated test suite built using Python's unittest framework, with unittest.mock used to simulate user input and emulate UI behaviour.

Running Tests

To run the complete test suite, execute the following command from the project directory:

python -m unittest discover -v

-----------------------------------------------------------------------------------------------------
Test Coverage

The test suite covers:

Transaction management: Adding, retrieving and deleting transactions, including input validation.
Category management: Creating and retrieving categories, including duplicate and empty category handling.
Financial calculations: Verifying total income, total expenses and overall balance.
Database integration: Testing complete transaction workflows and ensuring database consistency.