# Conditions (If Statements)

Up until now, our programs ran from top to bottom, executing every single line.
But what if we want the computer to make a decision? What if we want it to skip some lines based on a condition?

## The `if` statement
We use `if` to check a condition. If the condition is True, the indented code block runs.
If it is False, the code block is skipped.

```python
age = 20
if age >= 18:
    print("You are an adult.")
```

## `else`
What if the condition is False? We can use `else` to provide an alternative.

```python
if age >= 18:
    print("You are an adult.")
else:
    print("You are a child.")
```

## `elif` (Else If)
If you have multiple conditions, use `elif`.

```python
if age >= 65:
    print("Senior")
elif age >= 18:
    print("Adult")
else:
    print("Child")
```

## Indentation
Notice the spaces before `print()`? That's called **indentation**. 
Python uses spaces to know which lines belong inside the `if` block. Usually, it's 4 spaces.
