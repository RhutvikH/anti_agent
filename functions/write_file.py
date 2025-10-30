# write file
import os
from google.genai import types

def is_subdir(parent, child):
	parent = os.path.realpath(parent)
	child = os.path.realpath(child)
	parent = os.path.join(parent, '')
	return child.startswith(parent.rstrip('/'))

def write_file(working_directory, file_path, content):
    final_path = os.path.realpath(os.path.join(working_directory, file_path))

    if not is_subdir(working_directory, final_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        if not os.path.exists(os.path.dirname(final_path)):
            os.makedirs(os.path.dirname(final_path))
            
        with open(final_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'


schema_write_file = types.FunctionDeclaration(
	name="write_file",
	description="Writes or overwrites content to file in the file path specified, constrained to the working directory. If the file doesn't exist, it will be created along with all its missing parent directories",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The file to write or overwrite to, relative to the working directory. Must be provided. Creates parent directories and the file if not present"
			),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write or overwrite to specified file"
            )
		},
        required=["file_path", "content"]
	)
)