import os
from google.genai import types

def is_subdir(parent, child):
	parent = os.path.realpath(parent)
	child = os.path.realpath(child)
	parent = os.path.join(parent, '')
	return child.startswith(parent.rstrip('/'))

def get_files_info(working_directory, directory="."):
	final_path = os.path.realpath(os.path.join(working_directory, directory))
	ret_msg = [f"Result for {"current" if directory == "." else "'"+directory+"'"} directory:"]
	
	if not is_subdir(working_directory, final_path):
		return ret_msg[0] + f'\n    Error: Cannot list "{directory}" as it is outside the permitted working directory'

	if not os.path.isdir(final_path):
		return ret_msg[0] + f'\n    Error: "{directory}" is not a directory'

	dir_listing = os.listdir(final_path)
 
	for file in dir_listing:
		file_path = os.path.join(final_path, file)
		ret_msg.append(f" - {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")

	return "\n".join(ret_msg)


schema_get_files_info = types.FunctionDeclaration(
	name="get_files_info",
	description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"directory": types.Schema(
				type=types.Type.STRING,
				description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself."
			)
		}
	)
)


if __name__ == "__main__":
	# print(get_files_info("calculator", "."))
	print(get_files_info("calculator", "pkg"))
