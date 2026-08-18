text = input('Enter a string: ')
char = input('Enter a character: ')

# a. Frequency
freq = text.count(char)
print("Frequency:", freq)

# b. Replace
new_char = input('Enter a new character to replace it with: ')
replaced = text.replace(char, new_char)
print("Replaced:", replaced)

# c. Remove first occurrence
removed_first = text.replace(char, "", 1)
print("Removed first occurrence:", removed_first)

# d. Remove all occurrences
removed_all = text.replace(char, "")
print("Removed all occurrences:", removed_all)
