
import re
import streamlit as st

from modules.style import apply_custom_style
from modules.pdf_processor import extract_pdf_text
from modules.text_chunker import chunk_document
from modules.ai_tutor import AITutor
from modules.quiz_generator import QuizGenerator
from modules.answer_evaluator import AnswerEvaluator
from modules.progress_tracker import ProgressTracker
from modules.dashboard import show_dashboard

from database.database import (
    create_tables,
    save_quiz_result,
    save_answer_result
)


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Personalized Learning Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_style()
create_tables()


# =====================================================
# 2. SESSION STATE
# =====================================================

DEFAULT_STATE = {
    "document_text": "",
    "document_chunks": [],
    "document_name": "",
    "tutor": None,
    "quiz_questions": [],
    "quiz_submitted": False,
    "quiz_result": None,
    "quiz_topic": "",
    "quiz_version": 0,
    "current_page": "🏠 Home",
    "reference_mode": "Generate from PDF",
    "reference_answer_input": "",
    "reference_question": "",
    "reference_sources": [],
    "reference_generated": False,
    "evaluation_result": None,
    "evaluation_saved": False,
    "quiz_scope": "All Topics",
    "quiz_selected_topic": "",
    "quiz_custom_topic": ""
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value

if st.session_state.tutor is None:
    st.session_state.tutor = AITutor()


# =====================================================
# 3. NAVIGATION CONFIGURATION
# =====================================================

NAVIGATION = {
    "🏠 Home": "Home",
    "📚 Study Materials": "Study Materials",
    "🤖 AI Tutor": "AI Tutor",
    "📝 Quiz Generator": "Quiz Generator",
    "✅ Answer Evaluator": "Answer Evaluator",
    "📊 Learning Dashboard": "Learning Dashboard",
    "🎯 Study Recommendations": "Study Recommendations"
}

if st.session_state.current_page not in NAVIGATION:
    st.session_state.current_page = "🏠 Home"


# =====================================================
# 4. VERTICAL NAVIGATION STYLING
# =====================================================

st.markdown(
    """
    <style>

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"] {
        width: 100% !important;
        margin-bottom: 4px !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"] button {
        width: 100% !important;
        min-height: 48px !important;
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        justify-content: flex-start !important;
        padding: 12px 18px !important;
        background: #1B2D4E !important;
        color: #F1F5F9 !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
        font-size: 14px !important;
        font-weight: 550 !important;
        text-align: left !important;
        box-shadow: none !important;
        transition: all 0.2s ease !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button > div,

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button > span {
        display: flex !important;
        flex-direction: row !important;
        align-items: center !important;
        justify-content: flex-start !important;
        width: 100% !important;
        text-align: left !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button [data-testid="stMarkdownContainer"] {
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        width: 100% !important;
        text-align: left !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button p {
        color: #F1F5F9 !important;
        font-size: 14px !important;
        font-weight: 550 !important;
        text-align: left !important;
        margin: 0 !important;
        width: 100% !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button:hover {
        background: #29446F !important;
        border-color: #47699B !important;
        color: #FFFFFF !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button[kind="primary"] {
        background: #2854A2 !important;
        border-color: #5B8DE0 !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        box-shadow:
            0 3px 12px rgba(0, 0, 0, 0.14) !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button[kind="primary"] p {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    [data-testid="stSidebar"]
    [class*="st-key-nav_button_"]
    button:focus-visible {
        outline: 2px solid #93C5FD !important;
        outline-offset: 2px !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# 5. HELPER FUNCTIONS
# =====================================================

def navigate_to(destination):
    st.session_state.current_page = destination


def reset_evaluation():
    st.session_state.evaluation_result = None
    st.session_state.evaluation_saved = False


def reset_reference():
    st.session_state.reference_answer_input = ""
    st.session_state.reference_question = ""
    st.session_state.reference_sources = []
    st.session_state.reference_generated = False
    reset_evaluation()


def reset_quiz():
    st.session_state.quiz_questions = []
    st.session_state.quiz_result = None
    st.session_state.quiz_submitted = False
    st.session_state.quiz_topic = ""
    st.session_state.quiz_version += 1


def normalize_text(text):
    return re.sub(
        r"\s+",
        " ",
        str(text)
    ).strip().casefold()


# =====================================================
# 6. EXTRACT DOCUMENT TOPICS
# =====================================================

def extract_document_sections(document_text):
    """
    Detect numbered sections from the uploaded PDF.

    Example:
        1. Artificial Intelligence
        2. Machine Learning
        3. Deep Learning

    Returns a dictionary mapping each section title
    to its corresponding text.
    """

    if not document_text:
        return {}

    lines = document_text.splitlines()

    heading_pattern = re.compile(
        r"^\s*(\d+)\.\s+"
        r"([A-Za-z][A-Za-z0-9 ,/&:+-]*)\s*$"
    )

    sections = {}
    current_topic = None
    current_lines = []

    def save_current_section():

        if current_topic and current_lines:

            content = "\n".join(
                current_lines
            ).strip()

            if content:
                sections[current_topic] = content

    for line in lines:

        stripped = line.strip()

        if stripped.casefold().startswith(
            "suggested practice questions"
        ):
            break

        match = heading_pattern.match(
            stripped
        )

        if match:

            heading = match.group(2).strip()

            if heading.endswith("?"):
                continue

            save_current_section()

            current_topic = heading
            current_lines = []
            continue

        if current_topic is not None:

            lower = stripped.casefold()

            if re.fullmatch(
                r"page\s+\d+",
                stripped,
                flags=re.IGNORECASE
            ):
                continue

            if (
                "personalized learning assistant"
                in lower
                and "test material" in lower
            ):
                continue

            current_lines.append(line)

    save_current_section()

    return sections


# =====================================================
# 7. TOPIC-AWARE QUIZ SELECTION
# =====================================================

def get_topic_questions(
    generator,
    document_text,
    topic_text,
    requested_count
):
    """
    Generate questions specifically from one PDF section.

    Important:
    - Facts come only from the selected section.
    - Distractors can come from the complete PDF.
    - Global quiz deduplication is bypassed.
    - Independent facts in one sentence are retained.
    - Duplicate questions and answers are rejected.
    - Every question retains its original source.
    """

    if not topic_text or requested_count <= 0:
        return []

    # -------------------------------------------------
    # STEP 1: EXTRACT FULL DOCUMENT SENTENCES
    # -------------------------------------------------

    document_sentences = (
        generator.extract_sentences(
            document_text
        )
    )

    # -------------------------------------------------
    # STEP 2: EXTRACT SELECTED TOPIC SENTENCES
    # -------------------------------------------------

    topic_sentences = (
        generator.extract_sentences(
            topic_text
        )
    )

    if not topic_sentences:
        return []

    # -------------------------------------------------
    # STEP 3: BUILD DISTRACTOR BANK FROM FULL PDF
    # -------------------------------------------------

    document_facts = (
        generator.extract_facts(
            document_sentences
        )
    )

    answer_bank = (
        generator.extract_answer_bank(
            document_sentences,
            document_facts
        )
    )

    # -------------------------------------------------
    # STEP 4: EXTRACT FACTS ONLY FROM SELECTED TOPIC
    # -------------------------------------------------

    topic_facts = (
        generator.extract_facts(
            topic_sentences
        )
    )

    # -------------------------------------------------
    # STEP 5: GENERATE TOPIC QUESTIONS DIRECTLY
    # -------------------------------------------------

    # Unlike generate_quiz(document_text, 500),
    # this does not remove questions because
    # another section uses a similar answer.

    fact_questions = (
        generator.create_fact_questions(
            topic_facts,
            answer_bank
        )
    )

    application_questions = (
        generator.create_application_questions(
            topic_facts,
            answer_bank
        )
    )

    definition_questions = (
        generator.create_definition_questions(
            topic_sentences,
            answer_bank
        )
    )

    candidates = (
        fact_questions
        + application_questions
        + definition_questions
    )

    if not candidates:
        return []

    # -------------------------------------------------
    # STEP 6: VERIFY SOURCE BELONGS TO SELECTED TOPIC
    # -------------------------------------------------

    normalized_sentences = {
        normalize_text(sentence)
        for sentence in topic_sentences
    }

    normalized_section = normalize_text(
        topic_text
    )

    verified_candidates = []

    for question in candidates:

        explanation = normalize_text(
            question.get("explanation", "")
        )

        if not explanation:
            continue

        if (
            explanation in normalized_sentences
            or explanation in normalized_section
        ):
            verified_candidates.append(
                question
            )

    if not verified_candidates:
        return []

    # -------------------------------------------------
    # STEP 7: IDENTIFY MAIN TOPIC DEFINITION
    # -------------------------------------------------

    topic_definitions = (
        generator.extract_definitions(
            topic_sentences
        )
    )

    main_definition = None

    if topic_definitions:

        main_definition = normalize_text(
            topic_definitions[0]["sentence"]
        )

    # -------------------------------------------------
    # STEP 8: GROUP QUESTIONS BY SOURCE SENTENCE
    # -------------------------------------------------

    grouped = {}

    for question in verified_candidates:

        source_key = normalize_text(
            question["explanation"]
        )

        grouped.setdefault(
            source_key,
            []
        ).append(question)

    # -------------------------------------------------
    # STEP 9: QUESTION PRIORITIES
    # -------------------------------------------------

    def question_priority(question):

        question_text = normalize_text(
            question["question"]
        )

        # Prefer a direct subset relationship.
        if "is a subset of which field" in question_text:
            return 0

        # Prefer the architecture fact.
        if question_text.startswith(
            "according to the pdf, what does"
        ):
            return 1

        # Then definition questions.
        if question_text.startswith(
            "which concept matches"
        ):
            return 2

        # Resource requirements.
        if "characteristic" in question_text:
            return 3

        # Application questions.
        if question_text.startswith(
            "which exact phrase completes"
        ):
            return 4

        # Other completion questions.
        if question_text.startswith(
            "complete"
        ):
            return 5

        return 6

    for source_questions in grouped.values():

        source_questions.sort(
            key=question_priority
        )

    # -------------------------------------------------
    # STEP 10: PRIORITIZE THE MAIN TOPIC SENTENCE
    # -------------------------------------------------

    source_keys = list(
        grouped.keys()
    )

    if (
        main_definition
        and main_definition in source_keys
    ):

        source_keys.remove(
            main_definition
        )

        source_keys.insert(
            0,
            main_definition
        )

    # -------------------------------------------------
    # STEP 11: SELECT UNIQUE QUESTIONS
    # -------------------------------------------------

    selected = []

    used_answers = set()
    used_questions = set()
    used_sources = set()

    def add_question(question):

        answer_key = normalize_text(
            question.get("correct_answer", "")
        )

        question_key = normalize_text(
            question.get("question", "")
        )

        source_key = normalize_text(
            question.get("explanation", "")
        )

        if not answer_key or not question_key:
            return False

        if answer_key in used_answers:
            return False

        if question_key in used_questions:
            return False

        selected.append(
            question.copy()
        )

        used_answers.add(
            answer_key
        )

        used_questions.add(
            question_key
        )

        used_sources.add(
            source_key
        )

        return True

    # -------------------------------------------------
    # FIRST PASS: ONE QUESTION PER SOURCE SENTENCE
    # -------------------------------------------------

    for source_key in source_keys:

        if len(selected) >= requested_count:
            break

        if source_key in used_sources:
            continue

        for question in grouped[source_key]:

            if add_question(question):
                break

    # -------------------------------------------------
    # SECOND PASS: ADD INDEPENDENT FACTS FROM
    # ALREADY-USED SENTENCES
    # -------------------------------------------------

    if len(selected) < requested_count:

        for source_key in source_keys:

            if len(selected) >= requested_count:
                break

            for question in grouped[source_key]:

                if len(selected) >= requested_count:
                    break

                add_question(question)

    # -------------------------------------------------
    # STEP 12: ASSIGN SEQUENTIAL QUESTION IDs
    # -------------------------------------------------

    for index, question in enumerate(
        selected,
        start=1
    ):

        question["question_id"] = index

        question.pop(
            "_fact_id",
            None
        )

        question.pop(
            "_priority",
            None
        )

    return selected


# =====================================================
# 8. SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🎓 Learning AI")

    st.caption(
        "PERSONALIZED LEARNING WORKSPACE"
    )

    st.divider()

    st.markdown("**Navigation**")

    for index, label in enumerate(NAVIGATION):

        is_active = (
            st.session_state.current_page == label
        )

        st.button(
            label,
            key=f"nav_button_{index}",
            type=(
                "primary"
                if is_active
                else "secondary"
            ),
            width="stretch",
            on_click=navigate_to,
            args=(label,)
        )

    page = NAVIGATION[
        st.session_state.current_page
    ]

    st.divider()

    st.subheader("Current Document")

    with st.container(border=True):

        if st.session_state.document_name:

            st.caption("DOCUMENT READY")

            st.markdown(
                "**📄 Current PDF**"
            )

            st.text(
                st.session_state.document_name
            )

            st.caption(
                f"{len(st.session_state.document_chunks)} "
                "indexed chunks"
            )

        else:

            st.caption("NO DOCUMENT LOADED")

            st.write(
                "📂 No document uploaded"
            )

    st.divider()

    st.caption(
        "AI-Powered Personalized Learning Assistant"
    )


# =====================================================
# 9. HOME
# =====================================================

if page == "Home":

    st.title(
        "AI-Powered Personalized Learning Assistant"
    )

    st.write(
        "Your intelligent learning workspace. "
        "Upload study materials, explore concepts, "
        "practice quizzes, evaluate written answers, "
        "and monitor your learning progress."
    )

    st.divider()

    st.subheader("Explore Learning Tools")

    col1, col2, col3 = st.columns(
        3,
        gap="large"
    )

    with col1:
        with st.container(border=True):
            st.subheader("📚 Smart Learning")
            st.write(
                "Upload PDF study materials and "
                "prepare your personalized "
                "learning workspace."
            )

    with col2:
        with st.container(border=True):
            st.subheader("🤖 AI Tutor")
            st.write(
                "Ask questions and retrieve "
                "relevant explanations from "
                "your uploaded documents."
            )

    with col3:
        with st.container(border=True):
            st.subheader("📝 Practice Quizzes")
            st.write(
                "Generate multiple-choice "
                "questions from your "
                "study materials."
            )

    col4, col5, col6 = st.columns(
        3,
        gap="large"
    )

    with col4:
        with st.container(border=True):
            st.subheader("✅ Answer Evaluation")
            st.write(
                "Evaluate written answers "
                "using text similarity, "
                "concept coverage, and "
                "basic contradiction checks."
            )

    with col5:
        with st.container(border=True):
            st.subheader("📊 Learning Analytics")
            st.write(
                "Track quiz scores and "
                "monitor your academic "
                "progress over time."
            )

    with col6:
        with st.container(border=True):
            st.subheader("🎯 Study Recommendations")
            st.write(
                "Identify weaker topics "
                "and receive personalized "
                "study suggestions."
            )

    st.divider()

    st.subheader("Your Learning Overview")

    tracker = ProgressTracker()
    overview = tracker.get_overview()

    m1, m2, m3 = st.columns(
        3,
        gap="large"
    )

    with m1:
        st.metric(
            "Completed Quizzes",
            overview["total_quizzes"]
        )

    with m2:
        st.metric(
            "Average Quiz Score",
            f'{overview["average_score"]:.1f}%'
        )

    with m3:
        st.metric(
            "Topics Practiced",
            overview["total_topics"]
        )

    st.divider()

    st.info(
        "Getting started: Upload a PDF in "
        "Study Materials, then explore the "
        "AI Tutor and Quiz Generator."
    )


# =====================================================
# 10. STUDY MATERIALS
# =====================================================

elif page == "Study Materials":

    st.title("📚 Study Materials")

    st.write(
        "Upload a PDF document to prepare "
        "your personalized learning workspace."
    )

    st.divider()

    with st.container(border=True):

        st.subheader("Upload Your Document")

        uploaded_file = st.file_uploader(
            "Choose a PDF study material",
            type=["pdf"]
        )

        if uploaded_file is not None:

            st.caption(
                f"Selected file: {uploaded_file.name}"
            )

            if st.button(
                "Process Document",
                type="primary"
            ):

                with st.spinner(
                    "Processing and indexing PDF..."
                ):

                    result = extract_pdf_text(
                        uploaded_file
                    )

                    if result["success"]:

                        chunks = chunk_document(result)
                        tutor = AITutor()
                        indexed = tutor.load_document(chunks)

                        if indexed:

                            st.session_state.document_text = (
                                result["text"]
                            )
                            st.session_state.document_chunks = chunks
                            st.session_state.document_name = (
                                uploaded_file.name
                            )
                            st.session_state.tutor = tutor

                            reset_quiz()

                            st.session_state.quiz_scope = (
                                "All Topics"
                            )
                            st.session_state.quiz_selected_topic = ""
                            st.session_state.quiz_custom_topic = ""

                            reset_reference()

                            st.success(
                                "Document processed successfully!"
                            )

                        else:

                            st.error(
                                "The document could not be "
                                "indexed. Please try a "
                                "text-based PDF."
                            )

                    else:

                        st.error(
                            result.get(
                                "message",
                                "Unable to process the PDF."
                            )
                        )

    if st.session_state.document_text:

        st.divider()
        st.subheader("Document Information")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Indexed Chunks",
                len(st.session_state.document_chunks)
            )

        with col2:
            st.metric(
                "Extracted Words",
                len(st.session_state.document_text.split())
            )

        with st.container(border=True):

            st.write(
                "**Filename:**",
                st.session_state.document_name
            )

            with st.expander(
                "View Extracted Document Text"
            ):
                st.text_area(
                    "Document Content",
                    st.session_state.document_text,
                    height=350
                )


# =====================================================
# 11. AI TUTOR
# =====================================================

elif page == "AI Tutor":

    st.title("🤖 AI Tutor")

    st.write(
        "Ask questions based on your "
        "uploaded study materials."
    )

    st.divider()

    if not st.session_state.document_chunks:

        st.warning(
            "Please upload a PDF in "
            "Study Materials first."
        )

    else:

        with st.container(border=True):

            st.subheader("Ask Your Document")

            question = st.text_input(
                "Enter your question",
                placeholder="What is Machine Learning?"
            )

            if st.button(
                "Get Answer",
                type="primary"
            ):

                if not question.strip():

                    st.warning(
                        "Please enter a question."
                    )

                else:

                    with st.spinner(
                        "Searching your study material..."
                    ):
                        result = (
                            st.session_state.tutor.ask_question(
                                question
                            )
                        )

                    if result["success"]:

                        st.divider()

                        with st.container(border=True):
                            st.subheader("AI Tutor Answer")
                            st.write(result["answer"])

                        with st.expander(
                            "View Document Sources"
                        ):

                            for index, source in enumerate(
                                result["sources"],
                                start=1
                            ):

                                st.markdown(
                                    f"**Source {index} — "
                                    f"Page {source['page_number']}**"
                                )

                                st.write(source["text"])

                                st.caption(
                                    "Similarity: "
                                    f"{source['similarity_score']:.2f}%"
                                )

                                st.divider()

                    else:
                        st.warning(result["answer"])


# =====================================================
# 12. QUIZ GENERATOR
# =====================================================

elif page == "Quiz Generator":

    st.title("📝 Quiz Generator")

    st.write(
        "Generate multiple-choice questions "
        "strictly from your uploaded PDF."
    )

    st.divider()

    if not st.session_state.document_text:

        st.warning(
            "Please upload a PDF in "
            "Study Materials first."
        )

    else:

        sections = extract_document_sections(
            st.session_state.document_text
        )

        with st.container(border=True):

            st.subheader("Quiz Settings")

            st.caption(
                "Source: "
                f"{st.session_state.document_name}"
            )

            scope = st.radio(
                "Question Scope",
                options=[
                    "All Topics",
                    "Specific Topic",
                    "Custom Topic"
                ],
                key="quiz_scope",
                horizontal=True,
                on_change=reset_quiz
            )

            selected_topic = ""
            topic_content = None

            if scope == "All Topics":

                st.info(
                    "Questions will cover the entire "
                    "uploaded PDF."
                )

                selected_topic = "General AI & ML"

            elif scope == "Specific Topic":

                if sections:

                    available_topics = list(
                        sections.keys()
                    )

                    current_topic = (
                        st.session_state.quiz_selected_topic
                    )

                    if current_topic not in available_topics:
                        st.session_state.quiz_selected_topic = (
                            available_topics[0]
                        )

                    selected_topic = st.selectbox(
                        "Select Topic",
                        options=available_topics,
                        key="quiz_selected_topic",
                        on_change=reset_quiz
                    )

                    topic_content = sections[
                        selected_topic
                    ]

                    st.caption(
                        "Questions will be selected "
                        "from this PDF section."
                    )

                else:

                    st.warning(
                        "No numbered topic sections "
                        "were detected in this PDF."
                    )

            else:

                custom_topic = st.text_input(
                    "Enter Topic Name",
                    placeholder="e.g. Deep Learning",
                    key="quiz_custom_topic",
                    on_change=reset_quiz
                ).strip()

                if custom_topic:

                    matching_topic = next(
                        (
                            name
                            for name in sections
                            if (
                                name.casefold()
                                == custom_topic.casefold()
                            )
                        ),
                        None
                    )

                    if matching_topic:

                        selected_topic = matching_topic
                        topic_content = sections[
                            matching_topic
                        ]

                        st.success(
                            "Matching PDF section found: "
                            f"{matching_topic}"
                        )

                    else:

                        st.warning(
                            "Enter the name of an existing "
                            "PDF section. Custom topics "
                            "must match a detected section "
                            "to ensure questions remain "
                            "grounded in the document."
                        )

            num_questions = st.slider(
                "Number of Questions",
                min_value=1,
                max_value=20,
                value=5
            )

            if st.button(
                "Generate Quiz",
                type="primary"
            ):

                if not selected_topic:

                    reset_quiz()

                    st.warning(
                        "Please select a valid topic "
                        "before generating a quiz."
                    )

                else:

                    generator = QuizGenerator()

                    with st.spinner(
                        "Generating quiz questions..."
                    ):

                        if scope == "All Topics":

                            questions = (
                                generator.generate_quiz(
                                    st.session_state.document_text,
                                    num_questions
                                )
                            )

                        else:

                            questions = get_topic_questions(
                                generator,
                                st.session_state.document_text,
                                topic_content,
                                num_questions
                            )

                    st.session_state.quiz_questions = (
                        questions
                    )

                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_result = None
                    st.session_state.quiz_topic = (
                        selected_topic
                    )
                    st.session_state.quiz_version += 1

                    if not questions:

                        st.warning(
                            "Unable to generate reliable "
                            "questions for this topic. "
                            "Try All Topics or select "
                            "another PDF section."
                        )

                    else:

                        st.success(
                            f"Generated {len(questions)} "
                            "questions successfully!"
                        )

                        if len(questions) < num_questions:

                            st.info(
                                "Fewer questions were generated "
                                "because the selected PDF content "
                                "did not provide enough suitable "
                                "questions and answer choices."
                            )

        questions = st.session_state.quiz_questions

        if questions:

            st.divider()

            st.subheader("Practice Quiz")

            st.caption(
                "Topic: "
                f"{st.session_state.quiz_topic}"
            )

            with st.form(
                key=(
                    "quiz_form_"
                    f"{st.session_state.quiz_version}"
                )
            ):

                answers = {}

                for item in questions:

                    st.markdown(
                        f"### Question {item['question_id']}"
                    )

                    st.write(item["question"])

                    answers[item["question_id"]] = st.radio(
                        "Choose your answer",
                        options=item["options"],
                        index=None,
                        key=(
                            f"answer_"
                            f"{st.session_state.quiz_version}_"
                            f"{item['question_id']}"
                        )
                    )

                    st.divider()

                submitted = st.form_submit_button(
                    "Submit Quiz",
                    type="primary"
                )

            if submitted:

                if st.session_state.quiz_submitted:

                    st.info(
                        "This quiz has already been "
                        "submitted. Generate another "
                        "quiz to try again."
                    )

                elif any(
                    answer is None
                    for answer in answers.values()
                ):

                    st.warning(
                        "Please answer all questions "
                        "before submitting."
                    )

                else:

                    generator = QuizGenerator()

                    result = generator.evaluate_quiz(
                        questions,
                        answers
                    )

                    st.session_state.quiz_result = result
                    st.session_state.quiz_submitted = True

                    save_quiz_result(
                        topic=st.session_state.quiz_topic,
                        total_questions=result["total_questions"],
                        correct_answers=result["correct_answers"],
                        score_percentage=result["score_percentage"]
                    )

            if st.session_state.quiz_result:

                result = st.session_state.quiz_result

                st.divider()

                st.subheader("Quiz Results")

                r1, r2, r3 = st.columns(3)

                with r1:
                    st.metric(
                        "Quiz Score",
                        f"{result['score_percentage']:.1f}%"
                    )

                with r2:
                    st.metric(
                        "Correct Answers",
                        result["correct_answers"]
                    )

                with r3:
                    st.metric(
                        "Total Questions",
                        result["total_questions"]
                    )

                st.success(
                    "Your quiz result has been saved."
                )

                with st.expander("Review Your Answers"):

                    for item in result["results"]:

                        st.markdown(
                            f"**Question {item['question_id']}**"
                        )

                        st.write(item["question"])

                        st.write(
                            "**Your Answer:**",
                            item["selected_answer"]
                        )

                        st.write(
                            "**Correct Answer:**",
                            item["correct_answer"]
                        )

                        st.write(
                            "**Explanation:**",
                            item["explanation"]
                        )

                        st.divider()


# =====================================================
# 13. ANSWER EVALUATOR
# =====================================================

elif page == "Answer Evaluator":

    st.title("✅ Answer Evaluator")

    st.write(
        "Evaluate written answers using a reference "
        "generated from your PDF or entered manually."
    )

    st.divider()

    with st.container(border=True):

        st.subheader("Written Answer Assessment")

        reference_mode = st.radio(
            "Reference Answer Source",
            options=[
                "Generate from PDF",
                "Enter Manually"
            ],
            key="reference_mode",
            horizontal=True,
            on_change=reset_reference
        )

        if reference_mode == "Generate from PDF":

            if not st.session_state.document_chunks:

                st.warning(
                    "No PDF is currently indexed. "
                    "Upload and process a PDF in "
                    "Study Materials, or choose "
                    "'Enter Manually'."
                )

            else:

                st.caption(
                    "Using document: "
                    f"{st.session_state.document_name}"
                )

        topic = st.text_input(
            "Topic",
            placeholder="Machine Learning",
            key="evaluation_topic",
            on_change=reset_evaluation
        )

        question = st.text_area(
            "Question",
            placeholder="Explain Machine Learning.",
            key="evaluation_question",
            on_change=reset_reference
        )

        if reference_mode == "Generate from PDF":

            generate_disabled = not bool(
                st.session_state.document_chunks
            )

            if st.button(
                "Generate Reference Answer from PDF",
                type="primary",
                disabled=generate_disabled
            ):

                if not question.strip():

                    st.warning(
                        "Please enter a question first."
                    )

                else:

                    with st.spinner(
                        "Finding a reference answer "
                        "in your PDF..."
                    ):

                        result = (
                            st.session_state.tutor.ask_question(
                                question.strip(),
                                top_k=5
                            )
                        )

                    if (
                        result.get("success")
                        and result.get("answer", "").strip()
                    ):

                        st.session_state.reference_answer_input = (
                            result["answer"].strip()
                        )

                        st.session_state.reference_question = (
                            question.strip()
                        )

                        st.session_state.reference_sources = (
                            result.get("sources", [])
                        )

                        st.session_state.reference_generated = True

                        reset_evaluation()

                        st.success(
                            "Reference answer retrieved "
                            "from your PDF. Review and edit "
                            "it before evaluating."
                        )

                    else:

                        st.session_state.reference_answer_input = ""
                        st.session_state.reference_question = ""
                        st.session_state.reference_sources = []
                        st.session_state.reference_generated = False

                        reset_evaluation()

                        st.warning(
                            result.get(
                                "answer",
                                "No suitable reference answer "
                                "was found in the PDF."
                            )
                        )

        reference_answer = st.text_area(
            "Reference Answer",
            key="reference_answer_input",
            height=180,
            placeholder=(
                "Generate an answer from your PDF "
                "or enter a reference answer here."
            ),
            on_change=reset_evaluation
        )

        if (
            reference_mode == "Generate from PDF"
            and st.session_state.reference_generated
            and st.session_state.reference_sources
        ):

            with st.expander(
                "View Reference Answer Sources"
            ):

                for index, source in enumerate(
                    st.session_state.reference_sources,
                    start=1
                ):

                    page_number = source.get(
                        "page_number", "Unknown"
                    )

                    st.markdown(
                        f"**Source {index} — "
                        f"Page {page_number}**"
                    )

                    st.write(
                        source.get("text", "")
                    )

                    similarity = source.get(
                        "similarity_score"
                    )

                    if isinstance(
                        similarity,
                        (int, float)
                    ):

                        st.caption(
                            f"Similarity: {similarity:.2f}%"
                        )

                    st.divider()

        student_answer = st.text_area(
            "Your Answer",
            key="evaluation_student_answer",
            height=180,
            placeholder=(
                "Write your explanation "
                "in your own words."
            ),
            on_change=reset_evaluation
        )

        if st.button(
            "Evaluate Answer",
            type="primary"
        ):

            if not all([
                topic.strip(),
                question.strip(),
                reference_answer.strip(),
                student_answer.strip()
            ]):

                st.warning(
                    "Please complete the topic, "
                    "question, reference answer, "
                    "and your answer."
                )

            else:

                evaluator = AnswerEvaluator()

                with st.spinner(
                    "Evaluating your answer..."
                ):

                    result = evaluator.evaluate_answer(
                        student_answer,
                        reference_answer
                    )

                if result["success"]:

                    st.session_state.evaluation_result = result

                    save_answer_result(
                        topic=topic.strip(),
                        question=question.strip(),
                        student_answer=student_answer.strip(),
                        reference_answer=reference_answer.strip(),
                        score=result["score"],
                        grade=result["grade"]
                    )

                    st.session_state.evaluation_saved = True

                else:

                    st.session_state.evaluation_result = None
                    st.session_state.evaluation_saved = False
                    st.warning(result["feedback"])

    if st.session_state.evaluation_result:

        result = st.session_state.evaluation_result

        st.divider()

        st.subheader("Evaluation Results")

        m1, m2, m3 = st.columns(3)

        with m1:
            st.metric(
                "Evaluation Score",
                f"{result['score']:.2f}%"
            )

        with m2:
            st.metric(
                "Text Similarity",
                f"{result.get('similarity_score', 0):.2f}%"
            )

        with m3:
            st.metric(
                "Concept Coverage",
                f"{result.get('concept_coverage', 0):.2f}%"
            )

        st.subheader(result["grade"])

        st.write(result["feedback"])

        with st.expander(
            "View Detailed Evaluation"
        ):

            st.write(
                "**Matched Keywords:**",
                ", ".join(
                    result["matched_keywords"]
                ) or "None"
            )

            st.write(
                "**Missing Keywords:**",
                ", ".join(
                    result["missing_keywords"]
                ) or "None"
            )

            st.write(
                "**Matched Concepts:**",
                ", ".join(
                    result.get("matched_concepts", [])
                ) or "None"
            )

            st.write(
                "**Missing Concepts:**",
                ", ".join(
                    result.get("missing_concepts", [])
                ) or "None"
            )

            contradictions = result.get(
                "contradictions", []
            )

            if contradictions:

                st.warning(
                    "Possible contradictions detected:"
                )

                for contradiction in contradictions:
                    st.write(f"- {contradiction}")

        st.caption(
            "This evaluation is an automated "
            "estimate, not a verified assessment "
            "of factual correctness."
        )

        if st.session_state.evaluation_saved:

            st.success(
                "Evaluation saved successfully."
            )


# =====================================================
# 14. LEARNING DASHBOARD
# =====================================================

elif page == "Learning Dashboard":

    show_dashboard()


# =====================================================
# 15. STUDY RECOMMENDATIONS
# =====================================================

elif page == "Study Recommendations":

    st.title(
        "🎯 Personalized Study Recommendations"
    )

    st.write(
        "Review your topic performance and "
        "discover suggested learning activities."
    )

    st.divider()

    tracker = ProgressTracker()

    topic_performance = (
        tracker.get_topic_performance()
    )

    study_plan = tracker.get_study_plan()

    if not topic_performance:

        st.info(
            "Complete quizzes or written-answer "
            "evaluations to receive personalized "
            "study recommendations."
        )

    else:

        st.subheader("Your Topic Performance")

        for item in topic_performance:

            with st.container(border=True):

                st.markdown(
                    f"### {item['topic']}"
                )

                quiz_score = item.get("quiz_score")
                answer_score = item.get("answer_score")
                combined_score = item["score"]

                score_col1, score_col2, score_col3 = (
                    st.columns(3, gap="large")
                )

                with score_col1:

                    st.metric(
                        "Quiz Score",
                        (
                            f"{quiz_score:.1f}%"
                            if quiz_score is not None
                            else "—"
                        )
                    )

                    if quiz_score is None:
                        st.caption("Not attempted")

                with score_col2:

                    st.metric(
                        "Written Answer Score",
                        (
                            f"{answer_score:.1f}%"
                            if answer_score is not None
                            else "—"
                        )
                    )

                    if answer_score is None:
                        st.caption("Not attempted")

                with score_col3:

                    st.metric(
                        "Combined Score",
                        f"{combined_score:.1f}%"
                    )

                st.progress(
                    min(
                        max(combined_score / 100, 0),
                        1
                    )
                )

                st.caption(
                    f"{item['performance_level']} Performance "
                    f"| {item['priority']} Priority"
                )

                st.write(
                    "**Recommended Practice Focus:**",
                    item.get(
                        "practice_focus",
                        "General Revision"
                    )
                )

        st.divider()

        st.subheader("Recommended Study Plan")

        for item in study_plan:

            with st.expander(
                f"{item['topic']} — "
                f"{item['duration_minutes']} minutes"
            ):

                st.write(
                    "**Priority:**",
                    item["priority"]
                )

                st.write(
                    "**Activity:**",
                    item["activity"]
                )

                st.write(
                    "**Recommendation:**",
                    item["recommendation"]
                )
