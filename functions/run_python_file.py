import os, subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=None):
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
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", full_file_path]
        if args != None:
            command.extend(args)
        complete_process = subprocess.run(command, cwd=absolute_working_dir, capture_output=True, text=True, timeout= 30)
        output = []
        if complete_process.returncode != 0:
            output.append(f"Process exited with code {complete_process.returncode}")
        if complete_process.stdout == None and complete_process.stderr == None:
            output.append("No output produced")
        if complete_process.stdout != None:
            output.append(f"STDOUT: {complete_process.stdout}")
        if complete_process.stderr != None:
            output.append(f"STDERR: {complete_process.stderr}")
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file in the file path relative to the working directory. Optional arguments may be added.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the target python file to run, relative to the working directory.",
            ), 
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING,),
                description="Optionals arguments that might be needed for some of the python files to run."
            )
        }, required=["file_path"],
    ),
)