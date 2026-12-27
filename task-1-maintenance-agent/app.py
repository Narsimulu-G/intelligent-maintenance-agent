import streamlit as st
import json
from classifier import classify_complaint
from database import (
    create_table,
    insert_complaint,
    get_complaint
)
# Configure the Streamlit page
st.set_page_config(
    page_title="Intelligent Maintenance Agent",
    page_icon="🏭",
    layout="centered"
)
# Initialize the database
create_table()
# Application heading
st.title("🏭 Intelligent Maintenance Agent")
st.write(
    "AI-powered industrial maintenance complaint "
    "classification and priority assignment."
)
st.divider()
# Complaint submission section
st.subheader("Submit Maintenance Complaint")
st.write(
    "Describe the equipment problem in natural language."
)
# Create complaint input form
with st.form("maintenance_complaint_form"):
    complaint = st.text_area(
        "Enter your maintenance complaint",
        placeholder=(
            "Example: The motor is overheating "
            "and producing a burning smell."
        ),
        height=150
    )
    submitted = st.form_submit_button(
        "Analyze Complaint",
        use_container_width=True
    )
# Process submitted complaint
if submitted:
    if not complaint.strip():
        st.warning(
            "Please enter a maintenance complaint."
        )
    else:
        try:
            with st.spinner(
                "Analyzing complaint using Gemini..."
            ):
                # Classify the complaint
                result = classify_complaint(
                    complaint.strip()
                )
                # Store the classification in SQLite
                complaint_id = insert_complaint(result)
                # Retrieve the saved database record
                saved_record = get_complaint(
                    complaint_id
                )
            if saved_record is None:
                raise RuntimeError(
                    "Could not retrieve the saved complaint."
                )
            # Convert database record into a dictionary
            database_result = {
                "id": saved_record[0],
                "complaint": saved_record[1],
                "category": saved_record[2],
                "priority": saved_record[3],
                "created_at": saved_record[4]
            }
            # Display successful result
            st.success(
                "Complaint classified and saved successfully!"
            )
            st.divider()
            st.subheader("AI Classification Result")
            st.write("**Complaint:**")
            st.write(database_result["complaint"])
            st.write("**Category:**")
            st.info(database_result["category"])
            st.write("**Priority:**")
            priority = database_result["priority"]
            if priority == "High":
                st.error("HIGH PRIORITY")
            elif priority == "Medium":
                st.warning("MEDIUM PRIORITY")
            else:
                st.success("LOW PRIORITY")
            st.write("**Database Record ID:**")
            st.write(database_result["id"])

            st.write("**Created At:**")
            st.write(database_result["created_at"])

            st.divider()

            st.subheader("Structured JSON Output")

            st.json(database_result)

        except Exception as error:
            st.error(
                "Unable to process the maintenance complaint."
            )
            st.exception(error)
# Application footer
st.divider()
st.caption(
    "Intelligent Maintenance Agent | "
    "Powered by Python, Google Gemini and SQLite"
)
