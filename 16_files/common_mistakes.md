# Common Mistakes

1. **Forgetting to close the file**
   If you don't use `with` and forget `.close()`, the file might get locked or your data might not be saved properly.
2. **Using `"w"` instead of `"a"`**
   If you want to keep existing data, use `"a"`. `"w"` instantly deletes everything in the file before writing.
