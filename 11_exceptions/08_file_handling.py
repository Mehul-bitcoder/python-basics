# file = open("sample.txt", "w")

# try:
#     file.write("Hello, World!\n")
#     file.write("Welcome to file handling in Python.\n")
# finally:
#     file.close()

with open("sample.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Welcome to file handling in Python.\n")
# File is automatically closed after the with block
