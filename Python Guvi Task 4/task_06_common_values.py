"""Find values that appear in all three lists."""

first_list = [1, 2, 3, 4, 5, 8]
second_list = [2, 4, 6, 8]
third_list = [0, 2, 4, 8, 10]

common_values = sorted(set(first_list) & set(second_list) & set(third_list))
print("Values in all three lists:", common_values)
