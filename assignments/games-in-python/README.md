# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Create the word list and initialize the variables that track the secret word and the player's progress.

#### Requirements
Completed program should:

- Include a predefined list of at least five words.
- Randomly select one word as the secret word.
- Use a set or list to store guessed letters.
- Limit the player to six incorrect guesses.

### 🛠️ Track and Display the Word

#### Description
Display the player's progress after each guess and show how many attempts remain.

#### Requirements
Completed program should:

- Replace unguessed letters with underscores.
- Display guessed and unguessed letters in `_ _ _` format.
- Display all letters guessed by the player.
- Show the number of incorrect guesses remaining.

### 🛠️ Run the Game Loop

#### Description
Prompt the player for guesses and finish the game when the word is guessed or all attempts are used.

#### Requirements
Completed program should:

- Accept one letter per guess.
- Update the guessed letters and incorrect guess count appropriately.
- Ignore or reject invalid guesses and repeat the prompt.
- End with a win message when every letter is guessed.
- End with a lose message and reveal the secret word after six incorrect guesses.
