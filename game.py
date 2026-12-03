import random

def check_win(user,comp):
    return(comp-user)%3

choices = ["snake", "water", "gun"]
user_score =0
comp_score =0
round_num =1

print("---snake water gun (Best of 3 Rounds) ---")

while round_num <= 3:
    print(f"\n Round {round_num}:")

    user = int(input("0 for snake,1 for water,2 for gun:"))
    if user not in [0,1,2]:
        print("Invalid input. Please choose 0, 1, or 2.")
        continue

    comp = random.randint(0,2)
    print(f"you chose :{choices[user]} | computer chose : {choices[comp]}")

    result = check_win(user,comp)
    if result == 1:
        print(" result: draw !")
    elif result == 2:
        print("result :you win!(+1 )")
        user_score += 1
    else:
        print("result : computer win ! (+1)")
        comp_score +=1
    round_num +=1

print("\n" +"="*30)
print(f"final score-> you : {user_score} | computer : {comp_score}")
if user_score > comp_score:
    print("you win the game !")
elif comp_score >user_score:
    print("computer win the game !")    
else:
    print("the game is draw !")
print("="*30)       