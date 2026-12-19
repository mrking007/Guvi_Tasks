"""Use a lambda to check whether a string contains a number."""

is_number = lambda text: text.isdigit()

value = input("Enter a string: ").strip()
print("Is a number:", is_number(value))
