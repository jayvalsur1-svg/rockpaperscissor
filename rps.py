import random
num = random.choice([0, -1, 1])
yourstr = input("Enter Your Command (rock/paper/scissor): ").lower()
youDict = {"rock": 1, "paper": 0, "scissor": -1}
reverseDict = {1: "rock", 0: "paper", -1: "scissor"}
if yourstr not in youDict:
    print("Sorry We cant Identify Your Command ! Try Again")
else:
    you = youDict[yourstr]
    computer = num
    print(f"You Choose: {reverseDict[you]}")
    print(f"Computer Choose: {reverseDict[computer]}")

    if computer == you:
        print("...The Game Is Draw...")
    else:
        if computer == 1 and you == 0:
            print("You Win...")
        elif computer == 0 and you == -1:
            print("You Win...")
        elif computer == -1 and you == 1:
            print("You Win...")
        else:
            print("Computer Win...")