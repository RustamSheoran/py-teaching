# Dictionaries

What if you want to connect two pieces of data? Like a word and its definition? Or a student's name and their grade?
You use a **Dictionary** (`dict`).

A dictionary stores data in **Key-Value pairs**.

## Creating a Dictionary
Dictionaries use curly braces `{}`, but with a colon `:` separating the Key and Value.
```python
student_grades = {
    "Alice": 95,
    "Bob": 80
}
```
* `"Alice"` is the **Key**. (The word in the dictionary).
* `95` is the **Value**. (The definition).

## Accessing Values
Instead of using index numbers like lists (`list[0]`), you use the Key!
```python
print(student_grades["Alice"]) # Prints 95
```

## Modifying
You can easily add new pairs or update existing ones.
```python
student_grades["Charlie"] = 90 # Adds a new student
student_grades["Bob"] = 85     # Updates Bob's grade
```
