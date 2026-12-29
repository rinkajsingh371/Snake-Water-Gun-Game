import random

# 1 = Snake, -1 = Water, 0 = Gun

computer = random.choice([1, -1, 0])

# Taking the player's choice
youstr = input("Enter your choice (s/w/g): ").lower().strip()

# Converting the choices into numbers
youdict = {"s": 1, "w": -1, "g": 0}
reversedict = {1: "Snake", -1: "Water", 0: "Gun"}

# Checking if the player entered a valid choice
if youstr not in youdict:
    print("Invalid choice! Please enter s, w, or g.")
    exit()

you = youdict[youstr]

# Showing what both the player and computer selected
print(f"You chose {reversedict[you]}\nComputer chose {reversedict[computer]}")

# Now let's see who wins!
if computer == you:
    print("It's a draw!")

elif computer == -1 and you == 1:
    print("You Win!")

elif computer == -1 and you == 0:
    print("You Lose!")

elif computer == 1 and you == -1:
    print("You Lose!")

elif computer == 1 and you == 0:
    print("You Win!")

elif computer == 0 and you == -1:
    print("You Win!")

elif computer == 0 and you == 1:
    print("You Lose!")