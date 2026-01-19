import os
from functions import utils
from functions.config import MAX_CHARS

def get_file_content(working_directory, file_path):
    full_path = utils.to_full_path(working_directory, file_path)
    if utils.is_outside_working_directory(working_directory, full_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if os.path.getsize(full_path) > MAX_CHARS:
                file_content_string += f'\n[...File "{file_path}" truncated at 10000 characters]'
            return file_content_string
    except Exception as e:
        return f"   Error: {e}"
    
        