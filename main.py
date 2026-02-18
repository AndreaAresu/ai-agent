import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()

    try: 
        load_dotenv()
        api_key = os.environ.get('GEMINI_API_KEY')
        client = genai.Client(api_key=api_key)
    except:
        raise RuntimeError('api key not found')

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    generate_content(client, messages)

def generate_content(client, messages):
    try: 
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            )
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print(f'Response: {response.text}')
    except: 
        raise RuntimeError('api request failed')
    
if __name__ == '__main__':
    main()