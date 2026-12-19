"""Print all ways to make Rs. 10 with Rs. 1, 2, 5, and 10 coins."""

target = 10
combinations = []

for tens in range(target // 10 + 1):
    for fives in range(target // 5 + 1):
        for twos in range(target // 2 + 1):
            ones = target - (10 * tens + 5 * fives + 2 * twos)
            if ones >= 0:
                combinations.append((ones, twos, fives, tens))

for ones, twos, fives, tens in combinations:
    print(f"Rs. 1: {ones}, Rs. 2: {twos}, Rs. 5: {fives}, Rs. 10: {tens}")

print("Total ways:", len(combinations))
