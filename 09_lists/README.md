# Lists

What if you have 100 students? You don't want to create 100 variables (`student1`, `student2`, ...).
Instead, you can put them all in a single **List**.

## Creating a List
A list is created using square brackets `[]`. Elements are separated by commas.
```python
fruits = ["Apple", "Banana", "Cherry"]
numbers = [10, 20, 30, 40]
```

## Accessing items
Just like strings, lists are indexed starting at 0.
```python
print(fruits[0]) # Prints "Apple"
```

## Modifying Lists
Lists can be changed! You can replace an item, add an item, or remove an item.
```python
fruits[0] = "Orange" # Replaces "Apple" with "Orange"
fruits.append("Mango") # Adds "Mango" to the very end
fruits.remove("Banana") # Removes "Banana"
```

## Looping through a List
You can use a `for` loop to easily go through every item in a list.
```python
for f in fruits:
    print("I like", f)
```
