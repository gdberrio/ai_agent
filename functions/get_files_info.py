import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
            ),
        },
    ),
)

def get_files_info(working_directory, directory=None):
    if directory:
        full_path = os.path.join(working_directory, directory)
    else:
        full_path = working_directory

    abs_path = os.path.abspath(working_directory)
    abs_path_full_path = os.path.abspath(full_path)

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    if directory == ".":
        print("Result for current directory:")
    else:
        print(f"Result for '{directory}' directory:")

    if  not abs_path_full_path.startswith(abs_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    try:

        contents_dir = os.listdir(abs_path_full_path)

        return_string = ""
        for item in contents_dir:
            file_size = os.path.getsize(os.path.join(full_path, item))
            is_dir = os.path.isdir(os.path.join(full_path, item))
            return_string += f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"

    except Exception as e:
        return f"Error: {e}"

    return return_string
