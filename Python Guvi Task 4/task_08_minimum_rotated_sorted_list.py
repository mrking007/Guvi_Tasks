"""Find the minimum value in a rotated sorted list."""

numbers = [4, 5, 6, 1, 2, 3]

if not numbers:
    print("The list is empty.")
else:
    left = 0
    right = len(numbers) - 1

    while left < right:
        middle = (left + right) // 2
        if numbers[middle] > numbers[right]:
            left = middle + 1
        else:
            right = middle

    print("Minimum value:", numbers[left])
