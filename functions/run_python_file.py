import os
from functions.helpers import check_file
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        valid_target, target_dir, target_file, file_name = check_file(working_directory, file_path)
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file' 
        command = ["python", target_file]
        if args is not None:
            command.extend(args)
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )
        stderr = f"STDERR: {result.stderr}"
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}\n{stderr}"
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            return "No output produced"
        stdout = f"STDOUT: {result.stdout}"
        return f"{stdout}\n{stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
