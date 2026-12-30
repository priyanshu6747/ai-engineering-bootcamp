nums = [12, 7, 25, 3, 18, 40, 9]

largest = nums[0]
smallest = nums[0]
total = 0
count = 0

for n in nums:
    if n > largest:
        largest = n
    if n < smallest:
        smallest = n
    if n > 10:
        count+=1
    total+=n

print(f"largest number is {largest}")
print(f"smallest number is {smallest}")
print(f"total. {total}")
print(f"{count} numbers are gretaer than 10")

