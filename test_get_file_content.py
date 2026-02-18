from functions.get_file_content import get_file_content

print(f"Lorem ipsum file: \n{get_file_content("calculator", "lorem.txt")}\n")
print(f"main file: \n{get_file_content("calculator", "main.py")}\n")
print(f"pkg/calculator.py file {get_file_content("calculator", "pkg/calculator.py")}\n")
print(f"/bin/cat {get_file_content("calculator", "/bin/cat")}\n")
print(f"pkg/does_not_exixt file {get_file_content("calculator", "pkg/does_not_exixt.py")}")