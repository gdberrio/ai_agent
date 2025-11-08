import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the specified python file, with optional arguments. File needs to end in .py.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the file to be executed, relative to working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The optional arguments to be run, as a list.",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    abs_wd = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(full_path)
    dir_name = os.path.dirname(abs_file_path)

    if not abs_file_path.startswith(abs_wd):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: File "{file_path}" not found'

    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        completed_process = subprocess.run(['python', file_path, *args], timeout=30, capture_output=True, cwd=dir_name)
    except Exception as e:
        return f'Error: executing Python file: {e}"'

    completed_message = f'STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}'
    if completed_process.returncode != 0:
        completed_message += f'Process exited with code {completed_process.returncode}'


    return completed_message

