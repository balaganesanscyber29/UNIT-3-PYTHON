import random
while True:
    c=["Rock","Paper","Scissors"]
    u= input("Enter your choice(Rock, Paper, Or Scissors):").capitalize()
    if u not in c:
        print("Invalid choice!")
        continue
    com=random.choice(c)
    print("Your Choice:",u)
    print("Computer Choice:",com)
    if(u==com):
        print("Tie")
    elif((u=="Rock" and com=="Scissors") or (u=="Scissors" and com=="Paper") or (u=="Paper" and com=="Rock")):
        print("You Won!")
    else:
        print("You Lose!")
    ch=input("Wanna try again?(Y/N):").capitalize()
    if(ch=="Y"):
        continue
    else:
        print("Thank you, Well Played!")
        break
        
