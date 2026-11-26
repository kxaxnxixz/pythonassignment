import random

students = ["Ayesha", "Rahim", "Nusrat", "Karim", "Sara",
            "John", "Maria", "Rafi", "Tania", "David"]

random.shuffle(students)

team1 = students[:5]
team2 = students[5:]

print("Team 1:")
for name in team1:
    print(name)

print("Team 2:")
for name in team2:
    print(name)
