name = input("enter your name: ")
maths = float(input("enter your marks u got in maths: "))
physics = float(input("enter your marks u got in physics: "))
chemistry = float(input("enter your marks u got in chemistry: "))

report = { "name":name , "marks":{"maths":maths, "physics":physics, "chemistry":chemistry}}

markss = report["marks"].values()
total = sum(markss)
average = total/len(markss)
highest = max(maths,physics,chemistry)
lowest = min(maths,physics,chemistry)
print(f"name: {report["name"]}")
print(f"total: {total:.2f}")
print(f"average: {average:.2f}")
print(f"highest: {highest:.2f}")
print(f"lowest: {lowest:.2f}")
