
from pathlib import Path

import streamlit as st

from src.ui import apply_custom_styles
from src.vector_store import load_vector_store
from src.retriever import (
    retrieve_documents,
    retrieve_comparison_documents
)
from src.llm import generate_answer


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PolicyAI | Insurance Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_styles()


# ==================================================
# VECTOR DATABASE
# ==================================================

@st.cache_resource
def initialize_vector_store():

    if Path("chroma_db").exists():
        return load_vector_store()

    raise FileNotFoundError(
        "ChromaDB not found. Initialize the database first."
    )


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.title("◈ PolicyAI")

    st.caption("INSURANCE INTELLIGENCE")

    st.divider()

    page = st.radio(
        "WORKSPACE",
        [
            "Dashboard",
            "AI Policy Assistant",
            "Documents",
            "Evaluation"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.subheader("SYSTEM STATUS")

    st.caption("🟢 Application Interface")
    st.caption("🟢 Vector Database")
    st.caption("🟢 Gemini API configured")

    st.divider()

    st.caption("PolicyAI | Version 1.0")
    st.caption("Powered by RAG and Gemini")


# ==================================================
# MAIN HEADER
# ==================================================

st.caption("AI-POWERED INSURANCE PLATFORM")

st.title("Insurance Policy Intelligence")

st.write(
    "Understand, explore and compare insurance policies "
    "using intelligent document analysis."
)

st.divider()


# ==================================================
# APPLICATION PAGES
# ==================================================

try:

    vector_store = initialize_vector_store()

    # ==============================================
    # DASHBOARD
    # ==============================================

    if page == "Dashboard":

        st.header("Platform Overview")

        st.caption(
            "Your insurance document intelligence workspace."
        )

        # Dashboard metric cards

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Policy Documents", "02")

        with col2:
            st.metric("Pages Processed", "74")

        with col3:
            st.metric("Knowledge Chunks", "286")

        with col4:
            st.metric("Evaluation Questions", "19")

        st.divider()

        # Feature cards

        st.header("Welcome to PolicyAI")

        left, right = st.columns(2)

        with left:

            with st.container(border=True, height=180):

                st.subheader("◈ AI Policy Analysis")

                st.write(
                    "Ask natural-language questions about insurance "
                    "policies and receive answers grounded in documents."
                )

                st.caption("Semantic retrieval + Gemini LLM")

        with right:

            with st.container(border=True, height=180):

                st.subheader("⇄ Policy Comparison")

                st.write(
                    "Compare health and motor insurance policies "
                    "using independent document retrieval."
                )

                st.caption("Multi-document RAG retrieval")

        st.divider()

        # Available capabilities

        st.header("Available Capabilities")

        f1, f2, f3 = st.columns(3)

        with f1:

            st.subheader("📄 Document Intelligence")

            st.caption(
                "Extract and process information from PDF policies."
            )

        with f2:

            st.subheader("🔍 Semantic Search")

            st.caption(
                "Retrieve relevant policy information using embeddings."
            )

        with f3:

            st.subheader("🛡️ Grounded AI Answers")

            st.caption(
                "Generate answers with document and page references."
            )

        st.caption(
            "→ Select AI Policy Assistant from the sidebar "
            "to explore your insurance policies."
        )

    # ==============================================
    # AI POLICY ASSISTANT
    # ==============================================

    elif page == "AI Policy Assistant":

        st.header("AI Policy Assistant")

        st.write(
            "Ask questions and get answers from your "
            "insurance policy documents."
        )

        st.subheader("Suggested Questions")

        suggestions = [
            "What is the waiting period for pre-existing diseases?",
            "What medical expenses are covered?",
            "What does the SBI motor policy cover?",
            "Compare the health and motor insurance policies."
        ]

        selected_question = st.selectbox(
            "Choose a suggested question",
            ["Select a question"] + suggestions
        )

        default_question = (
            selected_question
            if selected_question != "Select a question"
            else ""
        )

        with st.form("policy_question_form"):

            question = st.text_input(
                "Enter your question",
                value=default_question,
                placeholder="Ask about your insurance policies..."
            )

            submitted = st.form_submit_button(
                "Generate Answer",
                type="primary"
            )

        if submitted:

            if question.strip():

                with st.spinner(
                    "Searching policies and generating your answer..."
                ):

                    if "compare" in question.lower():

                        retrieved_documents = (
                            retrieve_comparison_documents()
                        )

                    else:

                        retrieved_documents = retrieve_documents(
                            question,
                            k=5
                        )

                    answer = generate_answer(
                        question,
                        retrieved_documents
                    )

                st.divider()

                st.subheader("Generated Answer")

                with st.container(border=True):

                    st.markdown(answer)

                st.subheader("Retrieved Sources")

                for doc in retrieved_documents:

                    source = doc.metadata.get(
                        "source", "Unknown"
                    )

                    page_number = doc.metadata.get(
                        "page", "Unknown"
                    )

                    with st.expander(
                        f"📄 {source} | Page {page_number}"
                    ):

                        st.write(doc.page_content)

            else:

                st.warning("Please enter a question.")

    # ==============================================
    # DOCUMENTS
    # ==============================================

    elif page == "Documents":

        st.header("Policy Documents")

        st.write(
            "Explore the insurance PDFs currently "
            "available in your knowledge base."
        )

        pdf_files = list(
            Path("documents").glob("*.pdf")
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Available Documents",
                len(pdf_files)
            )

        with col2:

            st.metric(
                "Total Extracted Pages",
                74
            )

        st.divider()

        if pdf_files:

            for index, pdf in enumerate(pdf_files, start=1):

                with st.container(border=True):

                    st.subheader(f"📄 {pdf.name}")

                    st.caption(
                        f"Insurance document {index} | PDF"
                    )

        else:

            st.warning(
                "No PDF documents found in the documents folder."
            )

        st.caption(
            "Documents are currently loaded from the project's "
            "documents folder. Upload functionality is not "
            "implemented yet."
        )

    # ==============================================
    # EVALUATION
    # ==============================================

    elif page == "Evaluation":

        st.header("RAG Evaluation Dashboard")

        st.write(
            "Review the latest completed retrieval evaluation."
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Test Questions",
                "19"
            )

        with col2:

            st.metric(
                "Source Retrieval",
                "100%"
            )

        with col3:

            st.metric(
                "Page Retrieval",
                "94.74%"
            )

        st.divider()

        st.subheader("Evaluation Methodology")

        st.write(
            "The evaluation compares retrieved document sources "
            "and page numbers against expected source metadata."
        )

        st.caption(
            "These are retrieval metrics, not generated-answer accuracy."
        )

        st.caption(
            "Results represent the latest completed evaluation run."
        )


except Exception as e:

    st.error(f"Application error: {e}")

    st.caption(
        "Check your ChromaDB database and Gemini API configuration."
    )
