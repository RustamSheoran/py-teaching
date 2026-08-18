# Object Oriented Programming (OOP)

In the real world, everything is an **Object**. 
A Student is an object. They have data (name, age) and actions they can do (study, take exam).

Up until now, our data (variables) and actions (functions) were separate.
OOP allows us to group them together into a single unit called a **Class**.

## What is a Class?
A Class is a **blueprint**.
It's like a cookie cutter. The cookie cutter isn't a cookie, but you use it to stamp out cookies.

```python
class Student:
    pass # pass just means "empty for now"
```

## Creating Objects
Once we have a blueprint, we can create actual objects (the cookies).

```python
alice = Student()
bob = Student()
```

## Attributes
Attributes are variables that belong to the object.
```python
alice.name = "Alice"
alice.age = 20
```

## Methods and `self`
Methods are functions that belong to the object.
Every method inside a class MUST have `self` as its first parameter. `self` refers to the specific object (e.g., Alice) that is performing the action.
```python
class Student:
    def introduce(self):
        print("Hi, I am", self.name)

alice = Student()
alice.name = "Alice"
alice.introduce() # Prints: Hi, I am Alice
```

## The `__init__` Method
Instead of setting attributes one by one, we use a special initialization method called `__init__`. It runs automatically when the object is created.
```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

alice = Student("Alice", 20)
```
