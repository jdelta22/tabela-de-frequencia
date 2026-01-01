import random


nums = [random.randint(1, 10) for _ in range(100)]
with open('numeros.txt', 'w') as f:
    for num in nums:
        f.write(f"{num}\n")

