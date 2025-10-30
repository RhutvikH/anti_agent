from google.genai import types

from functions.function_to_call_map import function_map
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

from config import CWD

def call_function(function_call_part, verbose=False):
    function_name, args = function_call_part.name, function_call_part.args
    
    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")
        
    function_response=None

    if function_name in function_map:
        if verbose:
            print(function_call_part.args)
        function_result = function_map[function_name](working_directory=CWD, **args)
        function_response={"result": function_result}
    else:
        function_response={"error": f"Unknown function: {function_name}"}

 
    return types.Content(
        role='tool',
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response=function_response
            )
        ]
    )