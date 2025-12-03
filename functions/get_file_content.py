import os
from functions.config import MAX_FILE_CONTENT_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        working_path = os.path.abspath(working_directory)
        file_full_path = os.path.abspath(os.path.join(working_path, file_path))
        
        # Validate that the file path is within the working_directory
        try:
            common = os.path.commonpath([working_path, file_full_path])
            if common != working_path:
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        except ValueError:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        # Check if the file exists and is a regular file
        if not os.path.isfile(file_full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Read the file content
        with open(file_full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Truncate if necessary
        if len(content) > MAX_FILE_CONTENT_CHARS:
            content = content[:MAX_FILE_CONTENT_CHARS]
            content += f'\n\n[...File "{file_path}" truncated at {MAX_FILE_CONTENT_CHARS} characters]'
        
        return content
    except Exception as e:
        return f"Error: {e}"


# Schema / declaration for the function so the LLM knows how to call it
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a file (truncated to a safe limit), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory.",
            ),
        },
    ),
)
