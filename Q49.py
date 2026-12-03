from pathlib import Path
import importlib.util
src = "def total(marks):\n    return sum(marks)\ndef average(marks):\n    return sum(marks) / len(marks) if marks else 0\n"
pth = Path("marks_module.py")
pth.write_text(src, encoding="utf-8")
sp = importlib.util.spec_from_file_location("marks_module", pth)
mod = importlib.util.module_from_spec(sp)
sp.loader.exec_module(mod)
m = [float(x) for x in input("Enter marks separated by spaces: ").split()]
print("Total marks:", mod.total(m))
print("Average marks:", mod.average(m))