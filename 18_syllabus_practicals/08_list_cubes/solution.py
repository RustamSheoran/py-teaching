data = [1, 2, 'hello', 4, 3.14, 6, 7]

# Using for loop
cubes_loop = []
for item in data:
    if type(item) == int and item % 2 == 0:
        cubes_loop.append(item ** 3)
print("Using loop:", cubes_loop)

# Using list comprehension
cubes_comp = [item ** 3 for item in data if type(item) == int and item % 2 == 0]
print("Using comprehension:", cubes_comp)
