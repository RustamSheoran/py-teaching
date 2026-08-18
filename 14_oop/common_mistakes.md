# Common Mistakes

1. **Forgetting `self`**
   If you write `def bark():` inside a class, it will crash when you call `dog.bark()`. Python automatically passes the object as the first argument, so you MUST accept it: `def bark(self):`.
2. **Forgetting `self.` when accessing attributes**
   Inside a method, if you want to print the dog's name, `print(name)` will fail. You must tell Python WHICH name. Use `print(self.name)`.
