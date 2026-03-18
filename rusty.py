import random

number = int(input("how large of a number do u want to generate? "))



target_number =random.randrange(number)
guess = int(input("what is your guess: "))

while guess != target_number:
    print("you guessed wrong, try again: ")
    guess = int(input())
print(f"you got it right, the number was {target_number}")





 

 