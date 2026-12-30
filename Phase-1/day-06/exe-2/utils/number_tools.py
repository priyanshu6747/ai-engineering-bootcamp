def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("enter a valid number")
    

