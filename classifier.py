import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompt import SYSTEM_PROMPT
from models import validate_classification

# Load environment variables from .env
load_dotenv()
# Read the Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")
# Select the Gemini model
MODEL_NAME = "gemini-helium"
def classify_complaint(complaint):
    """
    Send a maintenance complaint to Gemini.
    Receive its category and priority.
    Validate and return the final result.
    """
    # Check whether the API key exists
    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Please check your .env file."
        )
    # Check whether the complaint is empty
    if not complaint or not complaint.strip():
        raise ValueError("Complaint cannot be empty.")
    complaint = complaint.strip()
    # Create Gemini API client with retry configuration
    client = genai.Client(
        api_key=API_KEY,
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                attempts=5,
                initial_delay=2.0,
                max_delay=30.0,
                http_status_codes=[
                    408,
                    429,
                    500,
                    502,
                    503,
                    504
                ]
            )
        )
    )

    # Define the required JSON response structure
    response_schema = {
        "type": "object",
        "properties": {
            "category": {
                "type": "string",
                "enum": [
                    "Electrical",
                    "Mechanical",
                    "Sensor",
                    "Unknown"
                ]
            },
            "priority": {
                "type": "string",
                "enum": [
                    "Low",
                    "Medium",
                    "High"
                ]
            }
        },
        "required": [
            "category",
            "priority"
        ],
        "additionalProperties": False
    }

    # Prepare the AI request
    request_text = (
        SYSTEM_PROMPT
        + "\n\nAnalyze this employee complaint:\n"
        + complaint
    )

    # Send request to Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=request_text,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": response_schema,
            "temperature": 0
        }
    )

    # Check whether Gemini returned text
    if not response.text:
        raise ValueError(
            "Gemini returned an empty response."
        )

    # Convert JSON text into a Python dictionary
    try:
        ai_result = json.loads(response.text)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini returned invalid JSON."
        ) from error

    # Add the original complaint to the result
    ai_result["complaint"] = complaint

    # Validate the classification
    final_result = validate_classification(
        ai_result,
        complaint
    )

    return final_result
