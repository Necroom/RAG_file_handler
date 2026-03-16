import requests
import json

from llm_client import LLMClient

# import os
# from dotenv import load_dotenv
#
# load_dotenv()
# api_key=os.getenv("OPENROUTER_API_KEY")

# First API call with reasoning
# response = requests.post(
#   url="https://openrouter.ai/api/v1/chat/completions",
#   headers={
#     "Authorization": f"Bearer {api_key}",
#     "Content-Type": "application/json"
#   },
#   data=json.dumps({
#     "model": "openrouter/hunter-alpha",
#     "messages": [
#         {
#           "role": "user",
#           "content": "How many r's are in the word 'strawberry'?"
#         }
#       ],
#     "reasoning": {"enabled": True}
#   })
# )
#
# # Extract the assistant message with reasoning_details
# print(response.json())
# print(response.json()["choices"][0]["message"]["content"])
client = LLMClient()
prompt =input("Enter your prompt or 1 to choose prepared: ")
if prompt != "1":
    print(client.ask(prompt))
else:
    prompt = "Tell me 15 first digits of PI?"
    print(client.ask(prompt))

