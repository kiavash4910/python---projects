
import random

choices = ("rock", "paper", "scissors")

while True:

    player = input("Choose rock, paper or scissors:    ").strip().lower()
    print("You chose:", player)

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if player == computer:
        print("You are both equal")

    elif computer == "rock" and player == "paper":
        print("You are winner")

    elif computer == "scissors" and player == "rock":
        print("You are winner")

    elif computer == "paper" and player == "scissors":
        print("You are winner")

    elif player in choices:
        print("you loos!")

    else:
        print("Invalid choice!")

    answer = input("Do you want to play again? ").strip().lower()

    if answer == "yes":
        print("Let's play again!")

    elif answer == "no":
        print("Thanks for playing!")
        break

    else:
        print("Invalid answer!")
        break
