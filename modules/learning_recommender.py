
import math
import re


class LearningRecommender:
    """
    Generate personalized study recommendations using
    quiz and written-answer performance.

    Recommendations consider:
    - Topic-specific concepts
    - Overall performance
    - Missing assessment types
    - Quiz versus written-answer performance
    - Study priority and duration
    """

    def __init__(self):

        self.weak_threshold = 50
        self.average_threshold = 75

        self.quiz_weight = 0.60
        self.answer_weight = 0.40

        self.score_difference_threshold = 5

        self.topic_guidance = {
            "artificial intelligence": {
                "concepts": (
                    "intelligent agents, search algorithms, "
                    "reasoning, knowledge representation, "
                    "and real-world AI applications"
                ),
                "basic": (
                    "Explain what AI is, identify three "
                    "applications, and distinguish AI "
                    "systems from ordinary rule-based programs"
                ),
                "intermediate": (
                    "Compare AI techniques and explain "
                    "how intelligent systems make decisions"
                ),
                "advanced": (
                    "Analyze an AI application and explain "
                    "its inputs, decision process, and limitations"
                ),
            },
            "machine learning": {
                "concepts": (
                    "supervised learning, unsupervised learning, "
                    "training data, model evaluation, "
                    "overfitting, and prediction"
                ),
                "basic": (
                    "Define machine learning and explain "
                    "training data, features, and predictions"
                ),
                "intermediate": (
                    "Compare supervised and unsupervised "
                    "learning and solve classification "
                    "and regression practice questions"
                ),
                "advanced": (
                    "Explain model evaluation, overfitting, "
                    "and how to improve a trained model"
                ),
            },
            "deep learning": {
                "concepts": (
                    "neural networks, layers, activation "
                    "functions, backpropagation, CNNs, "
                    "and deep learning applications"
                ),
                "basic": (
                    "Explain neural networks and identify "
                    "the roles of input, hidden, and output layers"
                ),
                "intermediate": (
                    "Describe how a neural network learns "
                    "and compare deep learning with "
                    "traditional machine learning"
                ),
                "advanced": (
                    "Analyze CNN applications and explain "
                    "training challenges such as overfitting"
                ),
            },
        }

    # ==================================================
    # 1. VALIDATE SCORE
    # ==================================================

    def validate_score(self, score):
        """
        Return a valid percentage between 0 and 100.

        Invalid, non-numeric, infinite, and NaN values
        are rejected.
        """

        if isinstance(score, bool):
            return None

        try:
            score = float(score)
        except (TypeError, ValueError, OverflowError):
            return None

        if not math.isfinite(score):
            return None

        if not 0 <= score <= 100:
            return None

        return score

    # ==================================================
    # 2. TOPIC GUIDANCE
    # ==================================================

    def normalize_topic(self, topic):

        return re.sub(
            r"\s+",
            " ",
            str(topic).strip().lower()
        )

    def get_topic_guidance(self, topic):
        """
        Select topic-specific learning guidance.

        Exact topics take precedence over combined
        topic matching.

        Unknown topics receive generic guidance.
        """

        normalized = self.normalize_topic(topic)

        if normalized in self.topic_guidance:
            return self.topic_guidance[normalized]

        ai_terms = bool(
            "artificial intelligence" in normalized
            or re.search(r"\bai\b", normalized)
        )

        ml_terms = bool(
            "machine learning" in normalized
            or re.search(r"\bml\b", normalized)
        )

        dl_terms = bool(
            "deep learning" in normalized
            or re.search(r"\bdl\b", normalized)
        )

        # ----------------------------------------------
        # AI + ML + DL
        # ----------------------------------------------

        if ai_terms and ml_terms and dl_terms:

            return {
                "concepts": (
                    "the relationship between artificial "
                    "intelligence, machine learning, and "
                    "deep learning, their differences, "
                    "and practical applications"
                ),
                "basic": (
                    "Define AI, ML, and DL and explain "
                    "how they are related"
                ),
                "intermediate": (
                    "Create a comparison table showing "
                    "the differences between AI, ML, and DL"
                ),
                "advanced": (
                    "Analyze real-world applications and "
                    "identify whether they use AI, "
                    "traditional ML, or deep learning"
                ),
            }

        # ----------------------------------------------
        # AI + ML
        # ----------------------------------------------

        if ai_terms and ml_terms:

            return {
                "concepts": (
                    "the relationship between AI and ML, "
                    "their differences, learning from data, "
                    "and practical applications"
                ),
                "basic": (
                    "Define AI and ML separately and "
                    "explain how machine learning fits within AI"
                ),
                "intermediate": (
                    "Compare AI and ML using a table "
                    "covering definitions, methods, and examples"
                ),
                "advanced": (
                    "Analyze real-world systems and identify "
                    "which parts use AI and which use ML"
                ),
            }

        # ----------------------------------------------
        # ML + DL
        # ----------------------------------------------

        if ml_terms and dl_terms:

            return {
                "concepts": (
                    "the relationship between machine learning "
                    "and deep learning, neural networks, "
                    "training requirements, and applications"
                ),
                "basic": (
                    "Define machine learning and deep learning "
                    "and explain their relationship"
                ),
                "intermediate": (
                    "Compare traditional ML algorithms "
                    "with deep neural networks"
                ),
                "advanced": (
                    "Evaluate when a deep learning model "
                    "is preferable to a traditional ML model"
                ),
            }

        # ----------------------------------------------
        # AI + DL
        # ----------------------------------------------

        if ai_terms and dl_terms:

            return {
                "concepts": (
                    "the relationship between artificial "
                    "intelligence and deep learning, "
                    "neural networks, and applications"
                ),
                "basic": (
                    "Explain how deep learning fits "
                    "within artificial intelligence"
                ),
                "intermediate": (
                    "Compare AI approaches that use "
                    "deep learning with those that do not"
                ),
                "advanced": (
                    "Analyze an AI application and assess "
                    "whether deep learning is appropriate"
                ),
            }

        if dl_terms:
            return self.topic_guidance["deep learning"]

        if ml_terms:
            return self.topic_guidance["machine learning"]

        if ai_terms:
            return self.topic_guidance["artificial intelligence"]

        return {
            "concepts": (
                "core definitions, important principles, "
                "worked examples, and practical applications"
            ),
            "basic": (
                f"Write a short definition of {topic}, "
                "list its main concepts, and explain "
                "one simple example"
            ),
            "intermediate": (
                f"Explain the important concepts of {topic} "
                "and answer application-based questions"
            ),
            "advanced": (
                f"Apply your understanding of {topic} "
                "to a challenging example or case study"
            ),
        }

    # ==================================================
    # 3. COMBINE ASSESSMENT SCORES
    # ==================================================

    def combine_topic_scores(
        self,
        quiz_scores,
        answer_scores=None
    ):
        """
        Combine available assessment scores.

        When both scores exist:
            60% quiz + 40% written answer

        When only one score exists:
            Use the available score without
            inventing a missing score.
        """

        quiz_scores = (
            quiz_scores
            if isinstance(quiz_scores, dict)
            else {}
        )

        answer_scores = (
            answer_scores
            if isinstance(answer_scores, dict)
            else {}
        )

        combined = {}

        all_topics = (
            set(quiz_scores)
            | set(answer_scores)
        )

        for topic in sorted(all_topics):

            quiz_score = self.validate_score(
                quiz_scores.get(topic)
            )

            answer_score = self.validate_score(
                answer_scores.get(topic)
            )

            if (
                quiz_score is not None
                and answer_score is not None
            ):

                score = (
                    quiz_score * self.quiz_weight
                    + answer_score * self.answer_weight
                )

            elif quiz_score is not None:

                score = quiz_score

            elif answer_score is not None:

                score = answer_score

            else:
                continue

            combined[topic] = round(
                score,
                2
            )

        return combined

    # ==================================================
    # 4. DETERMINE PRACTICE FOCUS
    # ==================================================

    def get_practice_focus(
        self,
        quiz_score,
        answer_score
    ):
        """
        Recommend the most useful next assessment.

        Missing assessments are prioritized first.

        When both assessments exist, focus on
        the weaker area.
        """

        quiz_score = self.validate_score(
            quiz_score
        )

        answer_score = self.validate_score(
            answer_score
        )

        # ----------------------------------------------
        # NO ASSESSMENTS
        # ----------------------------------------------

        if (
            quiz_score is None
            and answer_score is None
        ):
            return "Balanced Practice"

        # ----------------------------------------------
        # QUIZ MISSING
        # ----------------------------------------------

        if quiz_score is None:

            return "Quiz Practice"

        # ----------------------------------------------
        # WRITTEN ANSWER MISSING
        # ----------------------------------------------

        if answer_score is None:

            return "Written Answer Practice"

        # ----------------------------------------------
        # BOTH ASSESSMENTS AVAILABLE
        # ----------------------------------------------

        if (
            quiz_score
            < answer_score - self.score_difference_threshold
        ):

            return "Quiz Practice"

        if (
            answer_score
            < quiz_score - self.score_difference_threshold
        ):

            return "Written Answer Practice"

        return "Balanced Practice"

    # ==================================================
    # 5. GENERATE RECOMMENDATION
    # ==================================================

    def build_recommendation(
        self,
        topic,
        level,
        focus,
        quiz_score,
        answer_score
    ):

        guidance = self.get_topic_guidance(
            topic
        )

        if level == "Weak":

            recommendation = (
                f"Start by strengthening the fundamentals "
                f"of {topic}. Review {guidance['concepts']}. "
                f"Practice task: {guidance['basic']}."
            )

        elif level == "Average":

            recommendation = (
                f"Build a stronger understanding of {topic}. "
                f"Focus on {guidance['concepts']}. "
                f"Practice task: {guidance['intermediate']}."
            )

        else:

            recommendation = (
                f"You have demonstrated strong performance "
                f"in {topic} based on the available results. "
                f"Continue revision and explore advanced "
                f"applications. "
                f"Practice task: {guidance['advanced']}."
            )

        # ----------------------------------------------
        # QUIZ HAS NOT BEEN ATTEMPTED
        # ----------------------------------------------

        if (
            quiz_score is None
            and answer_score is not None
        ):

            recommendation += (
                " No quiz result is available for this "
                "topic. Complete a short multiple-choice "
                "quiz to assess concept recognition "
                "and identify knowledge gaps."
            )

        # ----------------------------------------------
        # WRITTEN ANSWER HAS NOT BEEN ATTEMPTED
        # ----------------------------------------------

        elif (
            answer_score is None
            and quiz_score is not None
        ):

            recommendation += (
                " No written-answer evaluation is "
                "available for this topic. Explain "
                "the concepts in your own words and "
                "evaluate your explanation against "
                "a reference answer."
            )

        # ----------------------------------------------
        # BOTH ASSESSMENTS AVAILABLE
        # ----------------------------------------------

        elif (
            quiz_score is not None
            and answer_score is not None
        ):

            if focus == "Quiz Practice":

                recommendation += (
                    " Your quiz score is lower than your "
                    "written-answer score. Attempt another "
                    "quiz, review incorrect answers, and "
                    "revise the corresponding concepts."
                )

            elif focus == "Written Answer Practice":

                recommendation += (
                    " Your written-answer score is lower "
                    "than your quiz score. Write structured "
                    "explanations with definitions, key "
                    "points, and examples. Compare your "
                    "answers with the reference material."
                )

            else:

                recommendation += (
                    " Your quiz and written-answer scores "
                    "are relatively close. Continue both "
                    "multiple-choice practice and written "
                    "explanations to strengthen retention."
                )

        else:

            recommendation += (
                " Complete both a short quiz and a "
                "written-answer evaluation to establish "
                "your learning baseline."
            )

        return recommendation

    # ==================================================
    # 6. ANALYZE PERFORMANCE
    # ==================================================

    def analyze_performance(
        self,
        topic_scores,
        quiz_scores=None,
        answer_scores=None
    ):

        if not isinstance(topic_scores, dict):
            return []

        quiz_scores = (
            quiz_scores
            if isinstance(quiz_scores, dict)
            else {}
        )

        answer_scores = (
            answer_scores
            if isinstance(answer_scores, dict)
            else {}
        )

        analysis = []

        for topic, raw_score in topic_scores.items():

            score = self.validate_score(
                raw_score
            )

            if score is None:
                continue

            quiz_score = self.validate_score(
                quiz_scores.get(topic)
            )

            answer_score = self.validate_score(
                answer_scores.get(topic)
            )

            # ------------------------------------------
            # PERFORMANCE LEVEL
            # ------------------------------------------

            if score < self.weak_threshold:

                level = "Weak"
                priority = "High"

            elif score < self.average_threshold:

                level = "Average"
                priority = "Medium"

            else:

                level = "Strong"
                priority = "Low"

            # ------------------------------------------
            # ASSESSMENT AVAILABILITY
            # ------------------------------------------

            has_quiz = (
                quiz_score is not None
            )

            has_written_answer = (
                answer_score is not None
            )

            assessment_complete = (
                has_quiz and has_written_answer
            )

            # ------------------------------------------
            # PRACTICE FOCUS
            # ------------------------------------------

            focus = self.get_practice_focus(
                quiz_score,
                answer_score
            )

            # ------------------------------------------
            # RECOMMENDATION
            # ------------------------------------------

            recommendation = self.build_recommendation(
                topic,
                level,
                focus,
                quiz_score,
                answer_score
            )

            analysis.append({
                "topic": topic,
                "score": round(score, 2),
                "performance_level": level,
                "priority": priority,
                "recommendation": recommendation,
                "quiz_score": (
                    round(quiz_score, 2)
                    if quiz_score is not None
                    else None
                ),
                "answer_score": (
                    round(answer_score, 2)
                    if answer_score is not None
                    else None
                ),
                "practice_focus": focus,
                "has_quiz": has_quiz,
                "has_written_answer": has_written_answer,
                "assessment_complete": assessment_complete
            })

        # ----------------------------------------------
        # SORT BY PERFORMANCE AND ASSESSMENT STATUS
        # ----------------------------------------------

        priority_order = {
            "High": 0,
            "Medium": 1,
            "Low": 2
        }

        analysis.sort(
            key=lambda item: (
                priority_order.get(
                    item["priority"],
                    3
                ),
                item["assessment_complete"],
                item["score"],
                item["topic"].casefold()
            )
        )

        return analysis

    # ==================================================
    # 7. GET WEAK TOPICS
    # ==================================================

    def get_weak_topics(
        self,
        topic_scores,
        quiz_scores=None,
        answer_scores=None
    ):

        analysis = self.analyze_performance(
            topic_scores,
            quiz_scores,
            answer_scores
        )

        return [
            item
            for item in analysis
            if item["performance_level"] == "Weak"
        ]

    # ==================================================
    # 8. GENERATE STUDY PLAN
    # ==================================================

    def generate_study_plan(
        self,
        topic_scores,
        quiz_scores=None,
        answer_scores=None
    ):

        analysis = self.analyze_performance(
            topic_scores,
            quiz_scores,
            answer_scores
        )

        study_plan = []

        for item in analysis:

            priority = item["priority"]
            focus = item["practice_focus"]
            topic = item["topic"]

            guidance = self.get_topic_guidance(
                topic
            )

            # ------------------------------------------
            # BASE STUDY DURATION
            # ------------------------------------------

            if priority == "High":

                duration = 60
                activity = guidance["basic"]

            elif priority == "Medium":

                duration = 40
                activity = guidance["intermediate"]

            else:

                duration = 20
                activity = guidance["advanced"]

            # ------------------------------------------
            # MISSING ASSESSMENT PRACTICE
            # ------------------------------------------

            if not item["has_quiz"]:

                activity += (
                    ". Complete a short multiple-choice "
                    "quiz to check concept understanding"
                )

            elif not item["has_written_answer"]:

                activity += (
                    ". Write an explanation in your own "
                    "words and evaluate it using the "
                    "Answer Evaluator"
                )

            # ------------------------------------------
            # BOTH ASSESSMENTS AVAILABLE
            # ------------------------------------------

            elif focus == "Written Answer Practice":

                activity += (
                    ". Write a structured explanation "
                    "and review missing concepts"
                )

            elif focus == "Quiz Practice":

                activity += (
                    ". Attempt multiple-choice questions "
                    "and review incorrect answers"
                )

            else:

                activity += (
                    ". Complete a short quiz and write "
                    "a brief explanation"
                )

            # ------------------------------------------
            # SAVE STUDY PLAN ITEM
            # ------------------------------------------

            study_plan.append({
                "topic": topic,
                "priority": priority,
                "duration_minutes": duration,
                "activity": activity,
                "recommendation": item["recommendation"],
                "score": item["score"],
                "quiz_score": item["quiz_score"],
                "answer_score": item["answer_score"],
                "practice_focus": focus,
                "assessment_complete": (
                    item["assessment_complete"]
                )
            })

        return study_plan

    # ==================================================
    # 9. OVERALL PERFORMANCE
    # ==================================================

    def get_overall_performance(
        self,
        topic_scores
    ):

        analysis = self.analyze_performance(
            topic_scores
        )

        if not analysis:

            return {
                "average_score": 0.0,
                "total_topics": 0,
                "weak_topics": 0,
                "average_topics": 0,
                "strong_topics": 0
            }

        average_score = sum(
            item["score"]
            for item in analysis
        ) / len(analysis)

        return {
            "average_score": round(
                average_score,
                2
            ),
            "total_topics": len(analysis),
            "weak_topics": sum(
                item["performance_level"] == "Weak"
                for item in analysis
            ),
            "average_topics": sum(
                item["performance_level"] == "Average"
                for item in analysis
            ),
            "strong_topics": sum(
                item["performance_level"] == "Strong"
                for item in analysis
            )
        }
