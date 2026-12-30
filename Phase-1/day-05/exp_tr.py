# [x] expenses are saved in expenses.json and loaded at start
# [x] each expense is a dict: amount, category, note
# [x] menu: 1 add, 2 list all, 3 total, 4 total per category, 5 delete, 6 quit
# [x] amount input never crashes on letters (use get_number)
# [x] amount must be > 0
# [x] list shows numbered expenses, e.g.  1. ₹250.00  food  (lunch)
# [x] delete by number; invalid number doesn't crash
# [x] save after every add and delete
# [x] program starts fine even if expenses.json doesn't exist yet
# [x] built with functions; main() at the bottom

import json

FILE = "expenses.json"   # one place for the file name, used everywhere


# ---------- saving and loading ----------

def load_expenses():
    """Read all expenses from the file. No file yet means an empty list."""
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []                       # first run: nothing saved yet


def save_expenses(expenses):
    """Write the WHOLE list to the file ("w" replaces the old content)."""
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, indent=2)


# ---------- input helper ----------

def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That's not a valid number, try again.")


# ---------- features ----------

def add_expense(expenses):
    """Ask for one expense, add it to the list, save."""
    while True:                          # amount must be more than 0
        amount = get_number("Amount: ")
        if amount > 0:
            break
        print("Amount must be more than 0.")

    category = input("Category: ").strip().lower()   # "Food " and "food" become the same
    note = input("Note: ").strip()

    expenses.append({"amount": amount, "category": category, "note": note})
    save_expenses(expenses)
    print("Expense added!")


def show_expenses(expenses):
    """Print every expense with a number in front."""
    if not expenses:
        print("No expenses yet.")
        return
    for i, item in enumerate(expenses, start=1):
        print(f"{i}. ₹{item['amount']:.2f}  {item['category']}  ({item['note']})")


def total(expenses):
    """Return the sum of all amounts."""
    return sum(item["amount"] for item in expenses)


def total_per_category(expenses):
    """Return a dict like {"food": 330.0, "travel": 60.0}."""
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]
    return totals


def delete_expense(expenses):
    """Show the list, ask which number to delete, remove it, save."""
    if not expenses:
        print("Nothing to delete.")
        return
    show_expenses(expenses)
    number = int(get_number("Number to delete: "))   # user types 2
    index = number - 1                                # list position 1
    if index < 0 or index >= len(expenses):
        print("Invalid number.")
        return
    removed = expenses.pop(index)
    save_expenses(expenses)
    print(f"Deleted: ₹{removed['amount']:.2f} {removed['category']} ({removed['note']})")

def highest_expense(expenses):
    if not expenses:
        print("list is empty")
        return
    by_amt=sorted(expenses, key=lambda a:a["amount"],reverse=True)
    print(f"highest ₹{by_amt[0]["amount"]} {by_amt[0]["category"]} ({by_amt[0]["note"]})")


# ---------- menu ----------

def main():
    expenses = load_expenses()          # load ONCE, at the start
    while True:
        print("\n1. Add expense")
        print("2. List all")
        print("3. Total")
        print("4. Total per category")
        print("5. Delete")
        print("6. Quit")
        print("7. highest expense")
        choice = input("Choose: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            print(f"Total spent: ₹{total(expenses):.2f}")
        elif choice == "4":
            per_category = total_per_category(expenses)
            if not per_category:
                print("No expenses yet.")
            for cat, amount in per_category.items():
                print(f"{cat}: ₹{amount:.2f}")
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Bye!")
            break
        elif choice == "7":
            highest_expense(expenses)

        else:
            print("Invalid choice.")


main()