import math
x = float(input("Enter a number: "))
if x >= 0:
    res = math.sqrt(x) + math.pow(x, 2) + math.sin(math.radians(x))
    print("sqrt(x) + x squared + sin(x degrees) =", res)
else:
    print("Enter a non-negative number.")