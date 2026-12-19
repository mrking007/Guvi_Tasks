"""Find and count the prime numbers in the given list."""

numbers = [10, 501, 22, 37, 100, 999, 87, 351]
prime_numbers = []

for number in numbers:
    is_prime = number > 1
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            is_prime = False
            break
    if is_prime:
        prime_numbers.append(number)

print("Prime numbers:", prime_numbers)
print("Count:", len(prime_numbers))
