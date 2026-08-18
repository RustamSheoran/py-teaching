# Common Mistakes

1. **Forgetting to call the function**
   If you define a function but never write `my_function()`, the code inside never runs!
2. **Confusing `print` and `return`**
   ```python
   def add(a, b):
       print(a + b)
       
   result = add(2, 2)
   # result is empty (None) because the function printed the answer to the screen, but didn't RETURN it to the variable!
   ```
