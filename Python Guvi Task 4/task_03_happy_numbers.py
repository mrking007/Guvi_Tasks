"""Find happy numbers in the given list."""

numbers = [10, 501, 22, 37, 100, 999, 87, 351]


def is_happy(number):
    seen = set()
    while number != 1 and number not in seen:
        seen.add(number)
        number = sum(int(digit) ** 2 for digit in str(number))
    return number == 1


happy_numbers = [number for number in numbers if is_happy(number)]
print("Happy numbers:", happy_numbers)
print("Count:", len(happy_numbers))
