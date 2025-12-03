import json
from google.genai import types

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file


def call_function(function_call_part, verbose=False):
    """Dispatch a FunctionCall to the local implementation.

    function_call_part: types.FunctionCall-like object with .name and .args
    verbose: if True, print detailed info
    Returns a types.Content with a from_function_response part.
    """
    function_name = getattr(function_call_part, "name", None)
    raw_args = getattr(function_call_part, "args", None)

    # Print according to verbosity
    if verbose:
        print(f"Calling function: {function_name}({raw_args})")
    else:
        print(f" - Calling function: {function_name}")

    # Parse args if they are a JSON string
    kwargs = {}
    if isinstance(raw_args, str):
        try:
            kwargs = json.loads(raw_args)
        except Exception:
            kwargs = {}
    elif isinstance(raw_args, dict):
        kwargs = dict(raw_args)

    # Ensure working_directory is injected and locked to ./calculator
    kwargs["working_directory"] = "./calculator"

    # Map function names to callables
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    func = function_map[function_name]
    try:
        result = func(**kwargs)
    except Exception as e:
        result = f"Error: {e}"

    function_result = types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )

    if verbose:
        try:
            print(f"-> {function_result.parts[0].function_response.response}")
        except Exception:
            print("-> (no function response available)")

    return function_result
