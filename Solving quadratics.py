import math
print("Welcome to the Quadratic Equation")
print("ax**2 + b*x + c=0")
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))
d = b**2 - 4*a*c
if d > 0:
    x1 = (-b+(math.sqrt(d))) / (2*a)
    x2 = (-b-(math.sqrt(d))) / (2*a)
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")
elif d == 0:
    x = -b / (2*a)
    print(f"x = {x}")
else:
    real = -b / (2*a)
    imaginary = math.sqrt(-d) / (2*a)
    print("No real solution")
    print(f"Complex roots: {real} + {imaginary}i and {real} - {imaginary}i")