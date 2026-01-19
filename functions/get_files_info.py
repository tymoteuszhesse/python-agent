import os
from google.genai import types
def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_target_directory = os.path.abspath(full_path)
    path_name = f"'{directory}'"
    if directory == ".":
        path_name = "current"
    print(f"Result for {path_name} directory:")
    if not absolute_target_directory.startswith(absolute_working_directory):
        return f'   Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        return f'   Error: "{directory}" is not a directory'
    result = []
    for file_name in os.listdir(full_path):
        if file_name == "__pycache__":
            continue
        result.append(get_file_info(file_name, full_path))
    return '\n'.join(result)
    
def get_file_info(file_name, path):
    full_path = os.path.join(path, file_name)
    try:
        file_size = os.path.getsize(full_path)
        is_dir = os.path.isdir(full_path)
    except Exception as e:
        return f"   Error: {e}"
    return f" - {file_name}: file_size={file_size} bytes, is_dir={is_dir}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)