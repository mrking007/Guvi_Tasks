"""A simple word scramble game."""

import random


def play_word_scramble():
    words = ["python", "javascript", "java", "automation", "pytest", "guvi", "selenium"]
    print("Unscramble the words. Type 'quit' to stop.")

    for word in words:
        letters = list(word)
        random.shuffle(letters)
        while "".join(letters) == word:
            random.shuffle(letters)
        print(f"Scrambled word: {''.join(letters)}")

        while True:
            guess = input("Your guess: ").strip().lower()
            if guess == "quit":
                print("Thanks for playing!")
                return
            if guess == word:
                print("Correct!")
                break
            print("Try again.")

    print("You unscrambled all the words. Great job!")


if __name__ == "__main__":
    play_word_scramble()
