"""A simple number guessing game."""

import random


def play_guess_the_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("Guess a number from 1 to 100.")

    while True:
        answer = input("Your guess (or 'quit' to stop): ").strip()
        if answer.lower() == "quit":
            print(f"The number was {secret_number}.")
            return
        if not answer.isdigit():
            print("Please enter a whole number.")
            continue

        guess = int(answer)
        if not 1 <= guess <= 100:
            print("Choose a number from 1 to 100.")
            continue

        attempts += 1
        if guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            return


if __name__ == "__main__":
    play_guess_the_number()
