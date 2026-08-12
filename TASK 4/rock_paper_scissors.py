import random

user_score = 0
computer_score = 0

while True:

    print("\n=== Rock Paper Scissors Game ===")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    choice = input("Enter your choice: ")

    if choice == "1":
        user = "rock"

    elif choice == "2":
        user = "paper"

    elif choice == "3":
        user = "scissors"

    else:
        print("Invalid choice")
        continue

    computer = random.choice(["rock", "paper", "scissors"])

    print("You selected:", user)
    print("Computer selected:", computer)
    # rules:
    if user == computer:
        print("Result: Tie")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):

        print("You Win!")
        user_score += 1

    else:
        print("Computer Wins!")
        computer_score += 1

    print("Your Score:", user_score)
    print("Computer Score:", computer_score)

    play = input("\nPlay again? (y/n): ")

    if play.lower() != "y":
        break

print("\nGame Over")
print("Final Score")
print("You:", user_score)
print("Computer:", computer_score)
