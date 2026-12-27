"""Generate the first n Fibonacci terms with reduce and a lambda."""

from functools import reduce

generate_fibonacci = lambda n: reduce(
    lambda state, _: (
        state[0] + [state[1]],
        state[2],
        state[1] + state[2],
    ),
    range(max(0, n)),
    ([], 0, 1),
)[0]

terms = int(input("How many Fibonacci terms? "))
print("Fibonacci series:", generate_fibonacci(terms))
