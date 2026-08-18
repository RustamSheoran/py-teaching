import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f"Point({self.x}, {self.y})"
        
    def distance(self, other_point):
        dx = self.x - other_point.x
        dy = self.y - other_point.y
        return math.sqrt(dx**2 + dy**2)

p1 = Point(0, 0)
p2 = Point(3, 4)

print(p1)
print(p2)
print("Distance:", p1.distance(p2))
