from datetime import datetime

def get_total(expenses):
    return sum(e.get("amount", 0) for e in expenses)

def category_totals(expenses):
    totals = {}
    for e in expenses:
        cat = e.get("category", "Other")
        totals[cat] = totals.get(cat, 0) + e.get("amount", 0)
    return totals

def biggest_expense(expenses):
    if not expenses:
        return None
    return max(expenses, key=lambda e: e.get("amount", 0))

def expenses_in_month(expenses, year, month):
    res = []
    for e in expenses:
        try:
            d = datetime.fromisoformat(e.get("date"))
        except Exception:
            continue
        if d.year == year and d.month == month:
            res.append(e)
    return res
