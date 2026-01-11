import os
from config import MAX_CHARS
from functions.helpers import check_file
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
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



