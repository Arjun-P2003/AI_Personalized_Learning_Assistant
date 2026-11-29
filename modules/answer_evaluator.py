
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class AnswerEvaluator:
    """
    Explainable, heuristic written-answer evaluator.

    Features:
    - Normalized keyword matching
    - TF-IDF text similarity
    - Recognized concept matching
    - Equivalent terminology recognition
    - Hyphen and punctuation normalization
    - Important phrase coverage
    - Basic contradiction detection
    - Answer completeness
    - Concept-focused weighted scoring
    - Detailed evaluation feedback

    This is not a fully semantic AI grading system.
    """

    def __init__(self):

        self.stop_words = set(
            """
            a an the is are was were be been being
            of to in on at for from by with and or
            but that this these those it its they
            their them which who what how when where
            why can could would should will may
            might must rather only every instead
            than as into also such some many often
            usually commonly
            """.split()
        )

        self.synonyms = {
            "computers": "computer",
            "machines": "computer",
            "systems": "system",
            "models": "model",
            "algorithms": "algorithm",
            "patterns": "pattern",
            "predictions": "predict",
            "prediction": "predict",
            "predicts": "predict",
            "predicting": "predict",
            "decisions": "decision",
            "examples": "example",
            "features": "feature",
            "datasets": "data",
            "dataset": "data",
            "networks": "network",
            "tasks": "task",
            "rules": "rule",
            "images": "image",
            "words": "word",
            "learning": "learn",
            "learns": "learn",
            "learned": "learn",
            "identifies": "identify",
            "identifying": "identify",
            "identified": "identify",
            "recognizes": "recognize",
            "recognizing": "recognize",
            "recognized": "recognize",
            "analyzes": "analyze",
            "analyzing": "analyze",
            "analysis": "analyze",
            "enables": "allow",
            "enabling": "allow",
            "allows": "allow",
            "allowing": "allow",
            "permits": "allow",
            "utilizes": "use",
            "utilizing": "use",
            "using": "use",
            "uses": "use",
            "used": "use",
            "information": "data",
            "explicitly": "explicit",
            "programmed": "program",
            "programming": "program",
            "automatic": "automate",
            "automatically": "automate",
            "artificially": "artificial",
            "ai": "artificial intelligence",
            "ml": "machine learning",
            "dl": "deep learning",
            "nlp": "natural language processing",
            "subset": "part",
            "subfield": "part",
            "branch": "part",
            "identification": "identify",
            "recognition": "recognize",
            "improves": "improve",
            "improving": "improve",
            "trained": "train",
            "training": "train",
            "makes": "make",
            "making": "make",
            "deciding": "decision",
            "decide": "decision"
        }

        self.concept_groups = {
            "machine learning": {
                "machine learning",
                "ml"
            },
            "artificial intelligence": {
                "artificial intelligence",
                "ai"
            },
            "deep learning": {
                "deep learning",
                "dl"
            },
            "natural language processing": {
                "natural language processing",
                "nlp"
            },
            "learning from data": {
                "learn from data",
                "learn patterns from data",
                "learning from data",
                "learning patterns from data",
                "learns from data",
                "learn using data",
                "learn through data",
                "trained on data",
                "training on data",
                "learn from examples",
                "learning from examples"
            },
            "pattern recognition": {
                "recognize patterns",
                "identify patterns",
                "find patterns",
                "learn patterns",
                "recognizing patterns",
                "discover patterns"
            },
            "explicit programming": {
                "explicitly programmed",
                "explicit programming",
                "programmed rules",
                "manually programmed",
                "programmed for every task",
                "programmed for each task",
                "predefined rules",
                "hard coded rules",
                "hard-coded rules"
            },
            "neural networks": {
                "neural network",
                "neural networks"
            },
            "labeled data": {
                "labeled data",
                "labelled data",
                "labeled examples",
                "labelled examples"
            },
            "unlabeled data": {
                "unlabeled data",
                "unlabelled data",
                "unlabeled examples",
                "unlabelled examples"
            },
            "prediction": {
                "make predictions",
                "making predictions",
                "predict outcomes",
                "predict results",
                "predict future",
                "predict values",
                "predictive models",
                "make a prediction",
                "make predictions and decisions"
            },
            "decision making": {
                "make decisions",
                "making decisions",
                "make predictions and decisions",
                "decision making",
                "decision-making",
                "make a decision",
                "makes decisions",
                "take decisions",
                "taking decisions"
            },
            "ai relationship": {
                "subset of artificial intelligence",
                "part of artificial intelligence",
                "branch of artificial intelligence",
                "subfield of artificial intelligence",
                "subset of ai",
                "part of ai",
                "branch of ai",
                "subfield of ai"
            }
        }

        self.important_terms = set(
            """
            artificial intelligence machine learn deep
            neural network data pattern predict
            classification regression supervised
            unsupervised reinforcement algorithm
            model train language processing
            recognition feature computer program part
            """.split()
        )

        self.example_terms = set(
            """
            spam fraud house price recommendation
            application common example detection
            """.split()
        )

    # ==================================================
    # 1. CLEAN TEXT
    # ==================================================

    def clean_text(self, text):

        if not isinstance(text, str):
            return ""

        text = text.lower().strip()
        text = text.replace("’", "'")

        return re.sub(
            r"\s+",
            " ",
            text
        )

    # ==================================================
    # 2. NORMALIZE CONCEPT TEXT
    # ==================================================

    def normalize_concept_text(self, text):
        """
        Normalize punctuation and grammatical
        variants for concept matching.

        Hyphenated expressions become
        space-separated expressions.

        Examples:
        decision-making -> decision making
        making decisions -> make decision
        """

        text = self.clean_text(text)

        text = re.sub(
            r"[-–—_/]",
            " ",
            text
        )

        words = re.findall(
            r"[a-z]+|\d+",
            text
        )

        normalized_words = []

        for word in words:

            normalized = self.synonyms.get(
                word,
                word
            )

            normalized_words.extend(
                normalized.split()
            )

        return " ".join(normalized_words)

    # ==================================================
    # 3. TOKEN NORMALIZATION
    # ==================================================

    def tokenize(self, text):

        words = re.findall(
            r"\b[a-z]+(?:'[a-z]+)?\b",
            self.clean_text(text)
        )

        tokens = []

        for word in words:

            if word in self.stop_words:
                continue

            normalized = self.synonyms.get(
                word,
                word
            )

            tokens.extend(
                normalized.split()
            )

        return tokens

    def extract_keywords(self, text):

        return set(
            self.tokenize(text)
        )

    # ==================================================
    # 4. CONCEPT EXTRACTION
    # ==================================================

    def extract_concepts(self, text):
        """
        Detect concepts using normalized
        equivalent phrases.

        Matching uses word boundaries to avoid
        accidental partial-word matches.
        """

        normalized_text = (
            self.normalize_concept_text(text)
        )

        found = set()

        if not normalized_text:
            return found

        for concept, variations in self.concept_groups.items():

            for variation in variations:

                normalized_variation = (
                    self.normalize_concept_text(
                        variation
                    )
                )

                if not normalized_variation:
                    continue

                pattern = (
                    rf"(?<!\w)"
                    rf"{re.escape(normalized_variation)}"
                    rf"(?!\w)"
                )

                if re.search(
                    pattern,
                    normalized_text
                ):

                    found.add(concept)
                    break

        return found

    # ==================================================
    # 5. TEXT SIMILARITY
    # ==================================================

    def calculate_similarity(
        self,
        student_answer,
        reference_answer
    ):

        student_text = " ".join(
            self.tokenize(student_answer)
        )

        reference_text = " ".join(
            self.tokenize(reference_answer)
        )

        if not student_text or not reference_text:
            return 0.0

        try:

            vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                sublinear_tf=True
            )

            vectors = vectorizer.fit_transform([
                student_text,
                reference_text
            ])

            similarity = cosine_similarity(
                vectors[0:1],
                vectors[1:2]
            )[0][0]

            return float(similarity)

        except ValueError:
            return 0.0

    # ==================================================
    # 6. KEYWORD COVERAGE
    # ==================================================

    def calculate_keyword_coverage(
        self,
        student_keywords,
        reference_keywords
    ):

        if not reference_keywords:
            return 0.0

        weights = {}

        for word in reference_keywords:

            if word in self.important_terms:

                weight = 1.5

            elif word in self.example_terms:

                weight = 0.5

            else:

                weight = 1.0

            weights[word] = weight

        total_weight = sum(
            weights.values()
        )

        matched_weight = sum(
            weight
            for word, weight in weights.items()
            if word in student_keywords
        )

        if total_weight == 0:
            return 0.0

        return matched_weight / total_weight

    # ==================================================
    # 7. CONCEPT COVERAGE
    # ==================================================

    def calculate_concept_coverage(
        self,
        student_answer,
        reference_answer
    ):

        student_concepts = self.extract_concepts(
            student_answer
        )

        reference_concepts = self.extract_concepts(
            reference_answer
        )

        if not reference_concepts:
            return None, [], []

        matched = sorted(
            student_concepts & reference_concepts
        )

        missing = sorted(
            reference_concepts - student_concepts
        )

        coverage = (
            len(matched) / len(reference_concepts)
        )

        return coverage, matched, missing

    # ==================================================
    # 8. IMPORTANT PHRASES
    # ==================================================

    def extract_important_phrases(self, text):

        tokens = self.tokenize(text)

        if len(tokens) < 2:
            return set()

        phrases = set()

        for first, second in zip(
            tokens,
            tokens[1:]
        ):

            if (
                first in self.important_terms
                or second in self.important_terms
            ):

                phrases.add(
                    f"{first} {second}"
                )

        return phrases

    def calculate_phrase_coverage(
        self,
        student_answer,
        reference_answer
    ):

        reference_phrases = (
            self.extract_important_phrases(
                reference_answer
            )
        )

        if not reference_phrases:
            return None

        student_phrases = (
            self.extract_important_phrases(
                student_answer
            )
        )

        matched = (
            reference_phrases & student_phrases
        )

        return (
            len(matched) / len(reference_phrases)
        )

    # ==================================================
    # 9. ANSWER COMPLETENESS
    # ==================================================

    def calculate_completeness(
        self,
        student_answer,
        reference_answer
    ):

        student_tokens = self.tokenize(
            student_answer
        )

        reference_tokens = self.tokenize(
            reference_answer
        )

        if not reference_tokens:
            return 0.0

        target_length = max(
            len(reference_tokens) * 0.55,
            1
        )

        return min(
            len(student_tokens) / target_length,
            1.0
        )

    # ==================================================
    # 10. NEGATION DETECTION
    # ==================================================

    def has_negation(self, text):

        text = self.clean_text(text)

        pattern = (
            r"\b(?:not|no|never|cannot|can't|"
            r"doesn't|don't|isn't|aren't|without)\b"
        )

        return bool(
            re.search(pattern, text)
        )

    # ==================================================
    # 11. CONTRADICTION DETECTION
    # ==================================================

    def detect_contradictions(
        self,
        student_answer,
        reference_answer
    ):

        student = self.clean_text(
            student_answer
        )

        reference = self.clean_text(
            reference_answer
        )

        contradictions = []

        reference_keywords = (
            self.extract_keywords(reference)
        )

        if not reference_keywords:
            return contradictions

        learning_pattern = (
            r"\b(?:cannot|can't|does not|doesn't|"
            r"do not|don't|never|not)\s+"
            r"(?:\w+\s+){0,2}?"
            r"(?:learn|learning)\b"
        )

        data_pattern = (
            r"\b(?:does not|doesn't|do not|don't|"
            r"never|cannot|can't)\s+"
            r"(?:\w+\s+){0,2}?"
            r"(?:use|uses|utilize|utilizes)\s+"
            r"data\b"
        )

        pattern_pattern = (
            r"\b(?:cannot|can't|does not|doesn't|"
            r"do not|don't|never)\s+"
            r"(?:\w+\s+){0,2}?"
            r"(?:learn|identify|recognize|find)\s+"
            r"patterns?\b"
        )

        checks = [
            (
                "learn",
                learning_pattern,
                "The answer appears to deny the "
                "learning ability described in "
                "the reference."
            ),
            (
                "data",
                data_pattern,
                "The answer appears to deny "
                "the use of data."
            ),
            (
                "pattern",
                pattern_pattern,
                "The answer appears to contradict "
                "the reference about recognizing "
                "or learning patterns."
            )
        ]

        for keyword, pattern, message in checks:

            if (
                keyword in reference_keywords
                and not re.search(pattern, reference)
                and re.search(pattern, student)
            ):

                contradictions.append(message)

        return list(
            dict.fromkeys(contradictions)
        )

    # ==================================================
    # 12. FEEDBACK GENERATION
    # ==================================================

    def generate_feedback(
        self,
        score,
        matched_keywords,
        missing_keywords,
        contradictions=None,
        missing_concepts=None
    ):

        contradictions = contradictions or []
        missing_concepts = missing_concepts or []

        if contradictions:

            grade = "Needs Improvement"

            feedback = (
                "Your answer may contradict the "
                "reference. Review the statements "
                "listed below."
            )

        elif score >= 80:

            grade = "Excellent"

            feedback = (
                "Excellent answer! You covered "
                "the recognized key concepts clearly."
            )

        elif score >= 60:

            grade = "Good"

            feedback = (
                "Good answer! You covered several "
                "key ideas, but some explanation "
                "may be missing."
            )

        elif score >= 40:

            grade = "Average"

            feedback = (
                "Your answer includes some relevant "
                "information, but it needs more "
                "explanation of the main concepts."
            )

        else:

            grade = "Needs Improvement"

            feedback = (
                "Your answer has limited evidence "
                "of the main concepts in the "
                "reference. Review the material "
                "and try again."
            )

        if contradictions:

            feedback += (
                "\n\nPossible contradictions: "
                + "; ".join(contradictions)
            )

        if missing_concepts:

            feedback += (
                "\n\nConcepts to review: "
                + ", ".join(missing_concepts[:5])
                + "."
            )

        elif (
            score < 80
            and missing_keywords
            and not contradictions
        ):

            relevant = [
                word
                for word in missing_keywords
                if (
                    word in self.important_terms
                    and word not in self.example_terms
                )
            ]

            if relevant:

                feedback += (
                    "\n\nAdditional terms to consider: "
                    + ", ".join(relevant[:5])
                    + "."
                )

        return grade, feedback

    # ==================================================
    # 13. MAIN EVALUATION
    # ==================================================

    def evaluate_answer(
        self,
        student_answer,
        reference_answer
    ):

        student_answer = self.clean_text(
            student_answer
        )

        reference_answer = self.clean_text(
            reference_answer
        )

        empty_result = {
            "success": False,
            "score": 0.0,
            "grade": "N/A",
            "feedback": "",
            "matched_keywords": [],
            "missing_keywords": [],
            "matched_concepts": [],
            "missing_concepts": [],
            "contradictions": [],
            "similarity_score": 0.0,
            "keyword_coverage": 0.0,
            "concept_coverage": 0.0,
            "completeness": 0.0
        }

        if not reference_answer:

            return {
                **empty_result,
                "feedback": (
                    "A reference answer is required."
                )
            }

        if not student_answer:

            return {
                **empty_result,
                "feedback": (
                    "Please provide your answer."
                )
            }

        similarity = self.calculate_similarity(
            student_answer,
            reference_answer
        )

        student_keywords = self.extract_keywords(
            student_answer
        )

        reference_keywords = self.extract_keywords(
            reference_answer
        )

        matched_keywords = sorted(
            student_keywords & reference_keywords
        )

        missing_keywords = sorted(
            reference_keywords - student_keywords
        )

        keyword_coverage = (
            self.calculate_keyword_coverage(
                student_keywords,
                reference_keywords
            )
        )

        (
            concept_coverage,
            matched_concepts,
            missing_concepts
        ) = self.calculate_concept_coverage(
            student_answer,
            reference_answer
        )

        phrase_coverage = (
            self.calculate_phrase_coverage(
                student_answer,
                reference_answer
            )
        )

        completeness = self.calculate_completeness(
            student_answer,
            reference_answer
        )

        contradictions = self.detect_contradictions(
            student_answer,
            reference_answer
        )

        # Concept-focused scoring.
        #
        # Concepts:     55%
        # Keywords:     20%
        # Similarity:   15%
        # Completeness:  5%
        # Phrases:       5%

        if concept_coverage is not None:

            components = [
                (concept_coverage, 0.55),
                (keyword_coverage, 0.20),
                (similarity, 0.15),
                (completeness, 0.05)
            ]

            if phrase_coverage is not None:

                components.append(
                    (phrase_coverage, 0.05)
                )

            else:

                components.append(
                    (keyword_coverage, 0.05)
                )

        else:

            components = [
                (keyword_coverage, 0.45),
                (similarity, 0.35),
                (completeness, 0.15)
            ]

            components.append(
                (
                    phrase_coverage
                    if phrase_coverage is not None
                    else keyword_coverage,
                    0.05
                )
            )

        total_weight = sum(
            weight
            for _, weight in components
        )

        weighted_score = sum(
            value * weight
            for value, weight in components
        )

        score = (
            100 * weighted_score / total_weight
        )

        if contradictions:
            score = min(score, 25.0)

        score = round(
            min(max(score, 0.0), 100.0),
            2
        )

        grade, feedback = self.generate_feedback(
            score,
            matched_keywords,
            missing_keywords,
            contradictions,
            missing_concepts
        )

        return {
            "success": True,
            "score": score,
            "grade": grade,
            "feedback": feedback,
            "matched_keywords": matched_keywords,
            "missing_keywords": missing_keywords,
            "matched_concepts": matched_concepts,
            "missing_concepts": missing_concepts,
            "contradictions": contradictions,
            "similarity_score": round(
                similarity * 100,
                2
            ),
            "keyword_coverage": round(
                keyword_coverage * 100,
                2
            ),
            "concept_coverage": round(
                (concept_coverage or 0.0) * 100,
                2
            ),
            "completeness": round(
                completeness * 100,
                2
            )
        }

    # ==================================================
    # 14. MULTIPLE ANSWER EVALUATION
    # ==================================================

    def evaluate_multiple_answers(
        self,
        answer_pairs
    ):

        results = []

        for index, pair in enumerate(
            answer_pairs,
            start=1
        ):

            result = self.evaluate_answer(
                pair.get(
                    "student_answer",
                    ""
                ),
                pair.get(
                    "reference_answer",
                    ""
                )
            )

            result["question_number"] = index

            results.append(result)

        valid_scores = [
            result["score"]
            for result in results
            if result["success"]
        ]

        average_score = (
            round(
                sum(valid_scores) / len(valid_scores),
                2
            )
            if valid_scores
            else 0.0
        )

        return {
            "total_answers": len(results),
            "average_score": average_score,
            "results": results
        }
