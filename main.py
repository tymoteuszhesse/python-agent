import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts.prompts import system_prompt
from functions.call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    if len(sys.argv) < 2:
       print("missing prompt") 
       exit(1)
    verbose = False
    for arg in sys.argv:
        if arg == "--verbose":
            verbose = True
        else:
            prompt = arg
    messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
)
    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else: 
        function_calls = response.function_calls
        if function_calls is not None:
            for function_call in function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
        else:
            print(response.text)


if __name__ == "__main__":
    main()
