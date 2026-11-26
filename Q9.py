import random

user = input("Enter your choice: ").capitalize()

computer = random.choice(["Rock", "Paper", "Scissors"])

print("Computer's Choice:", computer)

if user == computer:
    print("It's a Draw!")
elif user == "Rock" and computer == "Scissors":
    print("Congratulations! You Win!")
elif user == "Paper" and computer == "Rock":
    print("Congratulations! You Win!")
elif user == "Scissors" and computer == "Paper":
    print("Congratulations! You Win!")
else:
    print("Computer Wins!")
