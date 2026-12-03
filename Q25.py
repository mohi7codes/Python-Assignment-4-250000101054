def text_length(s):
    cnt = 0
    for char in s:
        cnt += 1
    return cnt
s = input("Enter a string: ")
print("Length:", text_length(s))