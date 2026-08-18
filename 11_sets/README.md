# Sets

A **Set** is a collection that is:
1. **Unordered**: There is no index 0 or index 1.
2. **No Duplicates**: A set can never contain the same item twice.

## Creating a Set
Sets use curly braces `{}`.
```python
my_set = {1, 2, 3}
```

## Duplicates are ignored
```python
my_set = {1, 2, 2, 2, 3}
print(my_set) # Prints {1, 2, 3}
```

## Adding and Removing
Since there is no order, there is no `.append()` (which implies adding to the end). We just use `.add()`.
```python
my_set.add(4)
my_set.remove(1)
```

## Common use case
Sets are perfect for removing duplicates from a list!
```python
my_list = [1, 1, 2, 3, 3]
unique = set(my_list) # Turns the list into a set: {1, 2, 3}
```
