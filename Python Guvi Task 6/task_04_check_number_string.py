"""Check whether a string is a valid integer or decimal number."""

import re

is_number = lambda value: re.fullmatch(
    r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?",
    value.strip(),
) is not None

value = input("Enter a string: ")
print("Is a number:", is_number(value))
