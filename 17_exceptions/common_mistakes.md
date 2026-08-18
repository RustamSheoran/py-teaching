# Common Mistakes

1. **A naked `except:` block**
   ```python
   try:
       # ...
   except:
       print("An error happened")
   ```
   This is dangerous because it catches EVERY error (even typos or memory issues). Always specify the error you are expecting, like `except ValueError:`.
