# utils.py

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
 /|\  |
      |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
"""
  -----
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]


def display_word(word, guessed_letters):
    return " ".join([l if l in guessed_letters else "_" for l in word])


def is_word_guessed(word, guessed_letters):
    return all(letter in guessed_letters for letter in word)


def show_hangman(wrong_guesses):
    print(hangman_stages[wrong_guesses])