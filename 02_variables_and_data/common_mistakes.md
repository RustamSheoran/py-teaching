# Common Mistakes

1. **Putting quotes around variable names**
   ```python
   age = 18
   print("age") # This prints the word 'age', not 18!
   print(age)   # This prints 18.
   ```
2. **Backwards assignment**
   ```python
   18 = age # ERROR! The variable name must be on the left.
   age = 18 # Correct.
   ```
3. **Missing quotes for text**
   ```python
   name = Alice # ERROR! Python thinks Alice is a variable you haven't created yet.
   name = "Alice" # Correct.
   ```
