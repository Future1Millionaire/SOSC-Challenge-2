import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

# Load environment variables
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent / ".env")

# Set up the GenAI client with your API key
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")

client = genai.Client(api_key=api_key)

class ResponseModel(BaseModel):
    simplified_explanation: str
    technical_terms: dict[str, str]
    required_skills: list[str]
    suggested_starting_steps: list[str]

def generate_response(issue_details):
    try:
        # Construct the prompt based on the issue details
        prompt = f"Please provide a simplified explanation of the following GitHub issue:\n{issue_details}\n\nInclude technical terms with their meanings, required skills, and suggested starting steps. Guide beginners without directly solving the issue or inventing missing information."
        
        # Define the response format
        response_format = {
            "type": "text",
            "mime_type": "application/json",
            "schema": ResponseModel.model_json_schema()
        }
        
        # Send the prompt to the Gemini model with structured output
        response = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            response_format=response_format
        )
        
        # Extract the generated text from the response
        structured_output = ResponseModel.model_validate_json(response.output_text)
        
        return structured_output
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    issue_details = """
Error: The application crashes when trying to access a resource.
Steps to reproduce:
1. Clone the repository
2. Install dependencies
3. Run the application
4. Access the resource
Expected result: The application should load the resource without crashing.
Actual result: The application crashes.
"""
    response = generate_response(issue_details)
    
    if isinstance(response, dict) and "error" in response:
        print(response["error"])
    else:
        print(response.model_dump_json(indent=4))
