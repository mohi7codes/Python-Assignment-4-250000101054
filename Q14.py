def powers(n):
    return n * n, n * n * n
num = float(input("Enter a number: "))
sq, cube = powers(num)
print("Square:", sq)
print("Cube:", cube)