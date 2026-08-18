# Strings in Depth

A String is just a sequence of characters. We already know how to create them.
Now let's see what we can do with them!

## Length
How many characters are in a string? Use `len()`.
```python
name = "Alice"
print(len(name)) # Prints 5
```

## Indexing
You can extract a single character from a string using its position (Index).
**Important: In programming, we start counting at 0!**
```python
word = "Python"
# P y t h o n
# 0 1 2 3 4 5
print(word[0]) # Prints 'P'
print(word[2]) # Prints 't'
```
You can also count from the end using negative numbers. `-1` is the last character.
```python
print(word[-1]) # Prints 'n'
```

## Slicing
You can grab a chunk of a string using `[start:stop]`.
It starts at `start` and stops BEFORE `stop`.
```python
word = "Python"
print(word[0:2]) # Prints 'Py'
```

## Methods
Strings have built-in actions called **methods**. You use a dot `.` to call them.
```python
text = "hello"
print(text.upper()) # "HELLO"

text2 = "Apples,Bananas"
print(text2.split(",")) # Splits it into pieces
```
