import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function
import json
import sys

def main():
    print("Hello from aiagent!")
# Get API key ================================
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("API key not found")
# Set AI model =================================================================================
    client = OpenAI(base_url = "https://openrouter.ai/api/v1", api_key = api_key,)

# Set parser arguments ==============================================================
    parser = argparse.ArgumentParser(description="AIAgent")
    parser.add_argument("user_prompt", type = str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
# Store conversation ==============================================================
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": args.user_prompt},]
# Store AI response ==============================================================
    for _ in range(20):

        response = client.chat.completions.create(
            model = "openrouter/free",
            messages = messages,
            tools = available_functions
        )
# Print results =============================
        message = response.choices[0].message
        messages.append(message)

        if response.usage is None:
            raise RuntimeError("Usage property not found")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")

        if message.tool_calls:
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if args.verbose:
                    print(f"-> {result_message['content']}")
                messages.append(result_message)
        else:
            print(response.choices[0].message.content)
            return

    sys.exit("Error: Took too long to find solution")

#==============================================




if __name__ == "__main__":
    main()
