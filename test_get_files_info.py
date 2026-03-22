from functions.get_files_info import get_files_info
import os

def run_tests():
    print("Running tests for get_files_info function:")

    # Get the project root to adjust paths if necessary for the test environment
    # Assuming the current script is in the project root
    project_root = os.path.dirname(os.path.abspath(__file__))

    # Test 1: List current directory within 'calculator' working directory
    working_dir_1 = os.path.join(project_root, "calculator")
    print(f"\nget_files_info('{working_dir_1}', '.'):")
    result_1 = get_files_info(working_dir_1, ".")
    print(f"Result for current directory:\n{result_1}")

    # Test 2: List 'pkg' directory within 'calculator' working directory
    working_dir_2 = os.path.join(project_root, "calculator")
    print(f"\nget_files_info('{working_dir_2}', 'pkg'):")
    result_2 = get_files_info(working_dir_2, "pkg")
    print(f"Result for 'pkg' directory:\n{result_2}")

    # Test 3: List an invalid directory outside the working directory (absolute path)
    # Using a common system path as an example
    print("\nget_files_info('calculator', '/bin'):")
    result_3 = get_files_info("calculator", "/bin")
    print(f"Result for '/bin' directory:\n{result_3}")

    # Test 4: List an invalid directory outside the working directory (relative path)
    print("\nget_files_info('calculator', '../'):")
    result_4 = get_files_info("calculator", "../")
    print(f"Result for '../' directory:\n{result_4}")

if __name__ == "__main__":
    # Note: Depending on your exact directory setup, you may need to
    # adjust the working_dir variables in the test calls to correctly
    # point to your 'calculator' directory. The paths used above assume
    # the test script is in the project root.
    run_tests()
    