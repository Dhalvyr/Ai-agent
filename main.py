import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITER

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("api key wasn't found")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    loop_count = 0
    while loop_count < MAX_ITER:
        try:
            loop_count += 1
            response = client.models.generate_content(
                model='gemini-2.5-flash' , 
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[available_functions], 
                    system_instruction=system_prompt),
            )
            if not response.function_calls and response.text:
                print("Final respoonse:")
                print(response.text)
                break
            if loop_count == MAX_ITER:
                print("Maximum iterations reached")
                if response.text:
                    print(response.text)
                break
            for candidate in response.candidates:
                messages.append(candidate.content)
            if response.usage_metadata == None:
                raise RuntimeError("failed API request")
            if args.verbose == True:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
            function_responses = []
            for function_call in response.function_calls:
                calling_result = call_function(function_call, args.verbose)
                if calling_result.parts[0].function_response.response == None:
                    raise Exception("Fatal exception")
                if args.verbose:
                    print(f"-> {calling_result.parts[0].function_response.response}")
                function_responses.append(calling_result.parts[0])
            messages.append(types.Content(role="user", parts=function_responses))
        except Exception as e:
            print(f"Error: an exception ocurred {e}")
            break


if __name__ == "__main__":
    main()
