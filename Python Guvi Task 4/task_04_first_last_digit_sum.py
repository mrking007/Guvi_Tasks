"""Find the sum of the first and last digit of an integer."""

number = int(input("Enter an integer: "))
digits = str(abs(number))

digit_sum = int(digits[0]) + int(digits[-1])
print("Sum of first and last digits:", digit_sum)
