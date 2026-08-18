with open("sample.txt", "r") as file:
    lines = file.readlines() # Reads all lines into a list
    
    for line in lines:
        print("Line:", line.strip()) # .strip() removes the invisible newline character
