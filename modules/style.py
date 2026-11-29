
import streamlit as st


def apply_custom_style():
    """Apply professional styling to the learning assistant."""

    st.markdown(
        """
        <style>

        /* ==========================================
           1. GLOBAL APPLICATION
        ========================================== */

        .stApp {
            background: #F5F7FC;
            color: #1E293B;
            font-family: "Inter", "Segoe UI", Arial, sans-serif;
        }

        .main .block-container {
            max-width: 1380px;
            padding: 2rem 2.5rem 3rem;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #14213D !important;
            font-weight: 750 !important;
            letter-spacing: -0.4px;
        }

        h1 {
            font-size: 2.1rem !important;
            line-height: 1.3 !important;
        }

        h2 {
            font-size: 1.6rem !important;
        }

        h3 {
            font-size: 1.2rem !important;
        }

        p, li {
            line-height: 1.7;
        }

        /* ==========================================
           2. SIDEBAR
        ========================================== */

        [data-testid="stSidebar"] {
            background: linear-gradient(
                180deg,
                #14213D 0%,
                #1E3359 100%
            ) !important;
            border-right: none !important;
            color: #E2E8F0 !important;
        }

        [data-testid="stSidebar"] > div {
            background: transparent !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stSidebarUserContent"] {
            padding-top: 1.2rem;
        }

        [data-testid="stSidebar"] h1 {
            color: #FFFFFF !important;
            font-size: 1.65rem !important;
            font-weight: 800 !important;
        }

        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] h4,
        [data-testid="stSidebar"] h5,
        [data-testid="stSidebar"] h6 {
            color: #FFFFFF !important;
        }

        /* Sidebar markdown and native text */

        [data-testid="stSidebar"]
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"]
        [data-testid="stMarkdownContainer"] li {
            color: #E2E8F0 !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stText"] {
            color: #E2E8F0 !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stText"] * {
            color: inherit !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stCaptionContainer"] {
            color: #B8C8E2 !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stCaptionContainer"] p {
            color: #B8C8E2 !important;
        }

        [data-testid="stSidebar"] hr {
            border-color: rgba(
                255, 255, 255, 0.16
            ) !important;
        }

        /* ==========================================
           3. NAVIGATION BUTTON CONTAINERS
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"] {
            width: 100% !important;
            margin-bottom: 4px !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        [data-testid="stButton"] {
            width: 100% !important;
        }

        /* ==========================================
           4. NAVIGATION BUTTONS
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"] button {
            display: flex !important;
            flex-direction: row !important;
            justify-content: flex-start !important;
            align-items: center !important;

            width: 100% !important;
            min-height: 48px !important;

            padding: 11px 18px !important;
            margin: 0 !important;

            border: 1px solid transparent !important;
            border-radius: 11px !important;

            background: rgba(
                255, 255, 255, 0.025
            ) !important;

            color: #E2E8F0 !important;

            font-size: 0.94rem !important;
            font-weight: 550 !important;

            line-height: 1.4 !important;
            text-align: left !important;

            white-space: normal !important;
            box-shadow: none !important;

            cursor: pointer !important;

            transition:
                background-color 0.2s ease,
                border-color 0.2s ease,
                color 0.2s ease !important;
        }

        /* ==========================================
           5. NAVIGATION INTERNAL ALIGNMENT
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button > div {
            display: flex !important;
            justify-content: flex-start !important;
            align-items: center !important;
            width: 100% !important;
            text-align: left !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button span {
            justify-content: flex-start !important;
            text-align: left !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button [data-testid="stMarkdownContainer"] {
            width: 100% !important;
            text-align: left !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button [data-testid="stMarkdownContainer"] p {
            color: inherit !important;
            font-size: 0.94rem !important;
            font-weight: inherit !important;
            line-height: 1.4 !important;
            text-align: left !important;
            margin: 0 !important;
        }

        /* ==========================================
           6. NAVIGATION HOVER
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"] button:hover {
            background: rgba(
                255, 255, 255, 0.10
            ) !important;

            border-color: rgba(
                255, 255, 255, 0.12
            ) !important;

            color: #FFFFFF !important;
        }

        /* ==========================================
           7. ACTIVE NAVIGATION BUTTON
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button[kind="primary"] {
            background: #2854A2 !important;
            background-color: #2854A2 !important;

            border: 1px solid #60A5FA !important;

            color: #FFFFFF !important;
            font-weight: 700 !important;

            box-shadow: 0 4px 14px rgba(
                0, 0, 0, 0.12
            ) !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button[kind="primary"] p,
        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button[kind="primary"] span {
            color: #FFFFFF !important;
            font-weight: 700 !important;
        }

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button[kind="primary"]:hover {
            background: #3467BA !important;
            border-color: #93C5FD !important;
        }

        /* ==========================================
           8. KEYBOARD FOCUS
        ========================================== */

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button:focus-visible {
            outline: 2px solid #93C5FD !important;
            outline-offset: 2px !important;
        }

        /* ==========================================
           9. DOCUMENT STATUS CARD
        ========================================== */

        /*
           Preserve support for custom HTML cards
           while improving native Streamlit containers.
        */

        [data-testid="stSidebar"]
        .document-status-card {
            background: #EAF2FF !important;
            border: 1px solid #B8CFF0 !important;
            border-radius: 12px !important;
            padding: 16px !important;
            color: #14213D !important;
        }

        [data-testid="stSidebar"]
        .document-status-card,
        [data-testid="stSidebar"]
        .document-status-card * {
            color: #14213D !important;
        }

        /*
           Native bordered containers inherit the
           sidebar's light foreground text.

           This prevents dark filenames from becoming
           unreadable on dark backgrounds.
        */

        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"] {
            color: #E2E8F0;
        }

        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"]
        [data-testid="stMarkdownContainer"] p {
            color: #E2E8F0 !important;
            overflow-wrap: anywhere;
            word-break: break-word;
        }

        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"]
        [data-testid="stText"] {
            color: #E2E8F0 !important;
            overflow-wrap: anywhere;
            word-break: break-word;
        }

        /* ==========================================
           10. PRIMARY BUTTONS
        ========================================== */

        [data-testid="stMain"]
        .stButton > button[kind="primary"],
        .stFormSubmitButton > button[kind="primary"] {
            background: #2563EB !important;
            color: #FFFFFF !important;
            border: 1px solid #2563EB !important;
            border-radius: 10px !important;
            font-weight: 650 !important;
            padding: 0.65rem 1.4rem !important;
            transition: all 0.2s ease;
        }

        [data-testid="stMain"]
        .stButton > button[kind="primary"]:hover,
        .stFormSubmitButton > button[kind="primary"]:hover {
            background: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
            box-shadow: 0 6px 18px rgba(
                37, 99, 235, 0.20
            );
        }

        /* ==========================================
           11. SECONDARY BUTTONS
        ========================================== */

        [data-testid="stMain"]
        .stButton > button[kind="secondary"] {
            background: #FFFFFF;
            color: #1E293B;
            border: 1px solid #DCE4F0;
            border-radius: 10px;
            font-weight: 600;
        }

        [data-testid="stMain"]
        .stButton > button[kind="secondary"]:hover {
            border-color: #2563EB;
            color: #2563EB;
        }

        /* ==========================================
           12. INPUT FIELDS
        ========================================== */

        .stTextInput input,
        .stTextArea textarea,
        .stNumberInput input {
            background: #FFFFFF !important;
            color: #1E293B !important;
            border: 1px solid #DCE4F0 !important;
            border-radius: 10px !important;
        }

        .stTextInput input:focus,
        .stTextArea textarea:focus,
        .stNumberInput input:focus {
            border-color: #2563EB !important;
            box-shadow: 0 0 0 2px rgba(
                37, 99, 235, 0.10
            );
        }

        /* ==========================================
           13. METRIC CARDS
        ========================================== */

        [data-testid="stMetric"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.3rem 1.4rem;
            box-shadow: 0 4px 18px rgba(
                15, 23, 42, 0.035
            );
        }

        [data-testid="stMetricLabel"] {
            color: #64748B !important;
            font-weight: 600;
        }

        [data-testid="stMetricValue"] {
            color: #14213D !important;
            font-weight: 800;
        }

        /* ==========================================
           14. CONTENT CARDS
        ========================================== */

        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stVerticalBlockBorderWrapper"] > div {
            border-radius: 14px;
        }

        [data-testid="stExpander"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            overflow: hidden;
        }

        [data-testid="stExpander"] summary {
            font-weight: 600;
            color: #14213D;
        }

        /* ==========================================
           15. FILE UPLOADER
        ========================================== */

        [data-testid="stFileUploader"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 14px;
            padding: 1rem;
        }

        [data-testid="stFileUploaderDropzone"] {
            background: #F8FAFF;
            border: 2px dashed #BFD0F5;
            border-radius: 12px;
        }

        /* ==========================================
           16. FORMS
        ========================================== */

        [data-testid="stForm"] {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.5rem;
        }

        /* ==========================================
           17. ALERTS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        /* ==========================================
           18. PROGRESS BARS
        ========================================== */

        .stProgress > div > div {
            border-radius: 20px;
        }

        .stProgress > div > div > div {
            background: #2563EB;
            border-radius: 20px;
        }

        /* ==========================================
           19. DIVIDERS
        ========================================== */

        hr {
            border-color: #E2E8F0;
            margin-top: 1.5rem;
            margin-bottom: 1.5rem;
        }

        /* ==========================================
           20. RESPONSIVE DESIGN
        ========================================== */

        @media (max-width: 768px) {

            .main .block-container {
                padding: 1.2rem 1rem 2rem;
            }

            h1 {
                font-size: 1.65rem !important;
            }

            [data-testid="stMetric"] {
                padding: 1rem;
            }

            [data-testid="stSidebar"] h1 {
                font-size: 1.45rem !important;
            }

            [data-testid="stSidebar"]
            [class*="st-key-nav_button_"] button {
                min-height: 44px !important;
                padding: 10px 14px !important;
            }
        }

        </style>
        """,
        unsafe_allow_html=True
    )
