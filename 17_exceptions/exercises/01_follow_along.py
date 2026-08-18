# TASK: Run this code. Type "Apple" when it asks for a number.
# See how the except block catches the error.

try:
    num = int(input("Give me a number: "))
    print("Double is:", num * 2)
except ValueError:
    print("That wasn't a number! Try again later.")
