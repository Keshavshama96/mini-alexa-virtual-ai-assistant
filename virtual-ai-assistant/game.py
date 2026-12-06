"""game.py - Number guessing game (FR-09)."""

import random

MIN_NUMBER = 1       # lowest possible secret number
MAX_NUMBER = 20      # highest possible secret number
MAX_ATTEMPTS = 5     # how many guesses the player gets


def play_guessing_game():
    """Run one round of the guessing game.

    The assistant picks a secret number and gives 'higher' / 'lower'
    hints. The game ends on a win or when attempts run out.
    """
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    print(f"Assistant: I'm thinking of a number between {MIN_NUMBER} and "
          f"{MAX_NUMBER}. You have {MAX_ATTEMPTS} tries.")

    attempts_used = 0
    while attempts_used < MAX_ATTEMPTS:
        guess_text = input("Guess a number: ").strip()

        try:
            guess = int(guess_text)
        except ValueError:
            print("Assistant: Please enter a whole number.")
            continue  # invalid input does not use up an attempt

        attempts_used += 1
        remaining = MAX_ATTEMPTS - attempts_used

        if guess == secret:
            print(f"Assistant: Correct! You got it in {attempts_used} "
                  f"{'try' if attempts_used == 1 else 'tries'}!")
            return
        elif guess < secret:
            hint = "Higher!"
        else:
            hint = "Lower!"

        if remaining > 0:
            print(f"Assistant: {hint} ({remaining} {'try' if remaining == 1 else 'tries'} left)")

    print(f"Assistant: Out of tries! The number was {secret}. Better luck next time.")
