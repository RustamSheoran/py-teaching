import math
a = float(input('Enter a: '))
b = float(input('Enter b: '))
c = float(input('Enter c: '))

d = (b**2) - (4*a*c)

if d < 0:
    print("No real roots")
elif d == 0:
    root = -b / (2*a)
    print("One root:", root)
else:
    root1 = (-b + math.sqrt(d)) / (2*a)
    root2 = (-b - math.sqrt(d)) / (2*a)
    print("Roots are:", root1, "and", root2)
