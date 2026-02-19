from functions.run_python_file import run_python_file

print(f"Result for 1: {run_python_file("calculator", "main.py")}\n")
print(f"Result for 2: {run_python_file("calculator", "main.py", ["3 + 5"])}\n")
print(f"Result for 3: {run_python_file("calculator", "tests.py")}\n")
print(f"Result for 4: {run_python_file("calculator", "../main.py")}\n")
print(f"Result for 5: {run_python_file("calculator", "nonexistent.py")}\n")
print(f"Result for 6: {run_python_file("calculator", "lorem.txt")}")

