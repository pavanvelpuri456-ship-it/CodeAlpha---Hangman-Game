# Hangman Game
# Key Concepts: random, while loop, if-else, strings, lists

import random
import os

# 5 predefined words with hints (as required)
words = [
    ("tiger", "animal"),
    ("apple", "fruit"),
    ("chair", "furniture"),
    ("river", "nature"),
    ("grape", "fruit"),
]

# Hangman stages - builds body part by part for each wrong guess
hangman_stages = [
    """
  -----
  |   |
      |
      |
      |
      |
=========
""",
    """
  -----
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  -----
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  -----
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  -----
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  -----
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  -----
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
"""
]

def clear_screen():
    # Clears the console so hangman updates in place instead of repeating
    os.system("cls" if os.name == "nt" else "clear")

def show_game(wrong_guesses, word, guessed_letters, hint):
    clear_screen()
    print("Welcome to Hangman!")
    print(f"Hint: {hint}")
    print()
    print(hangman_stages[wrong_guesses])

    # Show current word progress
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)
    print(f"Wrong guesses: {wrong_guesses}/6")
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")
    print()

# Pick a random word
word, hint = random.choice(words)

# Track guessed letters and wrong attempts
guessed_letters = []
wrong_guesses = 0

# Main game loop
while wrong_guesses < 6:

    show_game(wrong_guesses, word, guessed_letters, hint)

    # Check if the player has won
    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You guessed the word:", word)
        break

    # Get player input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        input("Press Enter to continue...")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!")
        input("Press Enter to continue...")
        continue

    # Add to guessed letters
    guessed_letters.append(guess)

    # Check if correct or wrong
    if guess in word:
        print("Correct!")
        input("Press Enter to continue...")
    else:
        wrong_guesses += 1
        print("Wrong!")
        input("Press Enter to continue...")

else:
    # Show the final full hangman before game over message
    show_game(wrong_guesses, word, guessed_letters, hint)
    print("Game Over! You ran out of attempts.")
    print("The word was:", word)