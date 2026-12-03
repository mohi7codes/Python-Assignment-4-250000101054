import math
num = float(input("Enter a non-negative number: "))
if num >= 0:
    print("Ceiling:", math.ceil(num))
    print("Floor:", math.floor(num))
    print("Square root:", math.sqrt(num))
else:
    print("Ceil and floor are defined, but square root needs a non-negative number.")
    print("Ceiling:", math.ceil(num))
    print("Floor:", math.floor(num))