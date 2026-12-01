
import random

requirements = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

first = random.choice(requirements)
requirements.remove(first)

second = random.choice(requirements)

print(first, second)
