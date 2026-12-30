# [x] add_number(total) asks for a number and RETURNS the new total
# [x] main() has the loop: 1 add, 2 show total, 3 exit, else invalid
# [x] menu choice compared as text, so letters don't crash
# [x] main() is called at the bottom

def show_menu():
    print("1. add")
    print("2. show total")
    print("3. exit")

def add_number(total):
    num = int(input("enter a number: "))
    return num+total

def main():
    total = 0
    while True:
        show_menu()
        choice = input("choose: ")
        if choice == "1":
            total = add_number(total)      
        elif choice == "2":
            print(f"total: {total}") 
        elif choice == "3":
            print("exit")
            break
        else:
            print(f"{choice} is an invalid input")

main()