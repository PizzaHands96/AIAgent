import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_path, directory))

        if os.path.commonpath([working_path, target_path]) != working_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_path):
            return f'Error: "{directory}" is not a directory'
        #return f'Success: "{directory}" is within the working directory'

        contents = os.listdir(target_path)
        files_info = []
        for item in contents:
            name = f"{item}"
            size = os.path.getsize(os.path.join(target_path, item))
            is_dir = os.path.isdir(os.path.join(target_path, item))
            file_info = f"- {name}: file_size={size} bytes, is_dir={is_dir}"
            files_info.append(file_info)
        return "\n".join(files_info)

    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
