# Common Mistakes

1. **Trying to mutate a string**
   If you want to replace a letter in a string, you can't use `word[0] = "A"`.
   Instead, use the `.replace()` method, which builds a BRAND NEW string and returns it.
   ```python
   word = "Cat"
   new_word = word.replace("C", "B") # "Bat"
   ```
