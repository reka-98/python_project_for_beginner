"""
===== ROCK PAPER SCISSORS ====
"""
import random as r

option = ("rock", "paper", "scissors")
Exit = True

while Exit:
    player = None
    while player not in option:
        player = input("Enter your option: ")
        if not player:
            print("Invalid")

    computer = r.choice(option)

    print("Computer: ", computer)
    print("Player  : ", player)

    if player == "rock" and computer == "scissors":
        print("player is Winner !!")
    elif player == "paper" and computer == "rock":
        print("player is Winner !!")
    elif player == "scissors" and computer == "paper":
        print("player is Winner !!")
    elif player == computer:
        print("player = computer")
    else:
        print("computer is winner !!")


    if input("Try again (y/n)?") == "n":
        Exit = False
print("Thanks for playing")


