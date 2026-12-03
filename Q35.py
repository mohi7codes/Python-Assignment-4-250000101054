def sum_product(a, b):
    return a + b, a * b
x = float(input("Enter the first number: "))
y = float(input("Enter the second number: "))
tot, prod = sum_product(x, y)
print("Sum:", tot)
print("Product:", prod)