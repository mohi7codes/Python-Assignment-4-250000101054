def digit_sum(n):
    return sum(int(d) for d in str(abs(n)))
num = int(input("Enter an integer: "))
print("Sum of digits:", digit_sum(num))