
import json

from classifier import classify_complaint
from database import (
    create_table,
    insert_complaint,
    get_complaint
)


def main():
    print("=" * 55)
    print("       INTELLIGENT MAINTENANCE AGENT")
    print("=" * 55)

    try:
        # Create the database table if it does not exist
        create_table()

        # Accept complaint from employee
        complaint = input(
            "\nEnter maintenance complaint: "
        ).strip()

        # Validate complaint
        if not complaint:
            print("\nError: Complaint cannot be empty.")
            return

        print("\nAnalyzing maintenance complaint using Gemini...")

        # Classify complaint using Gemini
        result = classify_complaint(complaint)

        print("\nClassification completed successfully!")

        # Store validated result in SQLite
        complaint_id = insert_complaint(result)

        print("\nComplaint saved successfully!")

        # Retrieve saved record from database
        saved_record = get_complaint(complaint_id)

        if saved_record is None:
            raise RuntimeError(
                "Complaint was not found after database insertion."
            )

        # Convert database record into a dictionary
        database_result = {
            "id": saved_record[0],
            "complaint": saved_record[1],
            "category": saved_record[2],
            "priority": saved_record[3],
            "created_at": saved_record[4]
        }

        # Display saved database result
        print("\nSaved Maintenance Complaint:")
        print(json.dumps(database_result, indent=4))

    except Exception as error:
        print("\nError: Could not process the complaint.")
        print("Details:", error)


if __name__ == "__main__":
    main()
