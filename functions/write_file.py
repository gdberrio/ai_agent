import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to file specified. If the path does not exists, it will be created. The file path is constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the file to be read. relative to working directory."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to be written to the file path."
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    abs_wd = os.path.abspath(working_directory)
    full_path = os.path.join(working_directory, file_path)
    abs_file_path = os.path.abspath(full_path)
    dir_name = os.path.dirname(abs_file_path)

    if not abs_file_path.startswith(abs_wd):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        os.makedirs(dir_name)
    except FileExistsError:
        print('Directory already exists')
    except Exception as e:
        return f'Error: exception when creation directory {e}'


    try:
        with open(abs_file_path, "w") as file:
            file.write(content)
    except Exception as e:
        return f'Error: exception when writing contents to file {e}'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

