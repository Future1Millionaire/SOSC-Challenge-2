from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend.github_api import fetch_issue_details
from backend.gemini_api import generate_response, ResponseModel

app = FastAPI()

class IssueDetails(BaseModel):
    url: str

@app.post("/simplify-issue/", response_model=ResponseModel)
def simplify_issue(issue_details: IssueDetails):
    try:
        # Fetch the GitHub issue details
        issue_details_data = fetch_issue_details(issue_details.url)
        
        # Check if the response is an error dictionary
        if isinstance(issue_details_data, dict) and "error" in issue_details_data:
            error_message = issue_details_data["error"]
            error_codes = {
                "Invalid GitHub issue URL": 400,
                "Invalid issue number": 400,
                "Issue not found": 404,
                "Access forbidden or rate limit exceeded": 403,
                "Resource no longer available": 410,
                "Too many requests. Try again later": 429,
                "Request timed out": 504,
                "Unable to connect to GitHub": 502
            }
            status_code = error_codes.get(error_message, 502)
            raise HTTPException(status_code=status_code, detail=error_message if error_message in error_codes else "Failed to fetch issue details")
        
        # Generate the simplified response
        simplified_response = generate_response(issue_details_data)
        
        # Check if the response from generate_response contains an error
        if isinstance(simplified_response, dict) and "error" in simplified_response:
            raise HTTPException(
                status_code=502,
                detail="Failed to generate explanation"
            )
        
        return simplified_response
    
    except HTTPException :
        raise 
    
    except Exception :
        raise HTTPException(
            status_code=500,
              detail="Internal server error"
        )
