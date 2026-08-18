import random

target = random.randint(1, 10)
print("I am thinking of a number between 1 and 10.")

while True:
    guess = int(input("Your guess: "))
    if guess == target:
        print("You got it!")
        break
    elif guess < target:
        print("Too low!")
    else:
        print("Too high!")
