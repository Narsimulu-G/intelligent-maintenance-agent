import json
# Only these categories are permitted
ALLOWED_CATEGORIES = {
    "Electrical",
    "Mechanical",
    "Sensor",
    "Unknown"
}
# Only these priorities are permitted
ALLOWED_PRIORITIES = {
    "Low",
    "Medium",
    "High"
}
def validate_classification(response, original_complaint):
    """
    Validate Gemini's classification response.

    Accepts either a Python dictionary or a JSON string.
    Returns a validated dictionary.
    """

    # Convert JSON string into a Python dictionary
    if isinstance(response, str):
        try:
            response = json.loads(response)
        except json.JSONDecodeError:
            raise ValueError("Gemini returned invalid JSON.")

    # Check response type
    if not isinstance(response, dict):
        raise ValueError("Gemini response must be a JSON object.")

    # Check required fields
    required_fields = {"complaint", "category", "priority"}

    if not required_fields.issubset(response.keys()):
        raise ValueError("Gemini response is missing required fields.")

    complaint = response["complaint"]
    category = response["category"]
    priority = response["priority"]

    # Validate field types
    if not all(isinstance(value, str) for value in
               [complaint, category, priority]):
        raise ValueError("All required fields must contain text.")

    # Validate complaint
    if not complaint.strip():
        raise ValueError("Complaint cannot be empty.")

    if complaint != original_complaint:
        raise ValueError("Gemini changed the original complaint.")

    # Validate category
    if category not in ALLOWED_CATEGORIES:
        raise ValueError(
            f"Invalid category: {category}. "
            f"Allowed categories: {sorted(ALLOWED_CATEGORIES)}"
        )

    # Validate priority
    if priority not in ALLOWED_PRIORITIES:
        raise ValueError(
            f"Invalid priority: {priority}. "
            f"Allowed priorities: {sorted(ALLOWED_PRIORITIES)}"
        )

    # Return only the required structured fields
    return {
        "complaint": complaint,
        "category": category,
        "priority": priority
    }
