# 1. Define the blueprint
class Dog:
    def __init__(self, dog_name, dog_breed):
        self.name = dog_name
        self.breed = dog_breed
        
    def bark(self):
        print(self.name, "says Woof!")

# 2. Create the objects
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Max", "Bulldog")

# 3. Use the objects
print(dog1.breed)
dog1.bark()
dog2.bark()
