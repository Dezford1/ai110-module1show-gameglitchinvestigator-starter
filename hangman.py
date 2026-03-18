import random
stages = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
word_list = ["aardvark", "baboon", "camel"]

reversed_stages = stages[::-1]
#print(reversed_stages[0])

lives = 6


chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
for i in chosen_word:
    placeholder += "_"
print("word to guess:", placeholder)


game_over = False

correct_letters = []
while not game_over:
    print(f"****{lives}/6 lives left****")
    guess = input("input a letter: ").lower()


    if guess in correct_letters:
        print(f"you have guessed {guess} already")


    display = ""
    for i in chosen_word:
        if i == guess:
            display += i
            correct_letters.append(i)
        elif i in correct_letters:
            display += i
        else:
            display += "_"
    print(display) 

    if guess not in chosen_word:
        lives -= 1
        print(f"{guess} is not apart of the word")



    if lives == 0:
        game_over = True
        print(reversed_stages[0])
        print("You Lose")

    if "_" not in display:
        game_over = True
        print(display)
        print("you win")
    
    print(reversed_stages[lives])