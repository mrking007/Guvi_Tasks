"""Use reduce and lambda to multiply all numbers in a list."""

from functools import reduce

numbers = [2, 3, 4, 5]
product = reduce(lambda first, second: first * second, numbers)

print("Product:", product)
