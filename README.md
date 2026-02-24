# Expense Tracker CLI

A lightweight Command Line Interface (CLI) application built with Python to help you track your daily expenses efficiently.

This project is part of the [roadmap.sh](https://roadmap.sh/projects/expense-tracker) projects library.

## Project Page

[https://github.com/Insoyntax/project-roadmapsh-ExpenseTracker](https://github.com/Insoyntax/project-roadmapsh-ExpenseTracker)

## Features

- **Add Expenses**: Record a new expense with a description, amount, and optional category.
- **List Expenses**: View all recorded expenses in an organized table.
- **Delete Expenses**: Remove an expense using its unique ID.
- **Summary**: Get a total summary of all expenses or filter by a specific month.

## Prerequisites

- Python 3.x installed on your system.

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Insoyntax/project-roadmapsh-ExpenseTracker.git
cd project-roadmapsh-ExpenseTracker
```

### 2. Usage Examples

#### Add an expense

```bash
python expense_tracker.py add --description "Lunch" --amount 20 --category "Food"
```

#### List all expenses

```bash
python expense_tracker.py list
```

#### Delete an expense

```bash
python expense_tracker.py delete --id 1
```

#### View total summary

```bash
python expense_tracker.py summary
```

#### View summary for a specific month (e.g., August)

```bash
python expense_tracker.py summary --month 8
```

## Data Storage

Expenses are automatically saved to `expenses.json` in the project directory.

---

_Developed as a learning project following the [roadmap.sh Expense Tracker](https://roadmap.sh/projects/expense-tracker) challenge._
