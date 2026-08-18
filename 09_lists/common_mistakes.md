# Common Mistakes

1. **IndexError**
   Accessing an index that doesn't exist. If a list has 3 items, `my_list[3]` will crash (indices are 0, 1, 2).
2. **Confusing append with assignment**
   ```python
   my_list = my_list.append("Apple") # WRONG! append() changes the list but returns None.
   # my_list is now empty!
   
   my_list.append("Apple") # RIGHT!
   ```
