import random

number = random.randint(1, 50)

print("Generated Number:", number)

if number % 2 == 0:
    print(number, "is an Even Number.")
else:
    print(number, "is an Odd Number.")
