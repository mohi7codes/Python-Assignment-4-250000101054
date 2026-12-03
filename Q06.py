import math
num = float(input("Enter a non-negative number: "))
if num >= 0:
    print("Square root:", math.sqrt(num))
else:
    print("A real square root requires a non-negative number.")