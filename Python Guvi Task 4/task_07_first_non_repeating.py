"""Find the first value that appears only once in a list."""

numbers = [4, 5, 1, 2, 1, 4, 5, 3]
first_unique = None

for number in numbers:
    if numbers.count(number) == 1:
        first_unique = number
        break

if first_unique is None:
    print("There is no non-repeating value.")
else:
    print("First non-repeating value:", first_unique)
