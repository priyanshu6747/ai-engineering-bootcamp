# [x] add a 4th line to notes.txt using "a" mode
# [x] the first 3 lines are NOT erased
# [x] read and print all 4 lines, numbered

# with open("notes.txt", "w", encoding="utf-8") as f:
#     f.write("hello my name is priyanshu\n")
#     f.write("I want to become an ai engineer\n")
#     f.write("I'll achieve my dreams anyhow\n")


with open("notes.txt","a", encoding="utf-8") as f:
    f.write("appending this statement\n")

with open("notes.txt","r", encoding="utf-8") as f:
   
   for i,line in enumerate(f,start=1):
       print(f"{i}. {line.strip()}")
