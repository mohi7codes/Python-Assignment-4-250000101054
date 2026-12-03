val = "Global value"
def show_value():
    val = "Local value"
    print("Inside function:", val)
show_value()
print("Outside function:", val)