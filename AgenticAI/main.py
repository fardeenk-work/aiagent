import os
from dotenv import load_dotenv
import sys  
from google import genai
from google.genai import types  # We need to import types now
from functions.get_files_info import get_files_info

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

    # The fix: Nest 'verify': False inside client_args using types.HttpOptions
client = genai.Client(
    api_key=api_key, 
    http_options=types.HttpOptions(
        client_args={'verify': False}
    )
)

if len(sys.argv) < 2:
    print("I need a prompt!")
    sys.exit(1) 

verbose_flag = False

if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
    verbose_flag = True

prompt = sys.argv[1]

messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]

response = client.models.generate_content(

    model='gemini-flash-latest', 
    contents=messages
)

print(response.text)  

if verbose_flag: 
    print(f"User Prompt: {prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

print(get_files_info("calculator"))
