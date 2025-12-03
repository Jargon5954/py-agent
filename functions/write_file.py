import os

def write_file(working_directory, file_path, content):
    try:
        working_path = os.path.abspath(working_directory)
        file_full_path = os.path.abspath(os.path.join(working_path, file_path))
        
        # Validate that the file path is within the working_directory
        try:
            common = os.path.commonpath([working_path, file_full_path])
            if common != working_path:
                return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        except ValueError:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        # Create parent directories if they don't exist
        os.makedirs(os.path.dirname(file_full_path), exist_ok=True)
        
        # Write the file
        with open(file_full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


# Schema / declaration for the function so the LLM knows how to call it
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite a file within the working directory. Creates parent directories as needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file.",
            ),
        },
    ),
)
