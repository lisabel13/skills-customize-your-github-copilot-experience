# Starter Code: Hangman Game

import random


# Task 1: Set Up the Game
WORDS = ["python", "hangman", "challenge", "programming", "computer"]
MAX_INCORRECT_GUESSES = 6

# TODO: Randomly select a word from WORDS.
# secret_word = ...

# TODO: Initialize a set of letters the player has already guessed.
# guessed_letters = ...

# TODO: Initialize the number of incorrect guesses.
# incorrect_guesses = 0


# Task 2: Track and Display the Word
def get_progress(word, guesses):
    # Return the word with unguessed letters replaced by underscores.
    # Separate the displayed letters with spaces, for example: "p y t _ o n".
    pass


def show_game_status(word, guesses, incorrect):
    # Print the current progress.
    # Print the letters guessed so far.
    # Print the number of incorrect guesses remaining.
    pass


# Task 3: Run the Game Loop
def play_game():
    # TODO: Randomly select the secret word.
    # TODO: Initialize the game state.
    # TODO: Repeat until the player wins or runs out of guesses.
    # TODO: Prompt for one letter at a time.
    # TODO: Update the state for correct and incorrect guesses.
    # TODO: Display a win or lose message.
    pass


if __name__ == "__main__":
    play_game()
