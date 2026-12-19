"""Create squares of even numbers using a lambda and comprehension."""

numbers = [1, 2, 3, 4, 5, 6]
is_even = lambda number: number % 2 == 0

even_squares = [number ** 2 for number in numbers if is_even(number)]
print("Squares of even numbers:", even_squares)
