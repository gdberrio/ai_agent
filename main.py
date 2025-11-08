import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.

    Once you have reached your final response, and have no more function_calls to make, start you answer with 'COMPLETED - FINAL ANSWER:'
    """

    model = "gemini-2.0-flash-001"

    verbose = "--verbose" in sys.argv[1:]
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]

    if not args:
        print("Usage: python main.py <prompt>")
        sys.exit(1)

    user_prompt = " ".join(args)
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    for iteration in range(0, 20):
        response = client.models.generate_content(model=model, contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),)

        try:
            for response_candidates in response.candidates:
                messages.append(response_candidates.content)
        except Exception as e:
            print(f"Error: no candidates {e}")

        if response.function_calls:
            for function_call_part in response.function_calls:
                print(f"Calling function: {function_call_part.name}({function_call_part.args})")
                function_call_result = call_function(function_call_part, verbose=verbose)
                if not function_call_result.parts[0].function_response.response:
                    raise NameError('Function call failed')
                print(f"-> {function_call_result.parts[0].function_response.response}")
                function_response = types.Content(
                    role="user", # Remember the role!
                    parts=[
                        types.Part.from_function_response(
                            name=function_call_part.name,
                            response=function_call_result.parts[0].function_response.response,
                        ),
                    ],
                )
                messages.append(function_response)
                    
        if "COMPLETED - FINAL ANSWER:" in response.text:
            print(f"Final response: {response.text}")
            print(40*"=")
            print(f"Final messages list: {messages}")
            if verbose:
                prompt_tokens = response.usage_metadata.prompt_token_count
                response_tokens = response.usage_metadata.candidates_token_count
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")
            break


if __name__ == "__main__":
    main()
