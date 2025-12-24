import os

from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        absolute_working_dir = os.path.abspath(working_directory)
        target_directory = os.path.normpath(
            os.path.join(
                absolute_working_dir, 
                    directory)
                    )
        valid_target_dir = os.path.commonpath(
            [absolute_working_dir, 
            target_directory]
            ) == absolute_working_dir
        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'
        directoy_items = []
        for item in os.listdir(target_directory):
            item_route = os.path.join(target_directory, item)
            item_size = os.path.getsize(item_route)
            item_isdir = os.path.isdir(item_route)
            directoy_items.append(f"- {item}: file_size={item_size}, is_dir={item_isdir}")
        return "\n".join(directoy_items)
    except Exception as e:
        return f"Error: {e}"
    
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