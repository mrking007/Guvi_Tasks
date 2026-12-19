"""Use lambda, filter, and map to get names of adults."""

people = [
    {"name": "Asha", "age": 17},
    {"name": "Ravi", "age": 21},
    {"name": "Mina", "age": 19},
]

adults = list(filter(lambda person: person["age"] >= 18, people))
adult_names = list(map(lambda person: person["name"], adults))

print("Adult names:", adult_names)
