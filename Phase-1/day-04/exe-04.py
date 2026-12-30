#[x] test it with and without the second argument
#[x] and once with a keyword argument

def greet(name, greeting="hello"):
    print(f"{greeting}, dear {name} how are you? all good na!!")

greet("priyanshu")
greet("aaradhya","hiiiii")
greet(greeting = "kaisan baa", name="anguuri bhabhi")