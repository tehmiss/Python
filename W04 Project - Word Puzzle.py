#Author Thomas Strong
"""
Word Puzzle Game

This program is a 5-letter word guessing game. The player tries to guess a secret word
randomly chosen from a predefined list. For each guess, the program gives feedback:

- Letters in the correct position are shown in uppercase.
- Letters in the word but in the wrong position are shown in lowercase.
- Letters not in the word are shown as "_".

The game allows up to 5 guesses per round and displays the number of guesses taken
if the word is guessed correctly. The player can choose to play again after each round.
"""

import random

# Keeps track of number of attempts (not strictly needed since we use range(5))
attempts = 0  

# List of possible 5-letter words
word = [
    "apple", "grape", "chair", "table", "light", "bread", "stone", "plant", "water", "clock",
    "brave", "crane", "flame", "glove", "house", "mouse", "noble", "pride", "quiet", "river",
    "scale", "track", "unity", "vivid", "wheat", "zebra", "youth", "trend", "spear", "shine",
    "spice", "flock", "grind", "haste", "jelly", "knock", "lemon", "mango", "night", "ocean",
    "pearl", "quilt", "roast", "smile", "train", "upset", "vocal", "whale", "xenon", "yield",
    "amber", "bloom", "candy", "daisy", "eagle", "frost", "giant", "honey", "ivory", "jolly",
    "karma", "lucky", "mirth", "ninja", "olive", "piano", "queen", "raven", "sword", "tiger",
    "urban", "vigor", "witty", "xerox", "young", "zesty", "adore", "bliss", "craft", "dream",
    "earth", "fable", "grape", "haste", "index", "jumps", "kneel", "liver", "metal", "noble",
    "oasis", "press", "quest", "royal", "sandy", "truly", "under", "viper", "worry", "xylem"
]

# Choose a random word at the start
random_word = random.choice(word)

# Game intro message
print("Welcome to Word Puzzle!")
print("You will enter a word to guess the hidden word.\n"
      "Please press 'Enter' after each guess.\n"
      "If a letter within the word you guess is correct it'll be capitalized "
      "regardless of its placement.\n"
      "You will only have 5 guesses!\n")

# Wait for user to press Enter before starting
input("Press 'Enter' to start.\n")

# Show the word as hidden (dashes only)
hidden = "_" * len(random_word)
print(f"Your word is {hidden}")

# Variable to control replaying the game
again = True

while again == True:
    # Pick a new random word for each round
    random_word = random.choice(word)

    # Give the player 5 attempts
    for attempts in range(5):
        guess = input("Enter your guess: ").lower()  # User's guess

        # Validate input length
        if len(guess) != 5:
            print("Only 5 letter words are accepted!")
            continue

        result = ""  # Will store the feedback for the guess

        # Check each letter in the guess
        for i in range(len(random_word)):
            if guess[i] == random_word[i]:
                # Correct letter in correct spot → capitalize
                result += guess[i].upper()
            elif guess[i] in random_word:
                # Correct letter, wrong spot → keep lowercase
                result += guess[i].lower()
            else:
                # Letter not in the word → show "_"
                result += "_"
        print(result)

        # If guess is correct → win
        if guess == random_word:
            attempts = attempts + 1
            print(f"🎉 You guessed the word! It only took {attempts} guessess.")
            break
    else:
        # If loop finishes without breaking → out of attempts
        print(f"Out of attempts! The word was '{random_word}'.")

    # Ask if the player wants to play again
    answer = input("Play again? Type 'yes' to continue, anything else to quit: ").lower()
    if answer != "yes":
        again = False
