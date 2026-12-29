
import random

# 1 = Snake, -1 = Water, 0 = Gun

computer = random.choice([1, -1, 0])

# Taking the player's choice
youstr = input("Enter your choice (s/w/g): ").lower().strip()

# Converting choices into numbers
youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "Snake", -1: "Water", 0: "Gun"}

# Checking if the entered choice is valid
if youstr not in youdict:
    print("Invalid choice! Please enter s, w, or g.")

else:
    you = youdict[youstr]

    # Displaying both choices
    print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

    # Finding the winner using the difference
    if computer == you:
        print("It's a draw!")

    elif computer - you == -1 or computer - you == 2:
        print("You Lose!")

    else:
        print("You Win!")
