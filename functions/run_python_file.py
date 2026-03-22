import os
import subprocess
import pathlib
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    """
    Runs a Python file within a specified working directory using a subprocess.
    """
    try:
        # 1. Resolve and check paths
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Check if file_path is outside working_directory
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if file_path exists and is a regular file
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # Check if the file is a Python file
        if not file_path.lower().endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        # 2. Build the command
        command = ["python", abs_file_path]
        if args:
            command.extend(args)

        # 3. Run the subprocess
        result = subprocess.run(
            command,
            cwd=working_directory, # Set the working directory for the subprocess
            capture_output=True,   # Capture stdout and stderr
            text=True,             # Decode output to strings
            timeout=30             # Set a timeout of 30 seconds
        )

        # 4. Build the output string
        output_lines = []
        if result.returncode != 0:
            output_lines.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            if result.returncode == 0:
                 output_lines.append("No output produced")
        else:
            if result.stdout:
                output_lines.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output_lines.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output_lines)

    except subprocess.TimeoutExpired as e:
        return f"Error: executing Python file: process timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"

if __name__ == "__main__":
    # Example usage (adjust paths as necessary for your project structure)
    # The 'calculator' directory needs to exist relative to where this script is run from for this example to work.
    print(run_python_file("..", "functions/run_python_file.py"))
