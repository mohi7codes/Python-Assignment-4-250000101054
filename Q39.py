val = 10
def change_value():
    global val
    val = 25
print("Before function:", val)
change_value()
print("After function:", val)