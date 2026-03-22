from functions.run_python_file import run_python_file
import os

def run_tests():
    print("--- Running Test Cases for run_python_file ---")

    # Test case 1: Basic execution (should print usage instructions)
    print("\n* Test 1: Basic execution")
    result = run_python_file("calculator", "main.py")
    print(result)

    # Test case 2: Execution with arguments (should run calculator)
    print("\n* Test 2: Execution with arguments")
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)

    # Test case 3: Running a test file (should run successfully)
    print("\n* Test 3: Running tests.py")
    result = run_python_file("calculator", "tests.py")
    print(result)

    # Test case 4: File outside working directory (should return error)
    print("\n* Test 4: File outside working directory")
    result = run_python_file("calculator", "../main.py")
    print(result)

    # Test case 5: Nonexistent file (should return error)
    print("\n* Test 5: Nonexistent file")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)

    # Test case 6: Not a Python file (should return error)
    print("\n* Test 6: Not a Python file")
    result = run_python_file("calculator", "lorem.txt")
    print(result)

if __name__ == "__main__":
    run_tests()

