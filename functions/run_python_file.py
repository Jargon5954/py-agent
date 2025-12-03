import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    try:
        working_path = os.path.abspath(working_directory)
        file_full_path = os.path.abspath(os.path.join(working_path, file_path))
        
        # Validate that the file path is within the working_directory
        try:
            common = os.path.commonpath([working_path, file_full_path])
            if common != working_path:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        except ValueError:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(file_full_path):
            return f'Error: File "{file_path}" not found.'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file.'
        
        cmd = ['python', file_full_path] + args
        try:
            completed = subprocess.run(
                cmd,
                cwd=working_path,
                capture_output=True,
                text=True,
                timeout=30
            )
        except subprocess.TimeoutExpired:
            return 'Error: executing Python file: Process timed out after 30 seconds.'
        
        output = []
        if completed.stdout:
            output.append(f'STDOUT:\n{completed.stdout}')
        if completed.stderr:
            output.append(f'STDERR:\n{completed.stderr}')
        if completed.returncode != 0:
            output.append(f'Process exited with code {completed.returncode}')
        if not output:
            return 'No output produced'
        return '\n'.join(output)
    except Exception as e:
        return f'Error: executing Python file: {e}'


# Schema / declaration for the function so the LLM knows how to call it
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file within the working directory with optional args and return stdout/stderr.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the script.",
            ),
        },
    ),
)
