def add(a, b): return a + b
def sub(a, b): return a - b
def mult(a, b): return a * b
def div(a, b): 
    if b == 0: return "Error"
    return a / b

while True:
    print("\n1. Add | 2. Sub | 3. Mult | 4. Div | 5. Quit")
    choice = input("Choice: ")
    if choice == '5':
        break
        
    x = float(input("Number 1: "))
    y = float(input("Number 2: "))
    
    if choice == '1': print("Result:", add(x,y))
    elif choice == '2': print("Result:", sub(x,y))
    elif choice == '3': print("Result:", mult(x,y))
    elif choice == '4': print("Result:", div(x,y))
