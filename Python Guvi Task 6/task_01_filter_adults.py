"""Filter out people under 18 and collect the remaining names."""

people = [
    {"name": "Asha", "age": 17},
    {"name": "Ravi", "age": 21},
    {"name": "Mina", "age": 19},
    {"name": "Kiran", "age": 15},
]

adults = filter(lambda person: person["age"] >= 18, people)
adult_names = list(map(lambda person: person["name"], adults))

print("Adult names:", adult_names)
