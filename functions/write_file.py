import os
from functions import utils

def write_file(working_directory, file_path, content):
    full_path = utils.to_full_path(working_directory, file_path)
    if utils.is_outside_working_directory(working_directory, full_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(os.path.dirname(full_path)):
        try:
            os.makedirs(os.path.dirname(full_path))
        except Exception as e:
            return f"   Error: {e}"
    try:
        with open(full_path, "w") as f:
            f.write(content)
    except Exception as e:
        return f"   Error: {e}"     
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'   