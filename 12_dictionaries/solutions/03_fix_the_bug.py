user = {"name": "Alice"}

# We must either add the key first:
user["age"] = 25
print(user["age"])

# Or use the .get() method which doesn't crash if the key is missing (it returns None):
# print(user.get("age"))
