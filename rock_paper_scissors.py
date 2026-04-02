#Enter rock, paper, scissors
#The computer also chooses randomly
#Use if else statements if the computer chooses this and the user chooses that
import random

ROCK = "r"
PAPER = "p"
SCISSORS = "s"

choices = (ROCK, PAPER, SCISSORS)

def get_user_choice():
    while True:
        user_choice = input("Choose rock, paper or scissors (r,p,s): ").lower()
        if user_choice in choices:
            return user_choice
        else:
            print("Enter a valid input")

def display_choices(user_choice, computer_choice):
    print(f"You chose {user_choice} ")
    print(f"Computer chose {computer_choice}")

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("Tie!")
    elif ((user_choice == ROCK and computer_choice == SCISSORS)or
          (user_choice == SCISSORS and computer_choice == PAPER)or
          (user_choice == PAPER and computer_choice == ROCK)
         ):
        print("You win")
    else:
        print("You lose!")

def play_game():
    while True:
        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choices(user_choice, computer_choice)

        determine_winner(user_choice, computer_choice)

        cont = input("Do you want to continue? (y/n): ").lower()
        if cont == "n":
            print("Thanks for playing!")
            break

play_game()


















