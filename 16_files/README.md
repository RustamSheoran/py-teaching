# File Handling

Variables disappear when the program finishes running. If you want to save data permanently, you must write it to a **File** on your hard drive.

## Opening and Reading a File
We use the `open()` function.
```python
file = open("data.txt", "r") # "r" means Read mode
content = file.read()
print(content)
file.close() # Always close the file when done!
```

## Writing to a File
Use `"w"` mode to Write. Warning: `"w"` erases the file if it already exists!
```python
file = open("output.txt", "w")
file.write("Hello world!")
file.close()
```

## Appending to a File
Use `"a"` mode to Append (add to the bottom of the file without erasing).
```python
file = open("output.txt", "a")
file.write("\nMore text!")
file.close()
```

## The `with` statement (Best Practice)
Instead of manually calling `file.close()`, you can use `with open(...) as file:`. It automatically closes the file for you when the block ends.
```python
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
# The file is automatically closed here.
```
