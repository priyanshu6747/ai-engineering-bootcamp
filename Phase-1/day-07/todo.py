import json
from pathlib import Path
FILE = Path(__file__).parent / "tasks.json"

def load_tasks():
    try:
        with open(FILE,"r",encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE,"w",encoding="utf-8") as f:
        json.dump(tasks,f,indent=2)

def add_task(tasks):
    title = input("task: ").strip()
    if not title:
        print("tasks can't be empty!")
    else :
        tasks.append({"title":title,"done":False})
        save_tasks(tasks)
        print("task added!!")

def show_tasks(tasks):
    if not tasks:
        print("no tasks yet!")
    else:
        for i,task in enumerate(tasks,start=1):
            if task["done"]:
                print(f"{i}. [x] {task['title']}")
            else:
                print(f"{i}. [ ] {task['title']}")

def get_number(prompt):
    while True:
        try:
            return int(input(prompt))       
        except ValueError:
            print("Enter a number")

def mark_done(tasks):
    if not tasks:
        print("no tasks yet!")
    else:
        show_tasks(tasks)
        num = get_number("Number to mark done: ")
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"]=True
            save_tasks(tasks)
            print(f"marked done: {tasks[num-1]['title']}")
        else:
            print("Invalid number")

def delete_task(tasks):
    if not tasks:
            print("no tasks yet!")
    else:
        show_tasks(tasks)
        num = get_number("Number to delete : ")
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num-1)
            print(f"Deleted: {removed['title']}")
            save_tasks(tasks)
        else:
            print("Invalid number")
        

def main():
    tasks = load_tasks()
    while True:
        print("1 Add")
        print("2 List")
        print("3 Marks done")
        print("4 Delete")
        print("5 Quit")

        choice = input("choose: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("bye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

