from file_manager import load_expenses, save_expenses
from calculations import get_total, category_totals, biggest_expense, expenses_in_month
from utils import parse_amount, parse_date, pretty_print_expenses
from datetime import datetime

def add_expense(expenses):
    while True:
        amt = input("Enter amount (e.g. 150.50): ").strip()
        amt_val = parse_amount(amt)
        if amt_val is None:
            print("Invalid amount. Try again.")
        else:
            break
    category = input("Enter category (Food, Travel, etc.): ").strip() or "Other"
    while True:
        date_input = input("Date (YYYY-MM-DD) (press Enter for today): ").strip()
        if date_input == "":
            date = datetime.today().date().isoformat()
            break
        parsed = parse_date(date_input)
        if parsed is None:
            print("Invalid date format. Try YYYY-MM-DD or DD-MM-YYYY.")
        else:
            date = parsed
            break
    description = input("Short description: ").strip()
    expenses.append({
        "amount": amt_val,
        "category": category,
        "date": date,
        "description": description
    })
    save_expenses(expenses)
    print("Expense added!\n")

def view_all(expenses):
    pretty_print_expenses(expenses)

def monthly_report(expenses):
    year = int(input("Year (e.g. 2025): "))
    month = int(input("Month number (1-12): "))
    em = expenses_in_month(expenses, year, month)
    pretty_print_expenses(em)
    print("Total:", get_total(em))
    print("By category:", category_totals(em))

def summary(expenses):
    print("Total spend:", get_total(expenses))
    print("By category:", category_totals(expenses))
    big = biggest_expense(expenses)
    if big:
        print("Biggest expense:", big)

def delete_expense(expenses):
    view_all(expenses)
    idx = input("Enter index of expense to delete (or press Enter to cancel): ").strip()
    if not idx:
        return
    try:
        i = int(idx)
        removed = expenses.pop(i)
        save_expenses(expenses)
        print("Removed:", removed)
    except Exception:
        print("Invalid index.")

def main():
    expenses = load_expenses()
    while True:
        print("\n=== Smart Expense Tracker ===")
        print("0. Exit")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Monthly report")
        print("4. Summary")
        print("5. Delete expense (by index)")
        choice = input("Choose option: ").strip()
        if choice == "0":
            break
        elif choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all(expenses)
        elif choice == "3":
            monthly_report(expenses)
        elif choice == "4":
            summary(expenses)
        elif choice == "5":
            delete_expense(expenses)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
