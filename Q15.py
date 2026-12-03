def even_odd(n):
    if n % 2 == 0:
        return "Even"
    return "Odd"
num = int(input("Enter an integer: "))
print(even_odd(num))