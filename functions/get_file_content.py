import os
from config import MAX_CHARS
from google.genai import types

def is_subdir(parent, child):
	parent = os.path.realpath(parent)
	child = os.path.realpath(child)
	parent = os.path.join(parent, '')
	return child.startswith(parent.rstrip('/'))

def get_file_content(working_directory, file_path):
    final_path = os.path.realpath(os.path.join(working_directory, file_path))

    if not is_subdir(working_directory, final_path):
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(final_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(final_path, 'r') as f:
            file_content_string = f.read(MAX_CHARS)
            
            if os.path.getsize(final_path) > MAX_CHARS:
                file_content_string += f'...File "{file_path}" truncated at {MAX_CHARS} characters'

        return file_content_string
    
    except FileNotFoundError as fe:
        return f'Error: File not found: {fe}'
    
    except Exception as e:
        return f'Error reading file: {e}'


schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description=f"Get contents of a file from a specified file path, constrained to the working directory, truncated to {MAX_CHARS} characters.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The file to read from, relative to the working directory. Must be provided"
			)
		},
        required=["file_path"]
	)
)