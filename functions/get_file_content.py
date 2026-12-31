import os

def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path, file_path))

        if os.path.commonpath([working_path, target_path]) != working_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path, mode="r") as file:
            content = file.read(10000)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at 10,000 characters]'
            return content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Opens and reads a file using a specified file path relative to the working directory, truncating the content to 10,000 characters and providing it",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to read file from, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"],
        },
    },
}
