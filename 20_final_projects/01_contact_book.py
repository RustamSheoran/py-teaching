# A simple contact book that saves to a text file.

def save_contact(name, phone):
    with open("contacts.txt", "a") as f:
        f.write(name + "," + phone + "\n")
    print("Saved!")

def read_contacts():
    try:
        with open("contacts.txt", "r") as f:
            for line in f:
                name, phone = line.strip().split(",")
                print(f"Name: {name} | Phone: {phone}")
    except FileNotFoundError:
        print("No contacts found.")

while True:
    print("\n1. Add Contact | 2. View Contacts | 3. Exit")
    choice = input("> ")
    if choice == '1':
        save_contact(input("Name: "), input("Phone: "))
    elif choice == '2':
        read_contacts()
    elif choice == '3':
        break
