def count_case(s):
    up = sum(char.isupper() for char in s)
    low = sum(char.islower() for char in s)
    return up, low
s = input("Enter a string: ")
up, low = count_case(s)
print("Uppercase characters:", up)
print("Lowercase characters:", low)