import random

Dice_rolling = True

while Dice_rolling:
    print(random.randint(1,6))
    player = input("do you wanna continue the game:")
    if player == "y":
        continue
    else:
        print("close")
        break