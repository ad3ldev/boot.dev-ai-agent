import os
from functions.helpers import check_directory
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
