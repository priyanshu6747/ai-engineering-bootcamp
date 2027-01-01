# [x] class TodoList: __init__(self) -> self.tasks = []
# [x] add(self, title) -> append a Task(title) object to self.tasks
# [x] show(self) -> if empty print "No tasks yet", else print "1. [ ] title" lines
#     (hint: enumerate + each task's display() - reuse it, don't rewrite it!)
# [x] mark_done(self, num) -> if 1 <= num <= len: call that task's mark_done(), else print "Invalid number"
# [x] test:
#     todo = TodoList()
#     todo.show()                  -> No tasks yet
#     todo.add("learn OOP")
#     todo.add("push to github")
#     todo.mark_done(1)
#     todo.mark_done(9)            -> Invalid number
#     todo.show()                  -> 1. [x] learn OOP
#                                     2. [ ] push to github


class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def mark_done(self):
        self.done = True

    def display(self):
        if self.done:
            return f"[x] {self.title}"
        else:
            return f"[ ] {self.title}"
        

class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        self.tasks.append(Task(title))
    def show(self):
        if not self.tasks:
            print("no tasks yet!")
        else :
            for i,t in enumerate(self.tasks,start=1):
                print(f"{i}. {t.display()}")
    def mark_done(self, num):
        if 1<= num <= len(self.tasks):
            self.tasks[num-1].mark_done()
            print(f"marked done! task {num}")
        else:
            print(f"{num} is Invalid number!")


todo = TodoList()
todo.show()                  
todo.add("learn OOP")
todo.add("push to github")
todo.mark_done(1)
todo.mark_done(9)            
todo.show()   
