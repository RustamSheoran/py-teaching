# Exceptions (Errors)

When you make a mistake, Python crashes and shows an **Error** (Exception).
* `ZeroDivisionError` (dividing by zero)
* `ValueError` (trying to turn "Alice" into an `int`)
* `FileNotFoundError` (trying to open a file that doesn't exist)

## Try / Except
Instead of letting the program crash, we can CATCH the error and handle it gracefully.

```python
try:
    number = int(input("Enter a number: "))
    print(10 / number)
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("That is not a valid number!")
```

## Raising Exceptions
You can intentionally crash the program (or raise an error) if the user does something they shouldn't.
```python
age = -5
if age < 0:
    raise ValueError("Age cannot be negative!")
```
