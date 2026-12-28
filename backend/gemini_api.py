import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Set up the GenAI client with your API key
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

client = genai.Client(api_key=api_key)

def test_connection():
    try:
        # Send a simple request
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input="Hello"
        )
        return response.output_text
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    response = test_connection()
    
    if isinstance(response, dict) and "error" in response:
        print(response["error"])
    else:
        print(response)
