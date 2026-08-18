with open('test.txt', 'r') as f:
    content = f.read()

# a. Stats
chars = len(content)
words = len(content.split())
lines = len(content.split('\n'))
print(f"Chars: {chars}, Words: {words}, Lines: {lines}")

# b. Frequency
freq = {}
for char in content:
    if char not in freq:
        freq[char] = 1
    else:
        freq[char] += 1
print("Frequency:", freq)

# c. Reverse words
all_words = content.split()
all_words.reverse()
print("Reversed words:", " ".join(all_words))

# d. Copy even/odd lines
with open('test.txt', 'r') as f:
    all_lines = f.readlines()

with open('File1.txt', 'w') as f1, open('File2.txt', 'w') as f2:
    for i in range(len(all_lines)):
        if (i + 1) % 2 == 0:
            f1.write(all_lines[i]) # Even line
        else:
            f2.write(all_lines[i]) # Odd line
