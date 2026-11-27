#number guessing project
import random

Random_number = random.randrange(1,900)

user = int(input("enter a random number:"))

if user > Random_number:
    print("the nubmer is high")
elif user < Random_number:
    print("the number is low")
else:
    print("you matched the number bro!")
    