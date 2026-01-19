from functions import utils
import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    full_path = utils.to_full_path(working_directory, file_path)
    absolute_path = os.path.abspath(full_path)
    absolute_dir = os.path.abspath(working_directory)
    if utils.is_outside_working_directory(working_directory, full_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(absolute_path):
        return f'Error: File "{file_path}" not found.'
    file_name = os.path.basename(file_path)
    if not file_name.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        cmd = ["python3", absolute_path]
        if args:
            cmd.extend(args)    
        completed_process = subprocess.run(args=cmd, timeout=30, capture_output=True, text=True, cwd=absolute_dir)
        if not completed_process.stdout.strip() and not completed_process.stderr.strip():
            return "No output produced"
        response = f'STDOUT: {completed_process.stdout}, STDERR: {completed_process.stderr}'
        if completed_process.returncode != 0:
            response += f', "Process exited with code {completed_process.returncode}"'
        return response
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    
         
    