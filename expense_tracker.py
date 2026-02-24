import argparse
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expenses(description, amount, category="General"):
    if amount <= 0:
        print("Error: Amount must be greater than zero")
        return
    
    expenses = load_expenses()
    new_id = (expenses[-1]['id'] + 1) if expenses else 1

    new_expenses = {
        "id" : new_id,
        "date" : datetime.now().strftime("%Y-%m-%d"),
        "description" : description,
        "amount" : amount,
        "category" : category
    }

    expenses.append(new_expenses)
    save_expenses(expenses)
    print(f"Expense added successfully (ID: {new_id})")

def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found")
        return
    
    print(f"{'ID':<5} {'Date':<12} {'Description':<20} {'Amount':<10} {'Category':<10}")
    print("-" * 60)
    for exp in expenses:
        print(f"{exp['id']:<5} {exp['date']:<12} {exp['description']:<20} ${exp['amount']:<9} {exp.get('category', 'N/A'):<10}")

def delete_expenses(expense_id):
    expenses = load_expenses()
    filtered_expenses = [exp for exp in expenses if exp['id'] != expense_id]

    if len(filtered_expenses) == len(expenses):
        print(f"Expense with ID {expense_id} not found")
        return
    
    save_expenses(filtered_expenses)
    print(f"Expense {expense_id} deleted successfully")

def summary_expenses(month=None):
    expenses = load_expenses()
    if not expenses:
        print("Total summary: $0")
        return

    if month:
        if not (1 <= month <= 12):
            print("Error: Month must be between 1 and 12")
            return
        
        current_year = datetime.now().year
        filtered_expenses = [
            exp for exp in expenses 
            if datetime.strptime(exp['date'], "%Y-%m-%d").month == month 
            and datetime.strptime(exp['date'], "%Y-%m-%d").year == current_year
        ]
        
        total = sum(exp['amount'] for exp in filtered_expenses)
        month_name = datetime(current_year, month, 1).strftime("%B")
        print(f"Total summary for {month_name}: ${total}")
    else:
        total = sum(exp['amount'] for exp in expenses)
        print(f"Total summary: ${total}")

def main():
    parser = argparse.ArgumentParser(description="Expense Tracker")
    parser.add_argument("command", choices=["add", "list", "delete", "summary"], help="Command to execute")
    parser.add_argument("--description", help="Expense description (for add)")
    parser.add_argument("--amount", type=float, help="Expense amount (for add)")
    parser.add_argument("--category", default="General", help="Expense category (for add)")
    parser.add_argument("--id", type=int, help="Expense ID (for delete)")
    parser.add_argument("--month", type=int, help="Month (1-12) to filter summary")
    
    args = parser.parse_args()
    
    if args.command == "add":
        if not args.description or not args.amount:
            print("Error: --description and --amount are required for add command")
            return
        add_expenses(args.description, args.amount, args.category)
    elif args.command == "list":
        list_expenses()
    elif args.command == "delete":
        if not args.id:
            print("Error: --id is required for delete command")
            return
        delete_expenses(args.id)
    elif args.command == "summary":
        summary_expenses(args.month)

if __name__ == "__main__":
    main()
