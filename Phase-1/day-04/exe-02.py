#[]returns the grade letter including invalid.
#[]it must return not print.
#[] test it with 95, 80, 30 and 150.

def grade(marks):
    if marks > 100 or marks < 0:
        return "Invalid marks." 
    elif marks >= 90:
        return "A" 
    elif marks >= 75:
        return "B" 
    elif marks >= 60:
        return "C" 
    elif marks >= 40:
         return "D" 
    else :
        return "Fail" 

for n in [95, 80, 30, 150]:
    x = grade(n)
    print(f"marks: {n}, grade: {x}")