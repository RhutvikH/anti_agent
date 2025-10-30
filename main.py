import os
import sys
from pprint import pprint
from config import TOTAL_ITERATIONS

from google import genai
from google.genai import types
from dotenv import load_dotenv

from prompts import system_prompt
from call_function import available_functions, call_function


def main():	
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    args = sys.argv

    if len(args) < 2:
        print("Error detected!")
        exit(1)

    user_prompt = args[1]

    try:
        client = genai.Client(api_key=api_key)
        messages = [ types.Content(role="user", parts=[types.Part(text=user_prompt)]), ]

        for iteration in range(TOTAL_ITERATIONS):
            response = client.models.generate_content(
                # model="gemini-2.0-flash-001",
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
            )
            
            for variation in response.candidates:
                messages.append(variation.content)

            if "--verbose" in args or "-v" in args:
                print(f"User prompt: {user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            
            if not response.function_calls:
                print("Final response:")
                print(response.text)
                break

            for function_call in response.function_calls:
                # print(f"Calling function: {function_call.name}({function_call.args})")
                if "--verbose" in args or "-v" in args:
                    function_call_result = call_function(function_call_part=function_call, verbose=True)
                else:
                    function_call_result = call_function(function_call_part=function_call, verbose=False)
                
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Fatal: No response received from function call!")
                
                if "--verbose" in args or "-v" in args:
                    pprint(f"-> {function_call_result.parts[0].function_response.response}")

                ret_response = types.Content(
                    role="user",
                    parts=[
                        types.Part.from_function_response(
                            name=function_call.name,
                            response=function_call_result.parts[0].function_response.response
                        )
                    ]
                )
                messages.append(ret_response)
        
        else:
            print(f"{TOTAL_ITERATIONS} Iterations complete. Terminating agent.")

    
    except Exception as e:
        print(f"Error: An unexpected error occured. Details: {e}")

if __name__ == "__main__":
    main()
