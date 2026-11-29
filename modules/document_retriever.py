
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:
    """
    Document-grounded passage retriever.

    Features:
    - TF-IDF and cosine similarity
    - Question-aware topic extraction
    - Direct definition prioritization
    - Explanation-aware ranking
    - Practice-question filtering
    - Standalone question detection
    - Duplicate passage reduction
    - PDF page and chunk references

    No external AI API is required.
    """

    def __init__(self):

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )

        self.chunks = []
        self.chunk_vectors = None
        self.is_ready = False

        self.question_words = {
            "what", "which", "who", "when",
            "where", "why", "how",
            "explain", "describe", "define",
            "definition", "discuss", "briefly",
            "detail", "detailed", "compare",
            "comparison", "difference",
            "differences", "between",
            "give", "write", "about",
            "tell", "show", "list",
            "examples", "example",
            "with", "the", "and",
            "are", "is", "was", "were",
            "does", "do", "of", "in",
            "on", "for", "to", "a", "an",
            "its", "their", "me", "please"
        }

        self.question_heading_pattern = re.compile(
            r"\b(?:suggested\s+practice\s+questions|"
            r"practice\s+questions|"
            r"review\s+questions|"
            r"self[\s-]+assessment\s+questions|"
            r"suggested\s+test\s+questions)\b",
            flags=re.IGNORECASE
        )

        self.question_start_pattern = re.compile(
            r"^(?:\d+[.)]\s*)?"
            r"(?:what|why|how|when|where|which|"
            r"explain|describe|define|compare|"
            r"discuss|differentiate|list|"
            r"write\s+about|give\s+examples|"
            r"mention|identify)\b",
            flags=re.IGNORECASE
        )

    # ==================================================
    # 1. NORMALIZE TEXT
    # ==================================================

    @staticmethod
    def normalize(text):

        if not isinstance(text, str):
            return ""

        text = text.lower()

        text = re.sub(
            r"[^a-z0-9\s]",
            " ",
            text
        )

        return re.sub(
            r"\s+",
            " ",
            text
        ).strip()

    # ==================================================
    # 2. DETECT STANDALONE QUESTIONS
    # ==================================================

    def is_standalone_question(self, text):
        """
        Identify short, standalone practice questions.

        Examples:
        - Explain Machine Learning.
        - What is Artificial Intelligence?
        - Describe supervised learning.

        Avoid treating longer explanatory passages
        as questions merely because they contain
        question-related words.
        """

        if not isinstance(text, str):
            return False

        text = text.strip()

        if not text:
            return False

        if text.endswith("?"):
            return True

        if (
            self.question_start_pattern.match(text)
            and len(text.split()) <= 25
        ):
            return True

        return False

    # ==================================================
    # 3. REMOVE PRACTICE QUESTIONS
    # ==================================================

    def remove_practice_questions(self, text):
        """
        Remove practice-question content while
        preserving preceding explanations.

        Filtering is conservative:
        - Removes clearly labeled practice sections
        - Removes standalone question-only chunks
        - Removes explicit suggested test questions
        """

        if not isinstance(text, str):
            return ""

        text = text.strip()

        if not text:
            return ""

        # Remove labeled question sections.
        match = self.question_heading_pattern.search(
            text
        )

        if match:
            text = text[:match.start()].strip()

        # Remove explicitly labeled test questions.
        text = re.sub(
            r"Suggested test question:\s*[^?!.]*[?!.]",
            " ",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        ).strip()

        if not text:
            return ""

        # Reject chunks containing only a question.
        if self.is_standalone_question(text):
            return ""

        return text

    # ==================================================
    # 4. INDEX DOCUMENT
    # ==================================================

    def add_documents(self, chunks):
        """
        Index document chunks.

        Preserve original metadata:
        - Page number
        - Chunk number
        - Additional chunk fields
        """

        self.chunks = []
        self.chunk_vectors = None
        self.is_ready = False

        if not chunks:
            return False

        for chunk in chunks:

            if not isinstance(chunk, dict):
                continue

            original_text = chunk.get(
                "text", ""
            )

            if not isinstance(original_text, str):
                continue

            cleaned_text = (
                self.remove_practice_questions(
                    original_text
                )
            )

            if not cleaned_text:
                continue

            if len(cleaned_text.split()) < 5:
                continue

            self.chunks.append({
                **chunk,
                "text": cleaned_text
            })

        if not self.chunks:
            return False

        texts = [
            chunk["text"]
            for chunk in self.chunks
        ]

        try:

            self.chunk_vectors = (
                self.vectorizer.fit_transform(
                    texts
                )
            )

            self.is_ready = True

            return True

        except ValueError:

            self.chunk_vectors = None
            self.is_ready = False

            return False

    # ==================================================
    # 5. EXTRACT QUESTION SUBJECT
    # ==================================================

    def extract_subject(self, query):
        """
        Extract meaningful topic words
        from the user's question.
        """

        normalized = self.normalize(query)

        words = normalized.split()

        subject_words = [
            word
            for word in words
            if word not in self.question_words
        ]

        return " ".join(subject_words)

    # ==================================================
    # 6. TOPIC MATCH SCORE
    # ==================================================

    def calculate_topic_match(
        self,
        query,
        text
    ):
        """
        Measure topic coverage in a passage.
        """

        subject = self.extract_subject(
            query
        )

        if not subject:
            return 0.0

        normalized_text = self.normalize(
            text
        )

        subject_words = subject.split()

        text_words = set(
            normalized_text.split()
        )

        matched = sum(
            1
            for word in subject_words
            if word in text_words
        )

        coverage = (
            matched / len(subject_words)
        )

        if subject in normalized_text:
            coverage += 0.35

        return min(
            coverage,
            1.35
        )

    # ==================================================
    # 7. DIRECT DEFINITION SCORE
    # ==================================================

    def calculate_definition_score(
        self,
        query,
        text
    ):
        """
        Prefer direct definitions.
        """

        subject = self.extract_subject(
            query
        )

        if not subject:
            return 0.0

        normalized_text = self.normalize(
            text
        )

        subject_pattern = re.escape(
            subject
        )

        definition_pattern = (
            rf"\b{subject_pattern}\s+"
            rf"(?:is|are|means|refers\s+to|"
            rf"can\s+be\s+defined\s+as)\b"
        )

        if re.search(
            definition_pattern,
            normalized_text
        ):
            return 1.0

        abbreviation_pattern = (
            rf"\b{subject_pattern}\s*"
            rf"(?:ai|ml|dl|nlp)\s+"
            rf"(?:is|are|means|refers\s+to)\b"
        )

        if re.search(
            abbreviation_pattern,
            normalized_text
        ):
            return 0.9

        return 0.0

    # ==================================================
    # 8. EXPLANATION QUALITY
    # ==================================================

    def calculate_explanation_score(
        self,
        query,
        text
    ):
        """
        Reward explanatory passages.
        """

        normalized_text = self.normalize(
            text
        )

        subject = self.extract_subject(
            query
        )

        if not subject:
            return 0.0

        explanation_terms = {
            "learn", "learning",
            "data", "patterns",
            "model", "models",
            "algorithm", "algorithms",
            "trained", "training",
            "prediction", "predictions",
            "examples", "applications",
            "used", "works",
            "process", "methods",
            "techniques"
        }

        words = set(
            normalized_text.split()
        )

        matches = len(
            words & explanation_terms
        )

        topic_match = (
            self.calculate_topic_match(
                query,
                text
            )
        )

        if topic_match <= 0:
            return 0.0

        return min(
            matches / 6,
            1.0
        )

    # ==================================================
    # 9. QUESTION PENALTY
    # ==================================================

    def calculate_question_penalty(self, text):
        """
        Penalize question-dominated passages.
        """

        if not isinstance(text, str):
            return 0.0

        if self.is_standalone_question(text):
            return 1.0

        question_marks = text.count("?")

        if question_marks >= 4:
            return 0.30

        if question_marks >= 2:
            return 0.15

        return 0.0

    # ==================================================
    # 10. COMBINED RANKING
    # ==================================================

    def calculate_ranking_score(
        self,
        query,
        text,
        similarity
    ):
        """
        Combine similarity, topic coverage,
        definition quality and explanation quality.
        """

        topic_score = (
            self.calculate_topic_match(
                query,
                text
            )
        )

        definition_score = (
            self.calculate_definition_score(
                query,
                text
            )
        )

        explanation_score = (
            self.calculate_explanation_score(
                query,
                text
            )
        )

        question_penalty = (
            self.calculate_question_penalty(
                text
            )
        )

        ranking_score = (
            similarity * 0.40
            + topic_score * 0.25
            + definition_score * 0.25
            + explanation_score * 0.10
            - question_penalty
        )

        return max(
            ranking_score,
            0.0
        )

    # ==================================================
    # 11. DUPLICATE DETECTION
    # ==================================================

    def is_duplicate(
        self,
        text,
        selected_texts
    ):
        """
        Avoid returning overlapping passages.
        """

        normalized = self.normalize(
            text
        )

        words = set(
            normalized.split()
        )

        if not words:
            return True

        for selected in selected_texts:

            selected_words = set(
                self.normalize(
                    selected
                ).split()
            )

            if not selected_words:
                continue

            intersection = len(
                words & selected_words
            )

            union = len(
                words | selected_words
            )

            similarity = (
                intersection / union
                if union
                else 0.0
            )

            if similarity >= 0.85:
                return True

        return False

    # ==================================================
    # 12. SEARCH DOCUMENT
    # ==================================================

    def search(
        self,
        query,
        top_k=3,
        min_score=0.0
    ):
        """
        Retrieve useful explanatory passages.

        Returns:
        - text
        - page_number
        - chunk_number
        - similarity_score

        Compatible with AITutor and app.py.
        """

        if not self.is_ready:
            return []

        if (
            not isinstance(query, str)
            or not query.strip()
        ):
            return []

        if not isinstance(top_k, int) or top_k <= 0:
            return []

        query = query.strip()

        try:

            query_vector = (
                self.vectorizer.transform(
                    [query]
                )
            )

            similarities = (
                cosine_similarity(
                    query_vector,
                    self.chunk_vectors
                )[0]
            )

        except ValueError:
            return []

        candidates = []

        for index, chunk in enumerate(
            self.chunks
        ):

            similarity = float(
                similarities[index]
            )

            if (
                similarity <= 0
                or similarity < min_score
            ):
                continue

            # Additional safety filter.
            if self.is_standalone_question(
                chunk["text"]
            ):
                continue

            ranking_score = (
                self.calculate_ranking_score(
                    query,
                    chunk["text"],
                    similarity
                )
            )

            candidates.append({
                "text": chunk["text"],
                "page_number": chunk.get(
                    "page_number", 0
                ),
                "chunk_number": chunk.get(
                    "chunk_number", 0
                ),
                "similarity_score": round(
                    similarity * 100,
                    2
                ),
                "ranking_score": ranking_score
            })

        candidates.sort(
            key=lambda item: (
                item["ranking_score"],
                item["similarity_score"]
            ),
            reverse=True
        )

        results = []
        selected_texts = []

        for candidate in candidates:

            if self.is_duplicate(
                candidate["text"],
                selected_texts
            ):
                continue

            results.append({
                "text": candidate["text"],
                "page_number": candidate["page_number"],
                "chunk_number": candidate["chunk_number"],
                "similarity_score": candidate["similarity_score"]
            })

            selected_texts.append(
                candidate["text"]
            )

            if len(results) >= top_k:
                break

        return results

    # ==================================================
    # 13. DOCUMENT STATISTICS
    # ==================================================

    def get_total_chunks(self):
        """
        Return number of indexed chunks.
        """

        return len(self.chunks)
