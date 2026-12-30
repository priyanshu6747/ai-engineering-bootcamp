# [x] expenses are saved in expenses.json and loaded at start
# [x] each expense is a dict: amount, category, note
# [x] menu: 1 add, 2 list all, 3 total, 4 total per category, 5 delete, 6 quit
# [x] amount input never crashes on letters (use get_number)
# [ ] amount must be > 0
# [ ] list shows numbered expenses, e.g.  1. ₹250.00  food  (lunch)
# [ ] delete by number; invalid number doesn't crash
# [ ] save after every add and delete
# [ ] program starts fine even if expenses.json doesn't exist yet
# [ ] built with functions; main() at the bottom

import json

expenses =[]

def save_expenses(expense):
    with open("expenses.json","w",encoding="utf-8") as f:
       json.dump(expense,f,indent=2)

def load_expenses():
    with open("expenses.json","r",encoding="utf-8") as f:
        loaded = json.load(f)
        return loaded

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))       
        except ValueError:
            print("that's not a valid number, try again")
        


def add():
    amount = get_number("amount: ")
    category = input("category: ")
    note = input("note: ")
    print("expense added!!")

    expenses.append({"amount":amount,"category":category,"note":note})
    save_expenses(expenses)

def list_all():
    with open("expenses.json","r",encoding="utf-8") as f:
        loaded = load_expenses()
        

        for index,item in enumerate(loaded,start=1):
            print(f"{index}. ₹{item["amount"]} {item["category"]} ({item["note"]})\n\n")
            
def total(expenses):
    total = 0
    for item in expenses:
        total+=item["amount"]
    return total


def menu():
    while True:
        print("1. add")
        print("2. list all")
        print("3. total")
        print("4. total per category")
        print("5. delete")
        print("6. quit")

        choose = input("choose: ")

        if choose == "1":
            add()
        elif choose == "2":
            list_all()
        elif choose == "3":
            tot = total(expenses)
            print(f"total amount is {tot} ")
        elif choose == "6":
            print("exit!")
            break

menu()