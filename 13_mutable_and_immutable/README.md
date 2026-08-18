# Mutable vs Immutable

We have learned about Strings, Lists, Tuples, Sets, and Dictionaries.
They fall into two main categories:

## Mutable (Changeable)
* **Lists** (`[]`)
* **Sets** (`{}`)
* **Dictionaries** (`{k:v}`)

Mutable means you can change the object IN PLACE after it is created. You can `.append()`, modify an index, or delete an item.

## Immutable (Unchangeable)
* **Strings** (`""`)
* **Tuples** (`()`)
* **Numbers** (`int`, `float`)

Immutable means once it is created, it cannot be changed.
Wait, you might say: "But I can change a string variable!"
```python
name = "Alice"
name = "Bob"
```
You didn't change the string `"Alice"`. You threw away the box containing `"Alice"` and put a brand new string `"Bob"` into the variable `name`.
You CANNOT do `name[0] = "Z"` to change `"Alice"` to `"Zlice"`. That is impossible because strings are immutable.
