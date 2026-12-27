import sys
from pathlib import Path

import streamlit as st

assistant_folder = Path(__file__).resolve().parent
if str(assistant_folder) not in sys.path:
    sys.path.insert(0, str(assistant_folder))

from llm_handler import answer_question
from logger import log_interaction
from retriever import build_index, retrieve_for_query

st.set_page_config(
    page_title="Retrieval-Based Maintenance Assistant",
    page_icon="🔧",
    layout="wide",
)

st.title("🔧 Retrieval-Based Maintenance Assistant")
st.caption("Task 4 · Ask questions grounded in the maintenance documents.")

with st.spinner("Preparing the maintenance knowledge base..."):
    indexed_count = build_index()
st.success(f"Knowledge base ready · {indexed_count} chunks indexed")

with st.form("rag_question_form"):
    question = st.text_input(
        "Maintenance question",
        value="What should I inspect if a conveyor belt vibrates?",
        placeholder="Ask about conveyors, motors, pumps, safety, or preventive maintenance.",
    )
    submitted = st.form_submit_button("Find answer")

if submitted:
    if not question.strip():
        st.warning("Enter a question to search the maintenance documents.")
    else:
        try:
            with st.spinner("Searching documents and generating an answer..."):
                chunks = retrieve_for_query(question)
                answer = answer_question(question, chunks)

            st.subheader("Answer")
            st.write(answer)
            st.subheader("Retrieved evidence")

            for index, chunk in enumerate(chunks, start=1):
                label = (
                    f"{index}. {chunk['source']} · chunk {chunk['chunk_index']} · "
                    f"cosine distance {chunk['distance']:.4f}"
                )
                with st.expander(label, expanded=index == 1):
                    st.write(chunk["text"])

            log_interaction(question, chunks, answer)
            st.caption("This interaction was written to the local retrieval log.")
        except Exception as error:
            st.error(f"Could not answer this question: {error}")

with st.expander("Knowledge base documents"):
    st.markdown(
        "- Conveyor inspection and maintenance\n"
        "- Machine safety and isolation\n"
        "- Electric motor and pump checks\n"
        "- Preventive maintenance schedule"
    )
