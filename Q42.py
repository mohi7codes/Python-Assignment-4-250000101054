from pathlib import Path
import importlib.util
src = "def add(a, b):\n    return a + b\ndef subtract(a, b):\n    return a - b\ndef multiply(a, b):\n    return a * b\ndef divide(a, b):\n    return a / b\n"
pth = Path("calc_module.py")
pth.write_text(src, encoding="utf-8")
sp = importlib.util.spec_from_file_location("calc_module", pth)
mod = importlib.util.module_from_spec(sp)
sp.loader.exec_module(mod)
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
print("Addition:", mod.add(a, b))
print("Subtraction:", mod.subtract(a, b))
print("Multiplication:", mod.multiply(a, b))
if b != 0:
    print("Division:", mod.divide(a, b))
else:
    print("Division by zero is not allowed.")