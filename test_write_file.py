from functions.write_file import write_file

print(f"Result for current directory: \n{write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")}\n")
print(f"Result for 'pkg' directory {write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")}\n")
print(f"Result for '/bin' directory {write_file("calculator", "/tmp/temp.txt", "this should not be allowed")}\n")
