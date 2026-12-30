sentence = input("enter a string: ")

count = 0
for letter in sentence:
    if letter.lower() in "aeiou":
        count+=1

print(f"there are {count} vowels in this string")