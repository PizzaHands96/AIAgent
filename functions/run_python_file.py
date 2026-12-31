import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path, file_path))

        if os.path.commonpath([working_path, target_path]) != working_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        if args:
            command.extend(args)

        result = subprocess.run(command, cwd=working_path, capture_output=True, text=True, timeout=30)
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "executes a python file from a specified file path relative to the working directory, providing standard output, standard error, and exit code if it is not 0",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to execute file from, relative to the working directory (default is the working directory itself)",
                },
                "args": {
                    "type": "list of strings",
                    "description": "list of arguments to provide to a function if needed (default is None)"
                },
            },
            "required": ["file_path"],
        },
    },
}
