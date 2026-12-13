
from pathlib import Path

import streamlit as st

from src.pdf_loader import load_multiple_pdfs
from src.text_splitter import split_documents
from src.vector_store import create_vector_store, load_vector_store
from src.retriever import (
    retrieve_documents,
    retrieve_comparison_documents
)
from src.llm import generate_answer


@st.cache_resource
def initialize_vector_store():

    database_path = Path("chroma_db")

    if database_path.exists():
        return load_vector_store()

    pdf_files = list(Path("documents").glob("*.pdf"))

    if not pdf_files:
        raise ValueError("No insurance PDFs found in documents folder")

    documents = load_multiple_pdfs(pdf_files)

    chunks = split_documents(documents)

    return create_vector_store(chunks)


st.set_page_config(
    page_title="Insurance Policy Intelligence",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Insurance Policy Intelligence")

st.write(
    "Ask questions about your insurance policies "
    "and receive answers grounded in policy documents."
)

try:

    vector_store = initialize_vector_store()

    st.success("Insurance policy database loaded successfully!")

    question = st.text_input(
        "Enter your insurance policy question:"
    )

    if st.button("Get Answer"):

        if question.strip():

            with st.spinner("Searching policies and generating answer..."):

                if "compare" in question.lower():

                    retrieved_documents = retrieve_comparison_documents()

                else:

                    retrieved_documents = retrieve_documents(
                        question,
                        k=5
                    )

                answer = generate_answer(
                    question,
                    retrieved_documents
                )

            st.subheader("Answer")
            st.markdown(answer)

            st.subheader("Retrieved Sources")

            for doc in retrieved_documents:

                source = doc.metadata.get("source", "Unknown")
                page = doc.metadata.get("page", "Unknown")

                st.write(f"**Document:** {source}")
                st.write(f"**Page:** {page}")
                st.divider()

        else:
            st.warning("Please enter a question.")

except Exception as e:

    st.error(f"Application error: {e}")
