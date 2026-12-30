# [x] sort students by name, A to Z
# [x] sort students by marks, lowest first
# [x] sort by marks highest first, print the topper's name

students = [
    {"name": "Aman", "marks": 78},
    {"name": "Riya", "marks": 92},
    {"name": "Karan", "marks": 85},
]

by_name = sorted(students, key=lambda s:s["name"])
print(by_name)

by_marks=sorted(students, key=lambda s:s["marks"])
print(by_marks)

by_highest=sorted(students, key=lambda s:s["marks"], reverse=True)
print(by_highest)
print(f"topper if {by_highest[0]["name"]}")
#these are list of dictionaries


#Sort by price, cheapest first, and print it.
#Print only the name of the most expensive product.
products = [
    {"name": "Laptop", "price": 55000},
    {"name": "Mouse", "price": 500},
    {"name": "Phone", "price": 20000},
]

by_price=sorted(products, key= lambda p:p["price"])
print(by_price)

by_price=sorted(products, key= lambda p:p["price"],reverse=True)

print(f"most expensive product is {by_price[0]["name"]}")