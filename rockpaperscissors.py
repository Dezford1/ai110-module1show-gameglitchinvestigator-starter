import random
# Rock
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper = """""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

# Scissors
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

player_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))

game_choice = random.randint(0,2)

if player_choice == 0:
    print(rock)
if player_choice == 1:
    print(paper)
if player_choice == 2:
    print(scissors)

print(game_choice)
if game_choice == 0:
    print(rock)
if game_choice == 1:
    print(paper)
if game_choice ==2:
    print(scissors)

if player_choice == game_choice:
    print("Draw")
if player_choice == 0 and game_choice == 1:
    print("You lose")
if player_choice == 0 and game_choice == 2:
    print("You win")
if player_choice == 1 and game_choice == 0:
    print("You win")
if player_choice == 1 and game_choice == 2:
    print("You lose")
if player_choice == 2 and game_choice == 0:
    print("You lose")
if player_choice == 2 and game_choice == 1:
    print("You win")
