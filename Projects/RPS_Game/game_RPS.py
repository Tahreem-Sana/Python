'this is a simple rock-paper-scissors game where the user plays against the computer. The user inputs their choice, and the computer randomly selects its choice. The game then determines the winner based on the rules of rock-paper-scissors.'
"""
WORKFLOW OF PROJECT:
1- user input(rock,paper ,scissor)
2-computer's input(randomly)
3-result print

CASES:
A-rock
rock - rock = tie
rock - paper = paper win
rock - scissor = rock win

B-paper:
paper - paper = tie
paper - rock = paper win
paper - scissor = scissor

C-scissor:
scissor - scissor = tie
scissor - rock = rock
scissor - paper = scissor

"""

import random
class game:
    def __init__(self,name):
        self.name = name
        print(f"Welcome to the game, {self.name}!")

player_name = input("Enter your name: ")
player = game(player_name)

choices =["rock","paper","scissor"]

computer_choice =random.choice(choices)
player_choice = input("Enter your choice (rock, paper, scissor): ").lower()

if player_choice not in choices:
    print("Invalid choice! Please choose rock, paper, or scissor.")
else:
    print(f"Computer choice: {computer_choice}")
    if player_choice == computer_choice:
        print("It's a tie!")
    elif (player_choice == "rock" and computer_choice == "scissor") or \
        (player_choice == "paper" and computer_choice == "rock") or \
        (player_choice == "scissor" and computer_choice == "paper"):   
        print("You win!")    
    else:
        print("Computer wins!")