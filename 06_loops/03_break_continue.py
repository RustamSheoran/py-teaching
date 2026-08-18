print("Example of break:")
for i in range(5):
    if i == 3:
        break # Stops completely when i is 3
    print(i)

print("\nExample of continue:")
for i in range(5):
    if i == 2:
        continue # Skips printing 2, but continues to 3
    print(i)
