"""Number Guessing Game.

The computer picks a random number between 1 and 100.
The player has a limited number of attempts to guess it.
"""

import random

EASY_ATTEMPTS = 10
HARD_ATTEMPTS = 5
MIN_NUMBER = 1
MAX_NUMBER = 100

BANNER = """
=============================
   NUMBER GUESSING GAME
============================="""


def choose_difficulty():
    """Ask the player for a difficulty level and return the number of attempts."""
    while True:
        choice = input("Choose a difficulty. Type 'easy' or 'hard': ").strip().lower()
        if choice == "easy":
            return EASY_ATTEMPTS
        if choice == "hard":
            return HARD_ATTEMPTS
        print("Please type 'easy' or 'hard'.")


def ask_guess():
    """Ask the player for a guess until they enter a valid whole number."""
    while True:
        try:
            return int(input("Guess the number: "))
        except ValueError:
            print("That's not a number. Try again.")


def play_game():
    """Run one round of the game."""
    number = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = choose_difficulty()

    while attempts > 0:
        print(f"\nYou have {attempts} attempts remaining.")
        guess = ask_guess()

        if guess == number:
            print(f"You guessed it! The number was {number}. YOU WIN!")
            return

        print("It's too high." if guess > number else "It's too low.")
        attempts -= 1

    print(f"\nYou've run out of guesses. The number was {number}. You lose.")


def main():
    print(BANNER)
    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}.")

    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
