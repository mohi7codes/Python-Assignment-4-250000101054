import math
a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))
gcd = math.gcd(a, b)
lcm = abs(a * b) // gcd if gcd != 0 else 0
print("GCD:", gcd)
print("LCM:", lcm)