def fact(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res
num = int(input("Enter a non-negative integer: "))
if num >= 0:
    print("Factorial:", fact(num))
else:
    print("Enter a non-negative integer.")