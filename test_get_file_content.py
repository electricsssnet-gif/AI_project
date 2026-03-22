## test_get_file_content.py
import functions.get_file_content
#from functions.get_file_content import get_file_content

#from functions.get_files_info import get_files_info

#from functions.get_file_content import get_file_content

import config
import os

# Helper function to print test results clearly
def print_test_result(name, result):
    print(f"--- Test Case: {name} ---")
    if isinstance(result, str) and result.startswith("Error:"):
        print(f"Result: {result}\n")
    else:
        # For truncated content, just show summary
        print(f"Content length: {len(result)}")
        if result.endswith(f'[...File "lorem.txt" truncated at {config.MAX_CHARS} characters]'):
            print("Truncation message confirmed.")
        print("Test passed.\n")

# Make sure the lorem.txt file exists for testing
# You should generate about 20,000 chars of lorem ipsum text and save it to 'calculator/lorem.txt'
lorem_file_path = os.path.join("calculator", "lorem.txt")
if not os.path.exists("calculator"):
    os.makedirs("calculator")
if not os.path.exists(lorem_file_path):
    with open(lorem_file_path, "w") as f:
        f.write("a"*20000) # Placeholder if you don't generate actual lorem ipsum

# --- Run Test Cases ---

# Test 1: Truncation of lorem.txt
result1 = functions.get_file_content.get_file_content("calculator", "lorem.txt")
#print_test_result("Truncation Test", result1)
print(result1)





# Test 2: Reading a standard Python file (assuming main.py exists in 'calculator' dir)
# If main.py doesn't exist, create an empty one for the test
main_py_path = os.path.join("calculator", "main.py")
if not os.path.exists(main_py_path):
    with open(main_py_path, "w") as f:
        f.write("# main.py placeholder")

result2 = functions.get_file_content.get_file_content("calculator", "main.py")
#print_test_result("Read main.py", result2)
print(result2)

# Test 3: Reading a file in a subdirectory (assuming pkg/calculator.py exists)
# Create a dummy file for the test
pkg_path = os.path.join("calculator", "pkg")
if not os.path.exists(pkg_path):
    os.makedirs(pkg_path)
pkg_calc_path = os.path.join(pkg_path, "calculator.py")
if not os.path.exists(pkg_calc_path):
    with open(pkg_calc_path, "w") as f:
        f.write("# pkg/calculator.py placeholder")

result3 = functions.get_file_content.get_file_content("calculator", "pkg/calculator.py")
#print_test_result("Read pkg/calculator.py", result3)
print(result3)

# Test 4: Path outside working directory (security check)
result4 = functions.get_file_content.get_file_content("calculator", "/bin/cat")
#print_test_result("Path Traversal Test (/bin/cat)", result4)
print(result4)

# Test 5: Non-existent file
result5 = functions.get_file_content.get_file_content("calculator", "pkg/does_not_exist.py")
#print_test_result("Non-existent File Test", result5)
print(result5)



