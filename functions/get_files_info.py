import os
from functions.helpers import check_directory

def get_files_info(working_directory, directory="."):
    try:
        valid_target, target_dir = check_directory(working_directory, directory)
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        print(f"Result for {"current" if directory == "." else f"\'{directory}\'"} directory:")
        if not valid_target:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        files = []
        for i in os.listdir(target_dir):
            path = os.path.join(target_dir, i)
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            files.append(f"- {i}: file_size={size} bytes, is_dir={is_dir}")
        return "\n".join(files)
    except Exception as e:
        return f"Error: {e}"
