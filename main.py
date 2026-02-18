import os
from dotenv import load_dotenv
from google import genai
import argparse

load_dotenv()

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()

api_key = os.environ.get('GEMINI_API_KEY')
if api_key is None: raise RuntimeError('api key not found')
client = genai.Client(api_key=api_key)
response = client.models.generate_content(model='gemini-2.5-flash', contents=args.user_prompt)
try: 
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
except: 
    raise RuntimeError('api request failed')
print(response.text)