import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        working_path = os.path.abspath(working_directory)
        path = os.path.abspath(os.path.join(working_path, directory))
        
        # Validate that the path is within the working_directory
        try:
            common = os.path.commonpath([working_path, path])
            if common != working_path:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        except ValueError:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not os.path.isdir(path):
            return f'Error: "{directory}" is not a directory'

        dir_contents = os.listdir(path)
        
        files_info: list[str] = []
        for entry in dir_contents:
            entry_path = os.path.join(path, entry)
            file_size = os.path.getsize(entry_path)
            is_dir = os.path.isdir(entry_path)
            files_info.append(f"- {entry}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(files_info)
    except Exception as e:
        return f"Error: {e}"


# Schema / declaration for the function so the LLM knows how to call it
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)