"""Bonus: check whether a word is a palindrome."""

word = input("Enter a word: ").strip().lower()

if word == word[::-1]:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")
