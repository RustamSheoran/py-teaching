def get_name():
    name = input("Enter a name: ")
    # isalpha() checks if all characters are letters (no spaces, no digits, no symbols)
    # If we allow spaces, we would do: name.replace(" ", "").isalpha()
    if not name.isalpha():
        raise ValueError("Name cannot contain digits or special characters.")
    print("Valid name:", name)

try:
    get_name()
except ValueError as e:
    print("Error:", e)
