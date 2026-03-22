

import os
import config
from google.genai import types  # added for schema definition
from config import MAX_CHARS  # added for file content limit


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory, file_path):
    """
    Reads the content of a file within a specific working directory, with a size limit.
    """
    # Combine the working directory and file path to get the full path
    full_path = os.path.join(working_directory, file_path)
    # Normalize path to resolve '..' and other path components
    normalized_path = os.path.normpath(full_path)
    # Ensure the normalized path is an absolute path for security checks
    absolute_path = os.path.abspath(normalized_path)

    # Security check: ensure the file path is within the permitted working directory
    if not absolute_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    try:
        # Check if the path exists and is a regular file
        if not os.path.exists(absolute_path) or not os.path.isfile(absolute_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Open and read the file with the configured limit
        with open(absolute_path, 'r', encoding='utf-8') as f:
            content = f.read(config.MAX_CHARS)
            # Check if the file was larger than the limit
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'
        
        return content

    except Exception as e:
        # Catch any other potential errors (e.g., permission errors, encoding issues)
        return f'Error: {str(e)}'
