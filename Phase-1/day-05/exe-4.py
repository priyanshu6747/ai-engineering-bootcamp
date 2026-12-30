# [x] get_number(prompt) written myself, not copied
# [x] keeps asking until a valid number is entered
# [x] returns the number as a float
# [x] catches only ValueError (no bare except)
# [x] tested by typing letters first, then a number

def get_num(prompt):
    while True:
        try:
            return float(input(prompt))
        
        except ValueError:
            print("that's not a valid number, try again")
        
             
num=get_num("enter a number: ")      
print(f"you entered {num}")
       
