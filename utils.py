from datetime import datetime

def parse_amount(text):
    try:
        return float(text)
    except ValueError:
        return None

def parse_date(text):
    # Accept YYYY-MM-DD or try to parse common formats
    try:
        return datetime.fromisoformat(text).date().isoformat()
    except Exception:
        try:
            return datetime.strptime(text, "%d-%m-%Y").date().isoformat()
        except Exception:
            return None

def pretty_print_expenses(expenses):
    if not expenses:
        print("No expenses to show.")
        return
    print("-" * 60)
    print(f"{'Date':10} | {'Category':12} | {'Amount':8} | Description")
    print("-" * 60)
    for e in expenses:
        date = e.get("date", "")
        cat = e.get("category", "")
        amt = e.get("amount", 0)
        desc = e.get("description", "")
        print(f"{date:10} | {cat:12} | {amt:8.2f} | {desc}")
    print("-" * 60)
