import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if type(api_key) == None:
        raise RuntimeError("Unable to resolve Gemini API Key: Is it configured in your .env file?")

    # Generate a client using the API Key
    client = genai.Client(api_key=api_key)

    # Prompt for input
    parser = argparse.ArgumentParser(description="Py-ChatBot")
    # The prompt named argument
    parser.add_argument("prompt", type=str, help="Pass your prompt to the AI here")
    # The verbose flag
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Store the messages
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

    # Model Name
    model = "gemini-2.5-flash"

    # Declare available tools to the model (we'll inject the working_directory when calling)
    available_functions = types.Tool(function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ])

    # Run the model in a loop so it can call tools and continue reasoning.
    max_iters = 20
    iteration = 0
    tool_responses = []

    while iteration < max_iters:
        iteration += 1
        try:
            response = client.models.generate_content(
                model=model,
                contents=messages,
                config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),
            )
        except Exception as e:
            print(f"Error calling model: {e}")
            break

        # Check that the metadata is valid
        if type(response.usage_metadata) == None:
            raise RuntimeError("No usage data, check that the API Key is valid.")

        # Optionally print token usage
        meta = response.usage_metadata
        if args.verbose:
            print(f"User prompt: {args.prompt}")
            print(f"Prompt tokens: {meta.prompt_token_count}")
            print(f"Response tokens: {meta.candidates_token_count}")

        # Add each candidate's content to the conversation messages so the model has the full state
        if response.candidates:
            for cand in response.candidates:
                if getattr(cand, "content", None):
                    # candidate.content is already a types.Content
                    messages.append(cand.content)

        # If the model produced function call parts, invoke them via call_function
        function_calls = getattr(response, "function_calls", None)
        tool_responses = []
        if function_calls:
            for function_call_part in function_calls:
                function_call_result = call_function(function_call_part, verbose=args.verbose)

                # verify we have a function_response
                try:
                    fr = function_call_result.parts[0].function_response.response
                except Exception:
                    raise RuntimeError("Function call did not return a valid function response")

                # collect the Part objects
                tool_responses.append(function_call_result.parts[0])

            # Convert the tool responses into a single user message and append to messages
            if tool_responses:
                # types.Content expects parts to be a list of types.Part
                followup = types.Content(role="user", parts=tool_responses)
                messages.append(followup)

            # continue the loop so the model can react to the tool outputs
            continue

        # No function calls: check if the model provided final text
        final_text = getattr(response, "text", None)
        if final_text and final_text.strip():
            print(final_text)
            break

    else:
        print("Max iterations reached without a final response.")

if __name__ == "__main__":
    main()
