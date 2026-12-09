import random
choices = ["rock", "paper", "scissors"]
opponent = random.choice(choices)
player = input("Rock paper scissors shoot! (Type quit to leave) ").lower()
O_score = 0
P_score = 0
Round = 0
while player != "quit":
    if player in choices:
        opponent = random.choice(choices)
        Round += 1
        print(opponent.upper()+"!")
        if player == opponent:
            print("It's a tie! ")
            O_score += 0
            P_score += 0
        elif player == "rock":
            if opponent == "scissors":
                print("You Win!")
                O_score += 0
                P_score += 1
            elif opponent == "paper":
                print("You Lose! ")
                O_score += 1
                P_score += 0
        elif player == "scissors":
            if opponent == "paper":
                print("You Win! ")
                O_score += 0
                P_score += 1
            elif opponent == "rock":
                print("You Lose! ")
                O_score += 1
                P_score += 0
        elif player == "paper":
            if opponent == "rock":
                print("You Win! ")
                O_score += 0
                P_score += 1
            elif opponent == "scissors":
                print("You Lose! ")
                O_score += 1
                P_score += 0
        player = input("Rock paper scissors shoot! ")
    else:
        print("Do you even know how the game works?? Try again! ")
        player = input("Rock paper scissors shoot! ")
if player == "quit".lower():
    print("Number of rounds: "+str(Round))
    print("Your Score: "+str(P_score))
    print("My score: "+str(O_score))
    if P_score > O_score:
        print("You're so good at this!")
    elif P_score < O_score:
        print("Better luck next time!")
    elif P_score == O_score != 0:
        print("It's a tie game!")
    print("Have a good day! ")
else:
    print("Do you even know how the game works?? Try again! ")