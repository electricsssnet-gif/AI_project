import os
from functions.file_ops import write_file

# Setup: create calculator directory
if not os.path.exists("calculator"):
    os.makedirs("calculator")

# Test Cases
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
