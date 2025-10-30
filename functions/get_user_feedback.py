# get_feedback.py
from google.genai import types

def get_user_feedback(working_directory, message):
    print(f"Agent: {message}")
    answer = input("-> ")
    
    return f"User answer: {answer}"

schema_get_user_feedback = types.FunctionDeclaration(
    name="schema_get_user_feedback",
    description="Get feedback from user after running a python file or creating a structure or a plan.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "message": types.Schema(
                type=types.Type.STRING,
                description="The query or the question to be answered by the user for further help in performing the asked request. If not answered, choose best possible answer"
            )
        }
    )
)


if __name__ == "__main__":
	print(get_user_feedback("calculator", "Whats the age of the planet?"))