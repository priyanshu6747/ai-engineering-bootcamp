# [x] class Task with __init__(self, title) -> stores title, and done = False (not a parameter!)
# [x] method mark_done(self) -> sets done to True
# [x] method display(self) -> RETURNS "[ ] title" or "[x] title"
# [x] test: create 2 tasks, mark only the first done, print display() of both
# [x] expected output:
#     [x] learn OOP
#     [ ] push to github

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


t1 = Task("learn OOP")
t1.mark_done()
t2 = Task("push to github")
print(t1.display())
print(t2.display())