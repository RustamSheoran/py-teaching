# Functions

A function is a reusable block of code. 
Instead of writing the same 10 lines of code in 5 different places, you can write a function once, and **call** it 5 times.

## Defining and Calling
You create a function using `def`.

```python
def say_hello():
    print("Hello!")
```
Notice nothing happens yet! You just built the machine, but you haven't turned it on.
To turn it on, you **call** it:
```python
say_hello()
```

## Parameters (Inputs)
Functions can take inputs.
```python
def greet(name):
    print("Hello", name)

greet("Alice") # Prints: Hello Alice
```

## Return Values (Outputs)
Instead of just printing, a function can give a value BACK to you, so you can save it in a variable.
```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result) # Prints 8
```

### Return vs Print
* `print` just puts text on the screen for the human. The computer forgets it.
* `return` gives the data back to the program so the computer can use it later.

## Default Arguments
You can give parameters default values.
```python
def greet(name="Stranger"):
    print("Hello", name)

greet() # Uses "Stranger"
greet("Bob") # Uses "Bob"
```
