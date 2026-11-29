
import sqlite3
from pathlib import Path
from datetime import datetime


# =========================================================
# DATABASE CONFIGURATION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "learning_assistant.db"


# =========================================================
# DATABASE CONNECTION
# =========================================================

def get_connection():
    """
    Create and return a SQLite database connection.
    """
    return sqlite3.connect(DATABASE_PATH)


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

def create_tables():
    """
    Create required database tables if they do not exist.
    """

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                total_questions INTEGER NOT NULL,
                correct_answers INTEGER NOT NULL,
                score_percentage REAL NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS answer_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                question TEXT NOT NULL,
                student_answer TEXT NOT NULL,
                reference_answer TEXT NOT NULL,
                score REAL NOT NULL,
                grade TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    return True


# =========================================================
# SAVE QUIZ RESULT
# =========================================================

def save_quiz_result(
    topic,
    total_questions,
    correct_answers,
    score_percentage
):
    """
    Save a completed quiz result.
    """

    create_tables()

    timestamp = datetime.now().isoformat(
        timespec="seconds"
    )

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO quiz_results (
                topic,
                total_questions,
                correct_answers,
                score_percentage,
                created_at
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            topic,
            total_questions,
            correct_answers,
            score_percentage,
            timestamp
        ))

        connection.commit()

        return cursor.lastrowid


# =========================================================
# SAVE ANSWER EVALUATION RESULT
# =========================================================

def save_answer_result(
    topic,
    question,
    student_answer,
    reference_answer,
    score,
    grade
):
    """
    Save a written-answer evaluation.
    """

    create_tables()

    timestamp = datetime.now().isoformat(
        timespec="seconds"
    )

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO answer_results (
                topic,
                question,
                student_answer,
                reference_answer,
                score,
                grade,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            topic,
            question,
            student_answer,
            reference_answer,
            score,
            grade,
            timestamp
        ))

        connection.commit()

        return cursor.lastrowid


# =========================================================
# GET QUIZ HISTORY
# =========================================================

def get_quiz_history(limit=50):
    """
    Retrieve recently completed quizzes.
    """

    create_tables()

    with get_connection() as connection:

        connection.row_factory = sqlite3.Row
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM quiz_results
            ORDER BY id DESC
            LIMIT ?
        """, (
            max(0, int(limit)),
        ))

        return [
            dict(row)
            for row in cursor.fetchall()
        ]


# =========================================================
# GET ANSWER EVALUATION HISTORY
# =========================================================

def get_answer_history(limit=50):
    """
    Retrieve recent written-answer evaluations.
    """

    create_tables()

    with get_connection() as connection:

        connection.row_factory = sqlite3.Row
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM answer_results
            ORDER BY id DESC
            LIMIT ?
        """, (
            max(0, int(limit)),
        ))

        return [
            dict(row)
            for row in cursor.fetchall()
        ]


# =========================================================
# GET QUIZ TOPIC SCORES
# =========================================================

def get_topic_scores():
    """
    Calculate average quiz scores by topic.
    """

    create_tables()

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                topic,
                ROUND(AVG(score_percentage), 2)
            FROM quiz_results
            GROUP BY topic
        """)

        return {
            topic: score
            for topic, score in cursor.fetchall()
        }


# =========================================================
# GET WRITTEN ANSWER TOPIC SCORES
# =========================================================

def get_answer_topic_scores():
    """
    Calculate average written-answer scores by topic.

    Example:
    {
        "Machine Learning": 58.91,
        "Python": 82.5
    }
    """

    create_tables()

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                topic,
                ROUND(AVG(score), 2)
            FROM answer_results
            GROUP BY topic
        """)

        return {
            topic: score
            for topic, score in cursor.fetchall()
        }


# =========================================================
# GET LEARNING STATISTICS
# =========================================================

def get_learning_statistics():
    """
    Calculate overall quiz statistics.
    """

    create_tables()

    with get_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(total_questions), 0),
                COALESCE(SUM(correct_answers), 0),
                COALESCE(AVG(score_percentage), 0)
            FROM quiz_results
        """)

        row = cursor.fetchone()

        return {
            "total_quizzes": row[0],
            "total_questions": row[1],
            "correct_answers": row[2],
            "average_score": round(row[3], 2)
        }


# =========================================================
# CLEAR QUIZ HISTORY
# =========================================================

def clear_quiz_history():
    """
    Delete saved quiz results only.

    Written-answer history is not affected.
    """

    create_tables()

    with get_connection() as connection:

        connection.execute("""
            DELETE FROM quiz_results
        """)

        connection.commit()

    return True
