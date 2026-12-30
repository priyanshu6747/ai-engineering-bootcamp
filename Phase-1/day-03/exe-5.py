total = 0

while True :
    print("1. add")
    print("2. show total")
    print("3. exit")

    n = input("choose: ")
    if n=="1" :
        num = int(input("enter a number: "))
        total += num
    elif n=="2" :
        print(f"Total. {total}")
    elif n=="3" :
        print("exit")
        break
    else:
        print("invalid!")
    


