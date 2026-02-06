import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

chosen = random.randint(0, 4)

print(friends[chosen])

print(random.choice(friends))