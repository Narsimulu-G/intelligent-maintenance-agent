
import os
import json

from dotenv import load_dotenv
from google import genai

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

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    # Create Gemini API client
    client = genai.Client(api_key=API_KEY)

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
        "required": ["category", "priority"],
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
        raise ValueError("Gemini returned an empty response.")

    # Convert JSON text into a Python dictionary
    ai_result = json.loads(response.text)

    # Add the original complaint to the result
    ai_result["complaint"] = complaint

    # Validate the classification
    final_result = validate_classification(
        ai_result,
        complaint
    )

    return final_result
