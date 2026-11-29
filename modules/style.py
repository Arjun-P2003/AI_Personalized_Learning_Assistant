
import streamlit as st


def apply_custom_style():
    """Apply consistent, accessible styling to the learning assistant."""

    st.markdown(
        """
        <style>

        /* ==========================================
           1. GLOBAL APPLICATION
        ========================================== */

        :root {
            color-scheme: light;
        }

        .stApp {
            background: #F5F7FC !important;
            color: #1E293B !important;
            font-family: "Inter", "Segoe UI", Arial, sans-serif;
        }

        [data-testid="stMain"] {
            background: #F5F7FC !important;
            color: #1E293B !important;
        }

        .main .block-container,
        [data-testid="stMainBlockContainer"] {
            max-width: 1380px;
            padding: 2rem 2.5rem 3rem;
        }

        [data-testid="stHeader"] {
            background: transparent !important;
        }

        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] h4,
        [data-testid="stMain"] h5,
        [data-testid="stMain"] h6 {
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
           2. MAIN TEXT AND LABELS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMain"]
        [data-testid="stMarkdownContainer"] li {
            color: #1E293B;
        }

        [data-testid="stMain"]
        [data-testid="stWidgetLabel"],
        [data-testid="stMain"]
        [data-testid="stWidgetLabel"] p,
        [data-testid="stMain"]
        [data-testid="stWidgetLabel"] span {
            color: #334155 !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"]
        [data-testid="stCaptionContainer"],
        [data-testid="stMain"]
        [data-testid="stCaptionContainer"] p {
            color: #64748B !important;
        }

        [data-testid="stMain"]
        [data-testid="stText"] {
            color: #334155 !important;
        }

        /* ==========================================
           3. SIDEBAR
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

        [data-testid="stSidebar"]
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"]
        [data-testid="stMarkdownContainer"] li {
            color: #E2E8F0 !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stText"],
        [data-testid="stSidebar"]
        [data-testid="stText"] * {
            color: #E2E8F0 !important;
        }

        [data-testid="stSidebar"]
        [data-testid="stCaptionContainer"],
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
           4. NAVIGATION BUTTON CONTAINERS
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
           5. NAVIGATION BUTTONS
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

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button[kind="primary"] {
            background: #2854A2 !important;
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

        [data-testid="stSidebar"]
        [class*="st-key-nav_button_"]
        button:focus-visible {
            outline: 2px solid #93C5FD !important;
            outline-offset: 2px !important;
        }

        /* ==========================================
           6. SIDEBAR DOCUMENT STATUS
        ========================================== */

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

        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"] {
            color: #E2E8F0;
        }

        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"]
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"]
        [data-testid="stVerticalBlockBorderWrapper"]
        [data-testid="stText"] {
            color: #E2E8F0 !important;
            overflow-wrap: anywhere;
            word-break: break-word;
        }

        /* ==========================================
           7. PRIMARY BUTTONS
        ========================================== */

        [data-testid="stMain"]
        .stButton > button[kind="primary"],
        [data-testid="stMain"]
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
        .stButton > button[kind="primary"] *,
        [data-testid="stMain"]
        .stFormSubmitButton > button[kind="primary"] * {
            color: #FFFFFF !important;
        }

        [data-testid="stMain"]
        .stButton > button[kind="primary"]:hover,
        [data-testid="stMain"]
        .stFormSubmitButton > button[kind="primary"]:hover {
            background: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
            box-shadow: 0 6px 18px rgba(
                37, 99, 235, 0.20
            );
        }

        /* ==========================================
           8. SECONDARY BUTTONS
        ========================================== */

        [data-testid="stMain"]
        .stButton > button[kind="secondary"],
        [data-testid="stMain"]
        .stFormSubmitButton > button[kind="secondary"] {
            background: #FFFFFF !important;
            color: #1E293B !important;
            border: 1px solid #DCE4F0 !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"]
        .stButton > button[kind="secondary"] *,
        [data-testid="stMain"]
        .stFormSubmitButton > button[kind="secondary"] * {
            color: #1E293B !important;
        }

        [data-testid="stMain"]
        .stButton > button[kind="secondary"]:hover,
        [data-testid="stMain"]
        .stFormSubmitButton > button[kind="secondary"]:hover {
            border-color: #2563EB !important;
            color: #2563EB !important;
        }

        /* ==========================================
           9. INPUT LABELS
        ========================================== */

        [data-testid="stMain"]
        .stTextInput label,
        [data-testid="stMain"]
        .stTextArea label,
        [data-testid="stMain"]
        .stNumberInput label,
        [data-testid="stMain"]
        .stSelectbox label,
        [data-testid="stMain"]
        .stMultiSelect label,
        [data-testid="stMain"]
        .stSlider label,
        [data-testid="stMain"]
        .stRadio label,
        [data-testid="stMain"]
        .stCheckbox label,
        [data-testid="stMain"]
        .stFileUploader label {
            color: #334155 !important;
        }

        [data-testid="stMain"]
        .stTextInput label p,
        [data-testid="stMain"]
        .stTextArea label p,
        [data-testid="stMain"]
        .stNumberInput label p,
        [data-testid="stMain"]
        .stSelectbox label p,
        [data-testid="stMain"]
        .stMultiSelect label p,
        [data-testid="stMain"]
        .stSlider label p,
        [data-testid="stMain"]
        .stRadio label p,
        [data-testid="stMain"]
        .stCheckbox label p,
        [data-testid="stMain"]
        .stFileUploader label p {
            color: #334155 !important;
            font-weight: 600 !important;
        }

        /* ==========================================
           10. TEXT INPUTS AND TEXT AREAS
        ========================================== */

        [data-testid="stMain"]
        .stTextInput input,
        [data-testid="stMain"]
        .stTextArea textarea,
        [data-testid="stMain"]
        .stNumberInput input {
            background: #FFFFFF !important;
            color: #1E293B !important;
            -webkit-text-fill-color: #1E293B !important;
            caret-color: #2563EB !important;
            border: 1px solid #DCE4F0 !important;
            border-radius: 10px !important;
        }

        [data-testid="stMain"]
        input::placeholder,
        [data-testid="stMain"]
        textarea::placeholder {
            color: #64748B !important;
            -webkit-text-fill-color: #64748B !important;
            opacity: 1 !important;
        }

        [data-testid="stMain"]
        .stTextInput input:focus,
        [data-testid="stMain"]
        .stTextArea textarea:focus,
        [data-testid="stMain"]
        .stNumberInput input:focus {
            border-color: #2563EB !important;
            box-shadow: 0 0 0 2px rgba(
                37, 99, 235, 0.10
            ) !important;
        }

        /* ==========================================
           11. RADIO BUTTONS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stRadio"] label,
        [data-testid="stMain"]
        [data-testid="stRadio"] label p,
        [data-testid="stMain"]
        [data-testid="stRadio"] label span {
            color: #334155 !important;
        }

        [data-testid="stMain"]
        [data-testid="stRadio"]
        [role="radiogroup"] {
            color: #334155 !important;
        }

        /* ==========================================
           12. CHECKBOXES
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stCheckbox"] label,
        [data-testid="stMain"]
        [data-testid="stCheckbox"] label p,
        [data-testid="stMain"]
        [data-testid="stCheckbox"] label span {
            color: #334155 !important;
        }

        /* ==========================================
           13. SLIDERS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stSlider"] {
            color: #334155 !important;
        }

        [data-testid="stMain"]
        [data-testid="stSlider"] p,
        [data-testid="stMain"]
        [data-testid="stSlider"] span {
            color: #334155 !important;
        }

        [data-testid="stMain"]
        [data-testid="stSlider"]
        [data-testid="stThumbValue"] {
            color: #2563EB !important;
            font-weight: 700 !important;
        }

        /* ==========================================
           14. SELECTBOXES AND MULTISELECTS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stSelectbox"]
        [data-baseweb="select"] > div,
        [data-testid="stMain"]
        [data-testid="stMultiSelect"]
        [data-baseweb="select"] > div {
            background: #FFFFFF !important;
            color: #1E293B !important;
            border-color: #DCE4F0 !important;
            border-radius: 10px !important;
        }

        [data-testid="stMain"]
        [data-testid="stSelectbox"]
        [data-baseweb="select"] input,
        [data-testid="stMain"]
        [data-testid="stMultiSelect"]
        [data-baseweb="select"] input {
            color: #1E293B !important;
            -webkit-text-fill-color: #1E293B !important;
        }

        [data-testid="stMain"]
        [data-testid="stSelectbox"]
        [data-baseweb="select"] span,
        [data-testid="stMain"]
        [data-testid="stSelectbox"]
        [data-baseweb="select"] div,
        [data-testid="stMain"]
        [data-testid="stMultiSelect"]
        [data-baseweb="select"] span {
            color: #1E293B !important;
        }

        [data-baseweb="popover"] {
            background: #FFFFFF !important;
            color: #1E293B !important;
        }

        [data-baseweb="menu"] {
            background: #FFFFFF !important;
            color: #1E293B !important;
        }

        [data-baseweb="menu"] li {
            color: #1E293B !important;
        }

        [data-baseweb="menu"] li:hover {
            background: #EFF6FF !important;
        }

        /* ==========================================
           15. FILE UPLOADER
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stFileUploader"] {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 14px !important;
            padding: 1rem !important;
        }

        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] {
            background: #F8FAFF !important;
            border: 2px dashed #BFD0F5 !important;
            border-radius: 12px !important;
            color: #334155 !important;
        }

        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] p,
        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] span,
        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzoneInstructions"] *,
        [data-testid="stMain"]
        [data-testid="stFileUploaderFileData"] * {
            color: #475569 !important;
        }

        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] button {
            background: #2563EB !important;
            color: #FFFFFF !important;
            border: 1px solid #2563EB !important;
            border-radius: 10px !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] button * {
            color: #FFFFFF !important;
        }

        [data-testid="stMain"]
        [data-testid="stFileUploaderDropzone"] button:hover {
            background: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
        }

        /* ==========================================
           16. EXPANDERS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stExpander"] {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 14px !important;
            overflow: hidden;
            color: #1E293B !important;
        }

        [data-testid="stMain"]
        [data-testid="stExpander"] summary {
            background: #FFFFFF !important;
            color: #14213D !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"]
        [data-testid="stExpander"] summary p,
        [data-testid="stMain"]
        [data-testid="stExpander"] summary span,
        [data-testid="stMain"]
        [data-testid="stExpander"] summary svg {
            color: #14213D !important;
        }

        [data-testid="stMain"]
        [data-testid="stExpander"] details,
        [data-testid="stMain"]
        [data-testid="stExpander"] details > div {
            background: #FFFFFF !important;
            color: #1E293B !important;
        }

        /* ==========================================
           17. METRIC CARDS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stMetric"] {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 16px !important;
            padding: 1.3rem 1.4rem !important;
            box-shadow: 0 4px 18px rgba(
                15, 23, 42, 0.035
            );
        }

        [data-testid="stMain"]
        [data-testid="stMetricLabel"],
        [data-testid="stMain"]
        [data-testid="stMetricLabel"] * {
            color: #64748B !important;
            font-weight: 600 !important;
        }

        [data-testid="stMain"]
        [data-testid="stMetricValue"],
        [data-testid="stMain"]
        [data-testid="stMetricValue"] * {
            color: #14213D !important;
            font-weight: 800 !important;
        }

        /* ==========================================
           18. CONTENT CARDS
        ========================================== */

        [data-testid="stVerticalBlockBorderWrapper"],
        [data-testid="stVerticalBlockBorderWrapper"] > div {
            border-radius: 14px;
        }

        /* ==========================================
           19. FORMS
        ========================================== */

        [data-testid="stMain"]
        [data-testid="stForm"] {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 16px !important;
            padding: 1.5rem !important;
            color: #1E293B !important;
        }

        /* ==========================================
           20. STREAMLIT ALERTS
           Cross-version alert styling
        ========================================== */

        /*
           Streamlit can apply its alert colors to
           the outer element, an inner container,
           or both. These rules explicitly cover
           all three levels.
        */

        div[data-testid="stAlert"],
        div[data-testid="stAlertContainer"],
        div[data-testid^="stAlertContent"] {
            box-sizing: border-box !important;
            min-width: 0 !important;
            max-width: 100% !important;
        }

        div[data-testid="stAlert"] {
            width: 100% !important;
            border-radius: 12px !important;
            overflow: hidden !important;
            padding: 0 !important;
            margin: 0.25rem 0 !important;
            background: #EFF6FF !important;
            background-color: #EFF6FF !important;
            border: 1px solid #93C5FD !important;
            color: #1E40AF !important;
            box-shadow: none !important;
        }

        div[data-testid="stAlertContainer"] {
            width: 100% !important;
            padding: 0.95rem 1.1rem !important;
            margin: 0 !important;
            border: 0 !important;
            border-radius: inherit !important;
            background: transparent !important;
            background-color: transparent !important;
            color: inherit !important;
            box-shadow: none !important;
        }

        div[data-testid^="stAlertContent"] {
            width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
            border: 0 !important;
            background: transparent !important;
            background-color: transparent !important;
            color: inherit !important;
        }

        /*
           Force message text to remain visible
           regardless of the Streamlit theme.
        */

        div[data-testid="stAlert"]
        [data-testid="stMarkdownContainer"],
        div[data-testid="stAlert"]
        [data-testid="stMarkdownContainer"] *,
        div[data-testid="stAlert"] p,
        div[data-testid="stAlert"] span {
            color: inherit !important;
            -webkit-text-fill-color: currentColor !important;
            white-space: normal !important;
            overflow-wrap: anywhere !important;
            word-break: normal !important;
            line-height: 1.6 !important;
        }

        div[data-testid="stAlert"]
        [data-testid="stMarkdownContainer"] p {
            margin: 0 !important;
        }

        /* INFO — blue */

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentInfo"]
        ),
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentInfo"]
        ) > div {
            background: #EFF6FF !important;
            background-color: #EFF6FF !important;
            color: #1E40AF !important;
            border-color: #93C5FD !important;
        }

        /* WARNING — amber */

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentWarning"]
        ),
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentWarning"]
        ) > div {
            background: #FFFBEB !important;
            background-color: #FFFBEB !important;
            color: #92400E !important;
            border-color: #FCD34D !important;
        }

        /* SUCCESS — green */

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentSuccess"]
        ),
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentSuccess"]
        ) > div {
            background: #ECFDF5 !important;
            background-color: #ECFDF5 !important;
            color: #166534 !important;
            border-color: #86EFAC !important;
        }

        /* ERROR — red */

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentError"]
        ),
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentError"]
        ) > div {
            background: #FEF2F2 !important;
            background-color: #FEF2F2 !important;
            color: #991B1B !important;
            border-color: #FCA5A5 !important;
        }

        /*
           Apply the corresponding text colors
           directly to nested message elements.
        */

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentInfo"]
        ) [data-testid="stMarkdownContainer"],
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentInfo"]
        ) [data-testid="stMarkdownContainer"] * {
            color: #1E40AF !important;
        }

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentWarning"]
        ) [data-testid="stMarkdownContainer"],
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentWarning"]
        ) [data-testid="stMarkdownContainer"] * {
            color: #92400E !important;
        }

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentSuccess"]
        ) [data-testid="stMarkdownContainer"],
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentSuccess"]
        ) [data-testid="stMarkdownContainer"] * {
            color: #166534 !important;
        }

        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentError"]
        ) [data-testid="stMarkdownContainer"],
        div[data-testid="stAlert"]:has(
            [data-testid="stAlertContentError"]
        ) [data-testid="stMarkdownContainer"] * {
            color: #991B1B !important;
        }

        /*
           Some Streamlit versions attach alert
           styling to a role="alert" element.
        */

        [role="alert"][data-testid="stAlert"] {
            isolation: isolate;
        }

        /* ==========================================
           21. PROGRESS BARS
        ========================================== */

        .stProgress > div > div {
            border-radius: 20px;
        }

        .stProgress > div > div > div {
            background: #2563EB;
            border-radius: 20px;
        }

        /* ==========================================
           22. DIVIDERS
        ========================================== */

        hr {
            border-color: #E2E8F0;
            margin-top: 1.5rem;
            margin-bottom: 1.5rem;
        }

        /* ==========================================
           23. RESPONSIVE DESIGN
        ========================================== */

        @media (max-width: 768px) {

            .main .block-container,
            [data-testid="stMainBlockContainer"] {
                padding: 1.2rem 1rem 2rem;
            }

            h1 {
                font-size: 1.65rem !important;
            }

            [data-testid="stMetric"] {
                padding: 1rem !important;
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
