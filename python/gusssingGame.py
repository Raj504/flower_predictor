import random

lucky_number = random.randint(1, 100)
guess = int(input("Guess the number: "))

while lucky_number != guess:
    if lucky_number < guess:
        print("Too high! Try a lower number.")
    else:
        print("Too low! Try a higher number.")
    guess = int(input("Guess again: "))

print("You are the winner! 🎉")

    




