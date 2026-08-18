char = input('Enter a single character: ')

if char.isalpha():
    print("It is a letter.")
    if char.isupper():
        print("It is uppercase.")
    else:
        print("It is lowercase.")
elif char.isdigit():
    print("It is a numeric digit.")
    names = {'0':'ZERO','1':'ONE','2':'TWO','3':'THREE','4':'FOUR',
             '5':'FIVE','6':'SIX','7':'SEVEN','8':'EIGHT','9':'NINE'}
    print("Name:", names[char])
else:
    print("It is a special character.")
