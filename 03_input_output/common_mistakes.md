# Common Mistakes

1. **Forgetting to convert input for math**
   ```python
   age = input("Age? ")
   in_five_years = age + 5 # ERROR! You can't add text and numbers.
   
   # Correct:
   age = input("Age? ")
   age_num = int(age)
   in_five_years = age_num + 5
   ```
2. **Converting text that isn't a number**
   ```python
   name = "Alice"
   num = int(name) # ERROR! Python doesn't know how to turn "Alice" into a math number.
   ```
