import os

from google.genai import types

def write_file(working_directory, file_path, content):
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
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(full_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(full_file_path), exist_ok=True)
        with open(full_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content in the file from the file path relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the target file to write, relative to the working directory.",
            ), 
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write in the target file."
            )
        }, required=["file_path", "content"],
    ),
)