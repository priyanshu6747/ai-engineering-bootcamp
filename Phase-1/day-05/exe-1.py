# [x] write 3 lines to notes.txt (use "w" and encoding="utf-8")
# [x] read the file back
# [x] print each line with a number in front, e.g. "1. First line"
# [x] use enumerate and .strip() (no blank gaps between lines)

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("hello my name is priyanshu\n")
    f.write("I want to become an ai engineer\n")
    f.write("I'll achieve my dreams anyhow\n")

with open("notes.txt","r", encoding="utf-8") as f:
    text = f.read()

with open("notes.txt","r", encoding="utf-8") as f:
   
   for i,line in enumerate(f,start=1):
       print(f"{i}. {line.strip()}")


