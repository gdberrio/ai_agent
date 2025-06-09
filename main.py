import os
import sys

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

model = "gemini-2.0-flash-001"

if len(sys.argv) >= 2:
    contents = sys.argv[1]
    response = client.models.generate_content(model=model, contents=contents)
else:
    print("Usage: python main.py <prompt>")
    sys.exit(1)

print(response.text)
prompt_tokens = response.usage_metadata.prompt_token_count
response_tokens = response.usage_metadata.candidates_token_count
print(f"Prompt tokens: {prompt_tokens}")
print(f"Response tokens: {response_tokens}")
