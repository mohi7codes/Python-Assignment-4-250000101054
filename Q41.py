from pathlib import Path
import importlib.util
pth = Path("square_module.py")
pth.write_text("def square(num):\n    return num * num\n", encoding="utf-8")
sp = importlib.util.spec_from_file_location("square_module", pth)
mod = importlib.util.module_from_spec(sp)
sp.loader.exec_module(mod)
num = float(input("Enter a number: "))
print("Square:", mod.square(num))