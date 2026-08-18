t1 = (1, 2, 5, 7, 9, 2, 4, 6, 8, 10)

# a. Halves
half = len(t1) // 2
print("First half:", t1[:half])
print("Second half:", t1[half:])

# b. Even tuple
evens = tuple(x for x in t1 if x % 2 == 0)
print("Even numbers:", evens)

# c. Concatenate
t2 = (11, 13, 15)
t3 = t1 + t2
print("Concatenated:", t3)

# d. Max/min
print("Max:", max(t1))
print("Min:", min(t1))
