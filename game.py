import random

def check_win(user,comp):
    return(comp-user)%3
choices = ["snake","water","Gun"]
user = int(input("0 for snake, 1 for water, 2 for Gun: "))
comp = random.randint(0,2)
if user not in [0,1,2]:
    print("invalid input")
else:
    print(f"you chose: {choices[user]} | computer chose :{choices[comp]}")

    score =check_win(user,comp)

    if score == 0:
        print("match draw")
    elif score ==1:
        print("you lose")
    else:
        print("you win")
