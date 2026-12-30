# [x] is_even(n) returns True or False
# [x] call it on 3 numbers and print the results
def is_even(n):
    if n%2==0:
        return True
    else:
        return False
    
   
for n in [2,3,4]:
    if is_even(n):
        print(f"{n} is even")
    else:
        print(f"{n} is odd")