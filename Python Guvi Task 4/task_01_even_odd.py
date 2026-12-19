"""Separate the given numbers into even and odd lists."""

numbers = [10, 501, 22, 37, 100, 999, 87, 351]

even_numbers = [number for number in numbers if number % 2 == 0]
odd_numbers = [number for number in numbers if number % 2 != 0]

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)
