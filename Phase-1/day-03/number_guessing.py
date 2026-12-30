import random

counter = 7
play = "y"
while play.lower()=="y":
    secret = random.randint(1, 100)
    while counter>0:
        num = int(input(f"you have {counter} chances\nchoose a number between 1 to 100: "))
        if num<1 or num>100:
            print("invalid! out of range")
            continue
        if num>secret:
            print("too high!")
        elif num<secret:
            print("too low!")
        elif num == secret:
            print(f"correct! u have answered in {7-counter+1} times")
            break
        counter-=1
          
    if counter == 0:
         print(f"you are out of tries answer is {secret}")   
    counter = 7
    play = input(f"wanna play again! enter y for yes/ n for no: ")
    if play == "n":
        print("thanks playing!")
 
