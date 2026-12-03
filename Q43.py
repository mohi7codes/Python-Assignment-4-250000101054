import math
num = int(input("Enter a non-negative integer: "))
if num >= 0:
    print("Square root:", math.sqrt(num))
    print("Factorial:", math.factorial(num))
else:
    print("Enter a non-negative integer.")