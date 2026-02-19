import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import SYSTEM_PROMPT
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    try: 
        load_dotenv()
        api_key = os.environ.get('GEMINI_API_KEY')
        client = genai.Client(api_key=api_key)
    except:
        raise RuntimeError('api key not found')

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        if generate_content(client, messages, args) == 1: return 
    print("Maximum number of iterations reached...")
    exit(1)
        

def generate_content(client, messages, args):
    function_results = []

    try: 
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT)
            )
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            if response.candidates:
                for i in response.candidates: messages.append(i.content)

        if not response.function_calls:
            print("Response:")
            print(response.text)
            return 1

        for function_call in response.function_calls:
            result = call_function(function_call, verbose=args.verbose)
            if (not result.parts
                or not result.parts[0].function_response 
                or not result.parts[0].function_response.response
            ):
                raise RuntimeError(f"Empty function response for {function_call.name}")
            
            if args.verbose: print(f"-> {result.parts[0].function_response.response}")

            function_results.append(result.parts[0])

        messages.append(types.Content(role="user", parts=function_results))

    except: 
        raise RuntimeError('api request failed')
    
if __name__ == '__main__':
    main()