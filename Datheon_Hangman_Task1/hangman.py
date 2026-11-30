"""
Datheon Python Programming Internship - Task 1
Hangman Word Guessing Game (Console)

Run:
    python hangman.py
"""

import random
from pathlib import Path

MAX_MISTAKES = 6
WORD_FILE = Path(__file__).with_name("words.txt")

HANGMAN_STAGES = [
    r"""
     +---+
     |   |
         |
         |
         |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
         |
         |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========
"""
]


def load_words():
    """Load words from words.txt; use a built-in fallback if the file is missing."""
    try:
        words = [
            line.strip().upper()
            for line in WORD_FILE.read_text(encoding="utf-8").splitlines()
            if line.strip().isalpha()
        ]
        if words:
            return words
    except OSError:
        pass

    return [
        "PYTHON", "COMPUTER", "PROGRAMMING", "DEVELOPER",
        "KEYBOARD", "SOFTWARE", "INTERNET", "FUNCTION"
    ]


def choose_word(words):
    """Choose one secret word randomly."""
    return random.choice(words)


def display_game(secret_word, guessed_letters, mistakes):
    """Display the gallows, masked word, guessed letters and remaining attempts."""
    print(HANGMAN_STAGES[mistakes])
    masked_word = " ".join(
        letter if letter in guessed_letters else "_" for letter in secret_word
    )
    print(f"Word: {masked_word}")
    print("Guessed letters:", " ".join(sorted(guessed_letters)) or "None")
    print(f"Incorrect attempts remaining: {MAX_MISTAKES - mistakes}")


def get_guess(guessed_letters):
    """Ask for one valid alphabetic letter and prevent duplicate guesses."""
    while True:
        guess = input("\nEnter one letter: ").strip().upper()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one English letter (A-Z).")
            continue

        if not guess.isascii():
            print("Please enter an English letter from A to Z.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        return guess


def play_game():
    """Run one complete round of Hangman."""
    words = load_words()
    secret_word = choose_word(words)
    guessed_letters = set()
    mistakes = 0

    print("\n" + "=" * 42)
    print("       WELCOME TO HANGMAN!")
    print("=" * 42)
    print(f"Guess the hidden word. You have {MAX_MISTAKES} incorrect attempts.")
    print("Enter one letter at a time.\n")

    while mistakes < MAX_MISTAKES:
        display_game(secret_word, guessed_letters, mistakes)

        if all(letter in guessed_letters for letter in secret_word):
            break

        guess = get_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Great! '{guess}' is in the word.")
        else:
            mistakes += 1
            print(f"Sorry! '{guess}' is not in the word.")

    display_game(secret_word, guessed_letters, mistakes)

    if all(letter in guessed_letters for letter in secret_word):
        print("\n*** CONGRATULATIONS! YOU WIN! ***")
        print(f"You guessed the word: {secret_word}")
    else:
        print("\n*** GAME OVER! YOU LOSE! ***")
        print(f"The correct word was: {secret_word}")


def main():
    """Offer replay until the player chooses to exit."""
    while True:
        play_game()
        again = input("\nWould you like to play again? (Y/N): ").strip().upper()

        while again not in ("Y", "N"):
            again = input("Please enter Y for yes or N for no: ").strip().upper()

        if again == "N":
            print("\nThanks for playing Hangman. Goodbye!")
            break


if __name__ == "__main__":
    main()
