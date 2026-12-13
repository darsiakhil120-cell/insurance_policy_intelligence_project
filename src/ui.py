
import streamlit as st


def apply_custom_styles():

    st.markdown(
        """
        <style>

        /* =====================================
           APPLICATION BACKGROUND
        ===================================== */

        .stApp {
            background-color: #0B1120 !important;
            color: #E5E7EB !important;
        }

        .block-container {
            max-width: 1600px !important;
            padding: 2rem 3rem !important;
        }

        /* =====================================
           SIDEBAR
        ===================================== */

        [data-testid="stSidebar"] {
            background-color: #111827 !important;
            border-right: 1px solid #263449;
        }

        [data-testid="stSidebar"] * {
            color: #CBD5E1;
        }

        /* =====================================
           HEADINGS AND TEXT
        ===================================== */

        h1, h2, h3, h4 {
            color: #F8FAFC !important;
        }

        p, label, .stMarkdown {
            color: #CBD5E1;
        }

        /* =====================================
           METRIC CARDS
        ===================================== */

        [data-testid="stMetric"] {
            background: linear-gradient(
                145deg,
                #172438,
                #111B2B
            ) !important;

            border: 1px solid #29435A !important;
            border-radius: 14px !important;
            padding: 22px !important;
        }

        [data-testid="stMetricValue"] {
            color: #22D3C5 !important;
            font-size: 30px !important;
        }

        [data-testid="stMetricLabel"] {
            color: #CBD5E1 !important;
        }

        /* Remove metric delta pills */
        [data-testid="stMetricDelta"] {
            display: none !important;
        }

        /* =====================================
           CONTAINERS
        ===================================== */

        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #111B2B !important;
            border: 1px solid #29435A !important;
            border-radius: 14px !important;
        }

        /* =====================================
           INPUT FIELDS
        ===================================== */

        .stTextInput input,
        .stTextArea textarea,
        .stNumberInput input {
            background-color: #151F32 !important;
            color: #F8FAFC !important;
            border: 1px solid #334155 !important;
            border-radius: 9px !important;
        }

        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder {
            color: #94A3B8 !important;
        }

        /* =====================================
           SELECT BOXES
        ===================================== */

        div[data-baseweb="select"] > div {
            background-color: #151F32 !important;
            border-color: #334155 !important;
            color: #F8FAFC !important;
        }

        /* =====================================
           BUTTONS
        ===================================== */

        .stButton button,
        .stFormSubmitButton button {
            background-color: #0D9488 !important;
            color: #FFFFFF !important;
            border: 1px solid #0D9488 !important;
            border-radius: 9px !important;
            font-weight: 600 !important;
        }

        .stButton button:hover,
        .stFormSubmitButton button:hover {
            background-color: #14B8A6 !important;
            border-color: #14B8A6 !important;
            color: #FFFFFF !important;
        }

        /* =====================================
           EXPANDERS
        ===================================== */

        [data-testid="stExpander"] {
            background-color: #151F32 !important;
            border: 1px solid #29435A !important;
            border-radius: 10px !important;
        }

        /* =====================================
           ALERTS - NO WHITE BOXES
        ===================================== */

        [data-testid="stAlert"] {
            background-color: #151F32 !important;
            border: 1px solid #29435A !important;
            border-radius: 10px !important;
            color: #CBD5E1 !important;
        }

        [data-testid="stAlert"] p {
            color: #CBD5E1 !important;
        }

        /* =====================================
           RADIO BUTTONS
        ===================================== */

        [data-testid="stRadio"] label {
            color: #CBD5E1 !important;
        }

        /* =====================================
           DIVIDERS
        ===================================== */

        hr {
            border-color: #263449 !important;
        }

        /* =====================================
           FORM
        ===================================== */

        [data-testid="stForm"] {
            background-color: #111B2B !important;
            border: 1px solid #29435A !important;
            border-radius: 12px !important;
            padding: 20px !important;
        }

        /* =====================================
           FILE UPLOADER
        ===================================== */

        [data-testid="stFileUploader"] {
            background-color: #151F32 !important;
            border: 1px dashed #334155 !important;
            border-radius: 12px !important;
        }

        /* =====================================
           APP TOP HEADER
        ===================================== */

        [data-testid="stHeader"] {
            background-color: #0B1120 !important;
        }

        /* =====================================
           SCROLLBAR
        ===================================== */

        ::-webkit-scrollbar {
            width: 8px;
        }

        ::-webkit-scrollbar-track {
            background: #0B1120;
        }

        ::-webkit-scrollbar-thumb {
            background: #334155;
            border-radius: 10px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )
