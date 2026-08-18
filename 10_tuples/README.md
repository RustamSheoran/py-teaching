# Tuples

A **Tuple** is exactly like a List, but with one major difference:
**You cannot change it.**

It is "immutable" (unchangeable). Once you create it, you cannot add items, remove items, or replace items.

## Creating a Tuple
Tuples use parentheses `()` instead of square brackets `[]`.
```python
coordinates = (10, 20)
days_of_week = ("Mon", "Tue", "Wed")
```

## Why use Tuples?
If they are just lists you can't change, why use them?
1. **Safety:** If you have data that should NEVER change (like days of the week, or math constants), a tuple guarantees nobody can accidentally `.append()` to it.
2. **Speed:** Tuples are slightly faster for the computer to process than lists.

## Accessing
You access them exactly like lists.
```python
print(coordinates[0]) # Prints 10
```
