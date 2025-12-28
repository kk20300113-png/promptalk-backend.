from dotenv import load_dotenv
import os
load_dotenv()
key = os.getenv('OPENAI_API_KEY')
if key and key.startswith("sk-"):
    print("SUCCESS: API Key is loaded correctly.")
else:
    print(f"FAILURE: API Key is missing or invalid. Val: {key}")
