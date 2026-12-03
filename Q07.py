import math
num = int(input("Enter a non-negative integer: "))
if num >= 0:
    print("Factorial:", math.factorial(num))
else:
    print("Factorial is not defined for negative integers.")