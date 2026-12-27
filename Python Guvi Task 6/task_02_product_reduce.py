"""Calculate the product of a list of numbers with reduce and a lambda."""

from functools import reduce

numbers = [2, 3, 4, 5]
product = reduce(lambda first, second: first * second, numbers, 1)

print("Product:", product)
