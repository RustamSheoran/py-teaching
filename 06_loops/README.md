# Loops

Sometimes you want the computer to repeat an instruction multiple times. You don't want to type `print("Hello")` 100 times!

## The `while` loop
A `while` loop keeps repeating a block of code AS LONG AS a condition is True.

```python
count = 0
while count < 3:
    print(count)
    count = count + 1
```

### Flow Diagram of a while loop
```text
        ┌───────────┐
        │   Start   │ (count = 0)
        └─────┬─────┘
              ↓
        ┌───────────┐
        │ count < 3?│ ── No ──→ (Exit Loop)
        └─────┬─────┘
         Yes  │ 
              ↓    
        ┌─────────┐
        │print(count)
        └────┬────┘
             ↓
        ┌──────────────┐
        │count = count+1│
        └────┬─────────┘
             │
             └──────────→ (Back to condition)
```

## The `for` loop
A `for` loop repeats a specific number of times, or goes through a collection of items (like characters in a string).
To repeat code a specific number of times, use `range()`.

```python
for i in range(3):
    print("Hello")
```
`range(3)` produces `0, 1, 2`.

## `break` and `continue`
* `break` instantly escapes/destroys the loop completely.
* `continue` skips the rest of the current loop iteration and jumps back to the condition at the top.
