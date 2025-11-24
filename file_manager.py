import json
from pathlib import Path

FILE = Path("expenses.json")

def load_expenses():
    """Return list of expenses from JSON file. If file missing, return []"""
    if not FILE.exists():
        return []
    with FILE.open("r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_expenses(expenses):
    """Save list of expense dicts to JSON file."""
    with FILE.open("w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=4, ensure_ascii=False)
