from dotenv import load_dotenv
import os
import google.generativeai as genai

load_dotenv()
google_key = os.getenv('GOOGLE_API_KEY')
print(f"Google Key Loaded: {google_key[:10]}...")

try:
    genai.configure(api_key=google_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Hello")
    print("Gemini Test: SUCCESS")
except Exception as e:
    print(f"Gemini Test: FAILED - {e}")
