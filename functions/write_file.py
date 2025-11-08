import os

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

