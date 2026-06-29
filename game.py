# game.py

import random
from words import words_data
from utils import display_word, is_word_guessed


class HangmanGame:
    def __init__(self, difficulty):
        self.word, self.hint = random.choice(words_data[difficulty])
        self.difficulty = difficulty

        self.guessed_letters = []
        self.wrong_guesses = 0

        self.max_attempts = {
            "easy": 6,
            "medium": 5,
            "hard": 4
        }[difficulty]

    def guess(self, letter):
        if letter in self.guessed_letters:
            return "already"

        self.guessed_letters.append(letter)

        if letter not in self.word:
            self.wrong_guesses += 1
            return "wrong"

        return "correct"

    def is_won(self):
        return is_word_guessed(self.word, self.guessed_letters)

    def is_lost(self):
        return self.wrong_guesses >= self.max_attempts

    def get_display_word(self):
        return display_word(self.word, self.guessed_letters)