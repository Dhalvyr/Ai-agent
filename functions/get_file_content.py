import os

from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        absolute_working_dir = os.path.abspath(working_directory)
        full_file_path = os.path.normpath(
            os.path.join(absolute_working_dir, file_path)
        )
        valid_target_dir = os.path.commonpath(
                [absolute_working_dir, 
                full_file_path]
                ) == absolute_working_dir
        if valid_target_dir == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(full_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads files in a specified file path relative to the working directory, returning up to the first 10 000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to files from, relative to the working directory.",
            ),
        }, required=["file_path"]
    ),
)