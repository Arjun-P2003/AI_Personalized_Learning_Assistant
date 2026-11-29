
from database.database import (
    get_quiz_history,
    get_answer_history,
    get_topic_scores,
    get_answer_topic_scores,
    get_learning_statistics
)

from modules.learning_recommender import LearningRecommender


class ProgressTracker:
    """
    Track student progress using quiz results
    and written-answer evaluations.
    """

    def __init__(self):
        self.recommender = LearningRecommender()

    # ==================================================
    # 1. TOPIC VALIDATION
    # ==================================================

    @staticmethod
    def is_valid_topic(topic):
        """
        Exclude PDF filenames and empty topic names
        from topic-based learning analytics.
        """

        if not isinstance(topic, str):
            return False

        topic = topic.strip()

        if not topic:
            return False

        if topic.lower().endswith(".pdf"):
            return False

        return True

    def filter_topic_scores(self, scores):
        """
        Remove document filenames from topic-score
        dictionaries while preserving valid topics.
        """

        if not isinstance(scores, dict):
            return scores

        return {
            topic: score
            for topic, score in scores.items()
            if self.is_valid_topic(topic)
        }

    def get_valid_quiz_scores(self):
        return self.filter_topic_scores(
            get_topic_scores()
        )

    def get_valid_answer_scores(self):
        return self.filter_topic_scores(
            get_answer_topic_scores()
        )

    # ==================================================
    # 2. OVERVIEW
    # ==================================================

    def get_overview(self):
        """
        Preserve quiz-only dashboard statistics.

        Exclude PDF filenames from topic counts,
        but retain historical quiz totals.
        """

        statistics = get_learning_statistics()
        quiz_scores = self.get_valid_quiz_scores()

        performance = (
            self.recommender.get_overall_performance(
                quiz_scores
            )
        )

        return {
            "total_quizzes": statistics["total_quizzes"],
            "total_questions": statistics["total_questions"],
            "correct_answers": statistics["correct_answers"],
            "average_score": statistics["average_score"],
            "total_topics": performance["total_topics"],
            "weak_topics": performance["weak_topics"],
            "average_topics": performance["average_topics"],
            "strong_topics": performance["strong_topics"]
        }

    # ==================================================
    # 3. COMBINED TOPIC SCORES
    # ==================================================

    def get_combined_topic_scores(self):
        """
        Combine quiz and written-answer performance
        using only valid learning topics.
        """

        quiz_scores = self.get_valid_quiz_scores()
        answer_scores = self.get_valid_answer_scores()

        return self.recommender.combine_topic_scores(
            quiz_scores,
            answer_scores
        )

    # ==================================================
    # 4. COMBINED TOPIC PERFORMANCE
    # ==================================================

    def get_topic_performance(self):
        """
        Return combined performance by topic.

        Used by the Study Recommendations page.
        """

        quiz_scores = self.get_valid_quiz_scores()
        answer_scores = self.get_valid_answer_scores()

        combined_scores = (
            self.recommender.combine_topic_scores(
                quiz_scores,
                answer_scores
            )
        )

        return self.recommender.analyze_performance(
            combined_scores,
            quiz_scores,
            answer_scores
        )

    # ==================================================
    # 5. WEAK TOPICS
    # ==================================================

    def get_weak_topics(self):
        """
        Identify weak topics using combined scores.
        """

        quiz_scores = self.get_valid_quiz_scores()
        answer_scores = self.get_valid_answer_scores()

        combined_scores = (
            self.recommender.combine_topic_scores(
                quiz_scores,
                answer_scores
            )
        )

        return self.recommender.get_weak_topics(
            combined_scores,
            quiz_scores,
            answer_scores
        )

    # ==================================================
    # 6. PERSONALIZED STUDY PLAN
    # ==================================================

    def get_study_plan(self):
        """
        Generate a combined-performance study plan
        without treating PDF filenames as topics.
        """

        quiz_scores = self.get_valid_quiz_scores()
        answer_scores = self.get_valid_answer_scores()

        combined_scores = (
            self.recommender.combine_topic_scores(
                quiz_scores,
                answer_scores
            )
        )

        return self.recommender.generate_study_plan(
            combined_scores,
            quiz_scores,
            answer_scores
        )

    # ==================================================
    # 7. RECENT QUIZZES
    # ==================================================

    def get_recent_quizzes(self, limit=10):
        """
        Preserve original quiz history, including
        records previously saved using PDF filenames.
        """

        return get_quiz_history(
            limit=limit
        )

    # ==================================================
    # 8. RECENT WRITTEN ANSWERS
    # ==================================================

    def get_recent_answers(self, limit=10):
        return get_answer_history(
            limit=limit
        )

    # ==================================================
    # 9. QUIZ SCORE TREND
    # ==================================================

    def get_score_trend(self, limit=20):
        """
        Preserve complete quiz history for score trends.
        """

        history = get_quiz_history(
            limit=limit
        )

        history.reverse()

        return [
            {
                "quiz_id": item["id"],
                "topic": item["topic"],
                "score": item["score_percentage"],
                "date": item["created_at"]
            }
            for item in history
        ]

    # ==================================================
    # 10. COMPLETE LEARNING REPORT
    # ==================================================

    def get_learning_report(self):
        """
        Generate the dashboard report.

        Quiz analytics remain quiz-only.
        The study plan uses combined scores.

        PDF filenames are excluded from topic-based
        analytics but retained in historical records.
        """

        quiz_scores = self.get_valid_quiz_scores()

        return {
            "overview": self.get_overview(),

            "topic_performance": (
                self.recommender.analyze_performance(
                    quiz_scores
                )
            ),

            "weak_topics": (
                self.recommender.get_weak_topics(
                    quiz_scores
                )
            ),

            "study_plan": self.get_study_plan(),

            "score_trend": self.get_score_trend(),

            "recent_quizzes": (
                self.get_recent_quizzes()
            ),

            "recent_answers": (
                self.get_recent_answers()
            ),

            "combined_topic_performance": (
                self.get_topic_performance()
            )
        }
