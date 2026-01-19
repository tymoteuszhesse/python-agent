
import os

def to_full_path(working_directory, file_path):
    return os.path.join(working_directory, file_path)

def is_outside_working_directory(working_directory, full_path):
    absolute_working_directory = os.path.abspath(working_directory)
    absolute_target_directory = os.path.abspath(full_path)
    if not absolute_target_directory.startswith(absolute_working_directory):
        return True