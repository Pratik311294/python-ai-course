import json
from datetime import date
from pathlib import Path

FILE = Path("expenses.json")

def load_expenses():
    if FILE.exists():
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category (Food, Travel etc): ")
    note = input("Enter a note for the expense: ")
    expenses.append({
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "note": note
    })
    save_expenses(expenses)
    print("Expense added successfully.")

def list_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    for i,e in enumerate(expenses, start=1):
        print(f"{i}. Date: {e['date']} | Amount : {e['amount']} | Category: {e['category']} | Note: {e['note']}")

def show_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
        print(f"--{totals}")
    for category, total in totals.items():
        print(f"{category}: {total:.2f}")
    print(f"All: {sum(totals.values()):.2f}")

def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add  2. List  3. Totals  4. Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            list_expenses(expenses)
        elif choice == "3":
            show_totals(expenses)
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Please choose 1 to 4.")


main()