# Common Mistakes

1. **IndexError**
   If a string has 5 characters, the indices are `0, 1, 2, 3, 4`.
   Trying to access `word[5]` will crash your program.
2. **Forgetting parentheses on methods**
   ```python
   word.upper # Wrong. This just tells you a method exists, but doesn't run it.
   word.upper() # Correct.
   ```
