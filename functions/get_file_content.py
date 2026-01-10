import os
from config import MAX_CHARS
from functions.helpers import check_file

def get_file_content(working_directory, file_path):
    try:
        valid_target, target_dir, target_file, file_name = check_file(working_directory, file_path)
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if not valid_target:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
        with open(target_file, "r") as f:
            return f.read(MAX_CHARS)
    except Exception as e:
        return f"Error: {e}"



