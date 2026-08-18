# Input and Output

You know how to show output using `print()`. But how do we get **input** from the user?

## The `input()` function
The `input()` instruction pauses the program and waits for the user to type something on the keyboard and press Enter.
It always gives you back a **String (Text)**.

```python
name = input("Enter your name: ")
print("Hello,")
print(name)
```

## Type Conversion
What if we want the user to type a number?
Because `input()` always gives us text, if the user types `18`, Python sees it as the text `"18"`, not the number `18`.

We have to convert it:
* `int()` turns text into an integer (whole number).
* `float()` turns text into a decimal number.
* `str()` turns a number into text.
