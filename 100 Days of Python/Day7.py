#import from different file example
from Day6 import my_function
from my_module import my_favorite_number

#hangman game

import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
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
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']

word_list = ["christmas", "heaven", "faith", "love"]
lives = 6

chosen_word = random.choice(word_list)
print(chosen_word)


# TODO - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase. Create a "placeholder" with the same number of blanks as the chosen_word. Use a while loop to let the user guess again.
placeholder = ""
word_lenght = len(chosen_word)
for position in range(word_lenght):
    placeholder += "_"
print(placeholder)


game_over = False
correct_letters = []

while not game_over:

    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess = input("Guess a letter?: \n").lower() #.lower auto turns cap letters to lower.

    if guess in correct_letters:
        print(f"You've already guessed {guess}")

    # TODO -  Create a "display" that puts the guess letter in the right positions and _ in the rest of the string.
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    if guess not in chosen_word:
        lives -= 1
        if lives == 0:
            game_over = True
            print("You Lose!")

    if "_" not in display:
        game_over = True
        print("You win!")

    print(stages[lives])