
import sqlite3
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from modules.progress_tracker import ProgressTracker


# =====================================================
# 1. DATABASE CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = (
    BASE_DIR / "database" / "learning_assistant.db"
)


# =====================================================
# 2. LOAD ANSWER EVALUATION HISTORY
# =====================================================

def get_answer_evaluation_history():
    """
    Load saved written-answer evaluations.

    The function checks the database structure
    before reading evaluation records.
    """

    if not DATABASE_PATH.exists():
        return pd.DataFrame()

    try:

        with sqlite3.connect(DATABASE_PATH) as connection:

            tables_df = pd.read_sql_query(
                """
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                """,
                connection
            )

            table_names = set(
                tables_df["name"].tolist()
            )

            if "answer_results" not in table_names:
                return pd.DataFrame()

            columns_df = pd.read_sql_query(
                "PRAGMA table_info(answer_results)",
                connection
            )

            available_columns = set(
                columns_df["name"].tolist()
            )

            required_columns = {
                "topic",
                "score"
            }

            if not required_columns.issubset(
                available_columns
            ):
                return pd.DataFrame()

            select_columns = [
                column
                for column in [
                    "id",
                    "topic",
                    "question",
                    "student_answer",
                    "reference_answer",
                    "score",
                    "grade",
                    "created_at"
                ]
                if column in available_columns
            ]

            query = (
                "SELECT "
                + ", ".join(select_columns)
                + " FROM answer_results"
            )

            if "created_at" in available_columns:
                query += " ORDER BY created_at DESC"

                if "id" in available_columns:
                    query += ", id DESC"

            elif "id" in available_columns:
                query += " ORDER BY id DESC"

            history_df = pd.read_sql_query(
                query,
                connection
            )

            return history_df

    except (
        sqlite3.Error,
        pd.errors.DatabaseError
    ) as error:

        st.warning(
            "Answer evaluation history could not "
            f"be loaded: {error}"
        )

        return pd.DataFrame()


# =====================================================
# 3. ANSWER EVALUATION ANALYTICS
# =====================================================

def show_answer_evaluation_analytics():
    """
    Display analytics for saved written answers.
    """

    st.subheader("Written Answer Evaluation Analytics")

    st.write(
        "Review your written-answer performance, "
        "track evaluation scores, and identify "
        "topics that may need additional practice."
    )

    history_df = get_answer_evaluation_history()

    if history_df.empty:

        st.info(
            "No saved written-answer evaluations "
            "were found. Use the Answer Evaluator "
            "to assess an answer first."
        )

        return

    history_df["score"] = pd.to_numeric(
        history_df["score"],
        errors="coerce"
    )

    history_df = history_df.dropna(
        subset=["score"]
    ).copy()

    if history_df.empty:

        st.info(
            "No valid written-answer scores "
            "are available yet."
        )

        return

    # =============================================
    # EVALUATION METRICS
    # =============================================

    total_evaluations = len(history_df)

    average_score = history_df[
        "score"
    ].mean()

    highest_score = history_df[
        "score"
    ].max()

    topics_evaluated = history_df[
        "topic"
    ].nunique()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Evaluations",
            total_evaluations
        )

    with col2:
        st.metric(
            "Average Written Score",
            f"{average_score:.1f}%"
        )

    with col3:
        st.metric(
            "Highest Written Score",
            f"{highest_score:.1f}%"
        )

    with col4:
        st.metric(
            "Topics Evaluated",
            topics_evaluated
        )

    st.divider()

    # =============================================
    # WRITTEN ANSWER SCORE TREND
    # =============================================

    st.subheader("Written Answer Score Trend")

    trend_df = history_df.copy()

    if "created_at" in trend_df.columns:

        trend_df["created_at"] = pd.to_datetime(
            trend_df["created_at"],
            errors="coerce"
        )

        if "id" in trend_df.columns:

            trend_df = trend_df.sort_values(
                by=["created_at", "id"],
                na_position="last"
            )

        else:

            trend_df = trend_df.sort_values(
                by="created_at",
                na_position="last"
            )

    elif "id" in trend_df.columns:

        trend_df = trend_df.sort_values(
            by="id"
        )

    else:

        trend_df = trend_df.iloc[::-1].copy()

    trend_df = trend_df.reset_index(
        drop=True
    )

    trend_df["Evaluation"] = (
        trend_df.index + 1
    )

    trend_chart = (
        alt.Chart(trend_df)
        .mark_line(
            point=True,
            strokeWidth=3
        )
        .encode(
            x=alt.X(
                "Evaluation:Q",
                title="Evaluation Number",
                axis=alt.Axis(
                    tickMinStep=1
                )
            ),
            y=alt.Y(
                "score:Q",
                title="Written Answer Score (%)",
                scale=alt.Scale(
                    domain=[0, 100]
                )
            ),
            tooltip=[
                alt.Tooltip(
                    "Evaluation:Q",
                    title="Evaluation"
                ),
                alt.Tooltip(
                    "topic:N",
                    title="Topic"
                ),
                alt.Tooltip(
                    "score:Q",
                    title="Score",
                    format=".1f"
                )
            ]
        )
        .properties(
            height=300
        )
    )

    st.altair_chart(
        trend_chart,
        use_container_width=True
    )

    st.caption(
        "Written-answer scores are displayed "
        "in evaluation order."
    )

    st.divider()

    # =============================================
    # WRITTEN ANSWER TOPIC PERFORMANCE
    # =============================================

    st.subheader("Written Answer Topic Performance")

    topic_df = (
        history_df.groupby(
            "topic",
            as_index=False
        )["score"]
        .mean()
    )

    topic_df["score"] = (
        topic_df["score"].round(2)
    )

    topic_df = topic_df.sort_values(
        by="score",
        ascending=True
    )

    topic_chart = (
        alt.Chart(topic_df)
        .mark_bar(
            cornerRadiusEnd=5,
            size=28
        )
        .encode(
            x=alt.X(
                "score:Q",
                title="Average Written Score (%)",
                scale=alt.Scale(
                    domain=[0, 100]
                )
            ),
            y=alt.Y(
                "topic:N",
                title=None,
                sort="-x"
            ),
            tooltip=[
                alt.Tooltip(
                    "topic:N",
                    title="Topic"
                ),
                alt.Tooltip(
                    "score:Q",
                    title="Average Score",
                    format=".1f"
                )
            ]
        )
        .properties(
            height=max(
                180,
                len(topic_df) * 55
            )
        )
    )

    st.altair_chart(
        topic_chart,
        use_container_width=True
    )

    # =============================================
    # RECENT ANSWER EVALUATIONS
    # =============================================

    st.subheader("Recent Answer Evaluations")

    display_columns = [
        column
        for column in [
            "topic",
            "question",
            "score",
            "grade",
            "created_at"
        ]
        if column in history_df.columns
    ]

    display_df = history_df[
        display_columns
    ].copy()

    display_df = display_df.rename(
        columns={
            "topic": "Topic",
            "question": "Question",
            "score": "Score (%)",
            "grade": "Grade",
            "created_at": "Date"
        }
    )

    if "Date" in display_df.columns:

        display_df["Date"] = pd.to_datetime(
            display_df["Date"],
            errors="coerce"
        )

        display_df = display_df.sort_values(
            by="Date",
            ascending=False
        )

    st.dataframe(
        display_df.head(20),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Written-answer scores are automated "
        "estimates and should not be treated "
        "as verified academic grades."
    )


# =====================================================
# 4. MAIN LEARNING DASHBOARD
# =====================================================

def show_dashboard():
    """
    Display student learning analytics.

    Includes:
    - Quiz overview
    - Topic performance
    - Quiz score trends
    - Learning performance summary
    - Weak topics
    - Personalized study plan
    - Quiz history
    - Written-answer analytics
    """

    tracker = ProgressTracker()

    report = tracker.get_learning_report()

    overview = report["overview"]
    topic_performance = report["topic_performance"]
    study_plan = report["study_plan"]
    score_trend = report["score_trend"]
    recent_quizzes = report["recent_quizzes"]
    weak_topics = report["weak_topics"]

    # =============================================
    # DASHBOARD HEADER
    # =============================================

    st.title("Learning Analytics Dashboard")

    st.write(
        "Monitor your learning performance, "
        "identify weak topics, and follow "
        "personalized study recommendations."
    )

    st.divider()

    # =============================================
    # QUIZ PERFORMANCE METRICS
    # =============================================

    st.subheader("Quiz Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Quizzes",
            value=overview["total_quizzes"]
        )

    with col2:
        st.metric(
            label="Average Quiz Score",
            value=f'{overview["average_score"]:.1f}%'
        )

    with col3:
        st.metric(
            label="Questions Answered",
            value=overview["total_questions"]
        )

    with col4:
        st.metric(
            label="Topics Practiced",
            value=overview["total_topics"]
        )

    st.divider()

    # =============================================
    # TOPIC PERFORMANCE
    # =============================================

    st.subheader("Topic Performance")

    if topic_performance:

        topic_df = pd.DataFrame(
            topic_performance
        )

        chart_df = topic_df[
            ["topic", "score"]
        ].copy()

        chart_df = chart_df.sort_values(
            by="score",
            ascending=True
        )

        chart = (
            alt.Chart(chart_df)
            .mark_bar(
                cornerRadiusEnd=5,
                size=28
            )
            .encode(
                x=alt.X(
                    "score:Q",
                    title="Average Quiz Score (%)",
                    scale=alt.Scale(
                        domain=[0, 100]
                    )
                ),
                y=alt.Y(
                    "topic:N",
                    title=None,
                    sort="-x"
                ),
                tooltip=[
                    alt.Tooltip(
                        "topic:N",
                        title="Topic"
                    ),
                    alt.Tooltip(
                        "score:Q",
                        title="Score",
                        format=".1f"
                    )
                ]
            )
            .properties(
                height=max(
                    180,
                    len(chart_df) * 55
                )
            )
        )

        st.altair_chart(
            chart,
            use_container_width=True
        )

        st.dataframe(
            topic_df[
                [
                    "topic",
                    "score",
                    "performance_level",
                    "priority"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No topic performance data available yet. "
            "Complete a quiz to get started."
        )

    st.divider()

    # =============================================
    # QUIZ SCORE TREND
    # =============================================

    st.subheader("Quiz Score Trend")

    if score_trend:

        trend_df = pd.DataFrame(
            score_trend
        )

        trend_df["date"] = pd.to_datetime(
            trend_df["date"]
        )

        trend_df = trend_df.sort_values(
            by=["date", "quiz_id"]
        )

        trend_df = trend_df.set_index(
            "quiz_id"
        )

        st.line_chart(
            trend_df[["score"]],
            y="score",
            y_label="Quiz Score (%)"
        )

        st.caption(
            "Scores are displayed in the order "
            "quizzes were completed."
        )

    else:

        st.info(
            "No quiz score history available yet."
        )

    st.divider()

    # =============================================
    # LEARNING PERFORMANCE SUMMARY
    # =============================================

    st.subheader("Learning Performance Summary")

    strong_col, average_col, weak_col = (
        st.columns(3)
    )

    with strong_col:
        st.metric(
            "Strong Topics",
            overview["strong_topics"]
        )

    with average_col:
        st.metric(
            "Average Topics",
            overview["average_topics"]
        )

    with weak_col:
        st.metric(
            "Weak Topics",
            overview["weak_topics"]
        )

    st.divider()

    # =============================================
    # WEAK TOPICS
    # =============================================

    st.subheader("Topics Requiring Improvement")

    if weak_topics:

        for item in weak_topics:

            st.warning(
                f'{item["topic"]} — '
                f'{item["score"]:.1f}%'
            )

            st.write(
                item["recommendation"]
            )

    elif overview["total_topics"] > 0:

        st.success(
            "No weak topics identified from "
            "your recorded quiz results."
        )

    else:

        st.info(
            "Complete a quiz to identify "
            "topics requiring improvement."
        )

    st.divider()

    # =============================================
    # PERSONALIZED STUDY PLAN
    # =============================================

    st.subheader("Personalized Study Plan")

    if study_plan:

        for index, item in enumerate(
            study_plan,
            start=1
        ):

            with st.expander(
                f'{index}. {item["topic"]} '
                f'| {item["priority"]} Priority'
            ):

                st.write(
                    f'**Study Duration:** '
                    f'{item["duration_minutes"]} minutes'
                )

                st.write(
                    f'**Recommended Activity:** '
                    f'{item["activity"]}'
                )

                st.write(
                    f'**Recommendation:** '
                    f'{item["recommendation"]}'
                )

    else:

        st.info(
            "Complete quizzes to generate "
            "your personalized study plan."
        )

    st.divider()

    # =============================================
    # RECENT QUIZ HISTORY
    # =============================================

    st.subheader("Recent Quiz History")

    if recent_quizzes:

        history_df = pd.DataFrame(
            recent_quizzes
        )

        history_df = history_df[
            [
                "topic",
                "total_questions",
                "correct_answers",
                "score_percentage",
                "created_at"
            ]
        ]

        history_df = history_df.rename(
            columns={
                "topic": "Topic",
                "total_questions": "Total Questions",
                "correct_answers": "Correct Answers",
                "score_percentage": "Score (%)",
                "created_at": "Date"
            }
        )

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No completed quizzes found."
        )

    st.divider()

    # =============================================
    # WRITTEN ANSWER EVALUATION ANALYTICS
    # =============================================

    show_answer_evaluation_analytics()

    # =============================================
    # FOOTER
    # =============================================

    st.divider()

    st.caption(
        "AI-Powered Personalized Learning Assistant "
        "| Learning Analytics"
    )
