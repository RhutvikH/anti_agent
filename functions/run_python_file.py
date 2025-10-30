# run python file
import os
import subprocess
from google.genai import types

def is_subdir(parent, child):
	parent = os.path.realpath(parent)
	child = os.path.realpath(child)
	parent = os.path.join(parent, '')
	return child.startswith(parent.rstrip('/'))

def run_python_file(working_directory, file_path, args=[]):
    final_path = os.path.realpath(os.path.join(working_directory, file_path))

    if not is_subdir(working_directory, final_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(final_path):
        return f'Error: File "{file_path}" not found.'
    
    if not final_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed_process = subprocess.run(['python', f'{final_path}'] + args, timeout=30, capture_output=True, text=True, cwd=os.path.realpath(working_directory))

        output = [
            f"STDOUT: {completed_process.stdout}",
            f"STDERR: {completed_process.stderr}",
        ]
        
        if completed_process.returncode != 0:
            output.append(f"Process exited with code {completed_process.returncode}")
            
        if completed_process.stdout == None:
            output.append("No output produced.")    
        return "\n".join(output)
            
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
	description="Runs python files specified in the file path with a timeout of 30 seconds, constrained to the working directory, and returns the output from the Interpreter.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The python file to run, relative to the working directory. Must be provided"
			),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional Arguments to pass to the python file"
                ),
                description="List of Optional arguments to pass to the python file"
            ),
		},
        required=["file_path"]
	)
)


if __name__ == "__main__":
    # print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5 + a + 6"]))