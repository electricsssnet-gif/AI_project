
    
import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
 

def get_files_info(working_directory, directory="."):
    """
    Scans a directory within a limited working_directory and returns
    a formatted string with file information.
    """
    
    
    
    
    
    
    
    
    
    try:
        
        
        
        
        
        
        
        
        # Get the absolute path of the working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the full path to the target directory
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Validate that the target directory is within the working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if the target is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # Iterate over the items in the target directory and build the result string
        file_info_list = []
        for item_name in os.listdir(target_dir):
            item_path = os.path.join(target_dir, item_name)
            is_dir = os.path.isdir(item_path)
            # Use os.stat for file size, st_size attribute
            file_size = os.stat(item_path).st_size
            file_info_list.append(f'- {item_name}: file_size={file_size} bytes, is_dir={is_dir}')

        return "\n".join(file_info_list)






    except OSError as e:
        # Catch any OS-level errors (e.g., permission denied, directory doesn't exist)
        return f"Error: {e}"