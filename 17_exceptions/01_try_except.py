print("Starting program...")

try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Oops! You tried to divide by zero. I caught the error so the program won't crash!")

print("Program finished normally.")
