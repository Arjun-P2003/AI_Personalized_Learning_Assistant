
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from modules.document_retriever import DocumentRetriever


class AITutor:
    """
    Document-grounded AI Tutor.

    Features:
    - Short and detailed answers
    - Detailed comparison questions
    - Definition-first answer generation
    - Dedicated topic section prioritization
    - PDF heading detection
    - Duplicate heading removal
    - Practice-question filtering
    - PDF source references

    No external AI API is required.
    """

    def __init__(self):

        self.retriever = DocumentRetriever()
        self.document_loaded = False

        self.stop_words = {
            "what", "is", "are", "the", "a", "an",
            "of", "in", "on", "for", "to", "and",
            "or", "how", "why", "does", "do",
            "can", "you", "me", "please", "tell",
            "about", "explain", "describe",
            "define", "briefly", "detail",
            "detailed", "with", "examples",
            "example", "between", "difference",
            "differences", "different", "compare",
            "comparison", "versus", "vs",
            "its", "their", "working",
            "give", "write", "discuss",
            "list", "mention"
        }

        self.practice_heading_pattern = re.compile(
            r"\b(?:suggested\s+practice\s+questions|"
            r"practice\s+questions|"
            r"review\s+questions|"
            r"self[\s-]+assessment\s+questions)\b",
            flags=re.IGNORECASE
        )

        self.abbreviations = {
            "artificial intelligence": "ai",
            "machine learning": "ml",
            "deep learning": "dl",
            "natural language processing": "nlp"
        }

    # ==================================================
    # 1. LOAD DOCUMENT
    # ==================================================

    def load_document(self, chunks):

        self.retriever = DocumentRetriever()
        self.document_loaded = False

        if not chunks:
            return False

        self.document_loaded = bool(
            self.retriever.add_documents(chunks)
        )

        return self.document_loaded

    # ==================================================
    # 2. NORMALIZE TEXT
    # ==================================================

    @staticmethod
    def normalize(text):

        text = str(text).lower()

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
    # 3. CLEAN EXTRACTED TEXT
    # ==================================================

    @staticmethod
    def clean_text(text):

        if not isinstance(text, str):
            return ""

        text = re.sub(
            r"Suggested test question:\s*[^?!.]*[?!.]",
            " ",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"AI\s*&\s*Machine Learning\s*[—–-]\s*"
            r"Practice Study Material",
            " ",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"^\s*\d+(?:\.\d+)*[.)]\s+",
            "",
            text
        )

        text = re.sub(
            r"^([A-Za-z][A-Za-z0-9\s/&-]{2,60}?)"
            r"\s+\1(?=\s*(?:\(|is\b|are\b|means\b|refers\b))",
            r"\1",
            text,
            flags=re.IGNORECASE
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()

    # ==================================================
    # 4. QUESTION TYPE
    # ==================================================

    def detect_question_type(self, question):

        q = question.lower()

        if re.search(
            r"\b(difference|differences|compare|"
            r"comparison|versus|vs|differentiate|"
            r"distinguish)\b",
            q
        ):
            return "comparison"

        if re.search(
            r"\b(explain|describe|detailed|detail|"
            r"how|why|advantages|disadvantages|"
            r"applications|examples|types)\b",
            q
        ):
            return "detailed"

        return "short"

    # ==================================================
    # 5. EXTRACT SUBJECT
    # ==================================================

    def extract_subject(self, question):

        subject = question.strip()

        subject = re.sub(
            r"^(?:what\s+is|what\s+are|define|"
            r"explain|describe|tell\s+me\s+about|"
            r"discuss|write\s+about)\s+",
            "",
            subject,
            flags=re.IGNORECASE
        )

        subject = re.sub(
            r"\b(in detail|briefly|with examples)\b",
            "",
            subject,
            flags=re.IGNORECASE
        )

        return subject.strip(" ?.!")

    # ==================================================
    # 6. COMPARISON SUBJECTS
    # ==================================================

    def extract_comparison_subjects(self, question):
        """
        Extract two subjects from a comparison.

        Supported examples:
        - Difference between AI and ML
        - Explain the difference between AI and ML
        - Compare AI with ML
        - AI vs ML
        """

        q = question.strip().rstrip("?.!")

        patterns = [
            r"(?:difference(?:s)? between|"
            r"distinguish between)\s+"
            r"(.+?)\s+and\s+(.+)$",

            r"(?:compare|comparison of)\s+"
            r"(.+?)\s+"
            r"(?:and|with|vs\.?|versus)\s+(.+)$",

            r"(.+?)\s+(?:vs\.?|versus)\s+(.+)$"
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                q,
                flags=re.IGNORECASE
            )

            if match:

                return [
                    match.group(1).strip(),
                    match.group(2).strip()
                ]

        return []

    # ==================================================
    # 7. PRACTICE QUESTION FILTER
    # ==================================================

    def is_practice_question(self, sentence):

        sentence = sentence.strip()

        if not sentence:
            return True

        if self.practice_heading_pattern.search(sentence):
            return True

        if sentence.endswith("?"):
            return True

        pattern = (
            r"^(?:\d+[.)]\s*)?"
            r"(?:what|why|how|when|where|which|"
            r"explain|describe|define|compare|"
            r"discuss|differentiate|list|"
            r"write\s+about|give\s+examples)\b"
        )

        return bool(
            re.search(
                pattern,
                sentence,
                flags=re.IGNORECASE
            )
        )

    # ==================================================
    # 8. IDENTIFY DEDICATED SECTION
    # ==================================================

    def section_heading_score(self, topic, source_text):

        topic = self.normalize(topic)

        if not topic or not source_text:
            return 0.0

        normalized = self.normalize(source_text)

        if not normalized:
            return 0.0

        if normalized.startswith(topic + " "):

            remaining = normalized[len(topic):].strip()

            if remaining.startswith(topic + " "):
                return 2.0

            abbreviation = self.abbreviations.get(topic)

            if abbreviation and remaining.startswith(
                abbreviation + " is "
            ):
                return 1.8

            if remaining.startswith(
                ("is ", "are ", "means ", "refers ")
            ):
                return 1.6

            return 1.2

        return 0.0

    # ==================================================
    # 9. EXTRACT SENTENCES
    # ==================================================

    def extract_sentences(self, results):

        sentences = []
        seen = set()

        for source_index, result in enumerate(results):

            raw_text = result.get("text", "")
            text = self.clean_text(raw_text)

            if not text:
                continue

            if self.practice_heading_pattern.search(text):

                text = self.practice_heading_pattern.split(
                    text,
                    maxsplit=1
                )[0]

            parts = re.split(
                r"(?<=[.!?])\s+",
                text
            )

            for position, part in enumerate(parts):

                sentence = part.strip()

                if len(sentence) < 25:
                    continue

                if len(sentence.split()) < 5:
                    continue

                if self.is_practice_question(sentence):
                    continue

                key = self.normalize(sentence)

                if key in seen:
                    continue

                seen.add(key)

                sentences.append({
                    "text": sentence,
                    "page_number": result.get(
                        "page_number", 0
                    ),
                    "chunk_number": result.get(
                        "chunk_number", 0
                    ),
                    "source_index": source_index,
                    "sentence_position": position,
                    "source_text": raw_text,
                    "retrieval_similarity": result.get(
                        "similarity_score", 0.0
                    )
                })

        return sentences

    # ==================================================
    # 10. TOPIC MATCH SCORE
    # ==================================================

    def topic_match_score(self, topic, sentence):

        topic = self.normalize(topic)
        sentence = self.normalize(sentence)

        if not topic:
            return 0.0

        topic_words = [
            word
            for word in topic.split()
            if word not in self.stop_words
        ]

        if not topic_words:
            return 0.0

        sentence_words = set(
            sentence.split()
        )

        matched = sum(
            1
            for word in topic_words
            if word in sentence_words
        )

        coverage = matched / len(topic_words)

        if topic in sentence:
            coverage += 0.5

        return coverage

    # ==================================================
    # 11. DEFINITION SCORE
    # ==================================================

    def definition_score(self, topic, sentence):

        topic = self.normalize(topic)

        if not topic:
            return 0.0

        raw_sentence = str(sentence).lower()
        escaped_topic = re.escape(topic)

        abbreviation = self.abbreviations.get(topic)

        if abbreviation:

            pattern = (
                rf"\b{escaped_topic}\s*"
                rf"\(\s*{re.escape(abbreviation)}\s*\)"
                rf"\s+(?:is|are|means|refers\s+to)\b"
            )

            if re.search(pattern, raw_sentence):
                return 2.2

        normalized_sentence = self.normalize(sentence)

        pattern = (
            rf"\b{escaped_topic}\s+"
            rf"(?:is|are|means|refers\s+to)\b"
        )

        if re.search(pattern, normalized_sentence):
            return 2.0

        if abbreviation:

            abbreviation_pattern = (
                rf"\b{escaped_topic}\s+"
                rf"{re.escape(abbreviation)}\s+"
                rf"(?:is|are|means|refers\s+to)\b"
            )

            if re.search(
                abbreviation_pattern,
                normalized_sentence
            ):
                return 2.0

        return 0.0

    # ==================================================
    # 12. TOPIC SECTION SCORE
    # ==================================================

    def topic_section_score(self, topic, sentence):

        topic = self.normalize(topic)
        sentence = self.normalize(sentence)

        if not topic or not sentence:
            return 0.0

        if sentence.startswith(topic + " "):
            return 1.0

        if sentence.startswith(topic):
            return 0.8

        topic_position = sentence.find(topic)

        if 0 <= topic_position <= 30:
            return 0.35

        return 0.0

    # ==================================================
    # 13. TF-IDF SIMILARITY
    # ==================================================

    def calculate_similarities(self, question, sentences):

        if not sentences:
            return []

        texts = [question] + [
            item["text"]
            for item in sentences
        ]

        try:

            vectorizer = TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2)
            )

            vectors = vectorizer.fit_transform(texts)

            scores = cosine_similarity(
                vectors[0:1],
                vectors[1:]
            )[0]

            return scores.tolist()

        except ValueError:
            return [0.0] * len(sentences)

    # ==================================================
    # 14. RANK SENTENCES
    # ==================================================

    def rank_sentences(self, question, sentences):

        similarities = self.calculate_similarities(
            question,
            sentences
        )

        subject = self.extract_subject(question)
        question_type = self.detect_question_type(
            question
        )

        ranked = []

        for index, item in enumerate(sentences):

            similarity = similarities[index]

            topic_score = self.topic_match_score(
                subject,
                item["text"]
            )

            definition = self.definition_score(
                subject,
                item["text"]
            )

            section_score = self.topic_section_score(
                subject,
                item["text"]
            )

            heading_score = self.section_heading_score(
                subject,
                item.get("source_text", "")
            )

            source_bonus = max(
                0.0,
                0.12 - item.get(
                    "source_index", 0
                ) * 0.03
            )

            score = (
                similarity * 0.20
                + topic_score * 0.20
                + definition * 0.20
                + section_score * 0.10
                + heading_score * 0.30
                + source_bonus * 0.05
            )

            if question_type == "short":
                score += definition * 0.15

            ranked.append({
                **item,
                "similarity": similarity,
                "topic_score": topic_score,
                "definition_score": definition,
                "section_score": section_score,
                "heading_score": heading_score,
                "ranking_score": score
            })

        ranked.sort(
            key=lambda item: item["ranking_score"],
            reverse=True
        )

        return ranked

    # ==================================================
    # 15. SELECT BEST DEFINITION
    # ==================================================

    def select_best_definition(self, ranked):

        if not ranked:
            return None

        definitions = [
            item
            for item in ranked
            if item["definition_score"] > 0
        ]

        if not definitions:
            return ranked[0]

        definitions.sort(
            key=lambda item: (
                item["heading_score"],
                item["definition_score"],
                item["ranking_score"],
                -item.get("source_index", 999)
            ),
            reverse=True
        )

        return definitions[0]

    # ==================================================
    # 16. SHORT ANSWER
    # ==================================================

    def select_short_answer(self, question, ranked):

        first = self.select_best_definition(
            ranked
        )

        return [first] if first else []

    # ==================================================
    # 17. DETAILED ANSWER
    # ==================================================

    def select_detailed_answer(self, question, ranked):

        if not ranked:
            return []

        first = self.select_best_definition(
            ranked
        )

        if not first:
            return []

        selected = [first]

        selected_keys = {
            self.normalize(first["text"])
        }

        primary_source = first.get(
            "source_index", 0
        )

        same_source = [
            item
            for item in ranked
            if item.get("source_index") == primary_source
        ]

        same_source.sort(
            key=lambda item: item.get(
                "sentence_position", 0
            )
        )

        for item in same_source:

            if len(selected) >= 4:
                break

            key = self.normalize(item["text"])

            if key in selected_keys:
                continue

            if (
                item.get("sentence_position", 0)
                <= first.get("sentence_position", 0)
            ):
                continue

            selected.append(item)
            selected_keys.add(key)

        if len(selected) < 2:

            for item in ranked:

                if len(selected) >= 3:
                    break

                key = self.normalize(item["text"])

                if key in selected_keys:
                    continue

                if item.get("source_index") == primary_source:
                    continue

                if item["topic_score"] < 1.0:
                    continue

                if item["definition_score"] <= 0:
                    continue

                selected.append(item)
                selected_keys.add(key)

        return selected

    # ==================================================
    # 18. COMPARISON SUBJECT SUPPORT
    # ==================================================

    def select_subject_explanation(
        self,
        subject,
        sentences,
        max_sentences=3
    ):
        """
        Select the dedicated definition and
        supporting sentences for one subject.
        """

        candidates = []

        for item in sentences:

            definition = self.definition_score(
                subject,
                item["text"]
            )

            if definition <= 0:
                continue

            heading_score = self.section_heading_score(
                subject,
                item.get("source_text", "")
            )

            candidates.append({
                **item,
                "definition_score": definition,
                "heading_score": heading_score
            })

        if not candidates:
            return []

        candidates.sort(
            key=lambda item: (
                item["heading_score"],
                item["definition_score"],
                -item.get("source_index", 999)
            ),
            reverse=True
        )

        first = candidates[0]

        selected = [first]
        source_index = first["source_index"]

        same_source = [
            item
            for item in sentences
            if item["source_index"] == source_index
            and item["sentence_position"] >
            first["sentence_position"]
        ]

        same_source.sort(
            key=lambda item: item["sentence_position"]
        )

        for item in same_source:

            if len(selected) >= max_sentences:
                break

            selected.append(item)

        return selected

    # ==================================================
    # 19. COMPARISON ANSWER
    # ==================================================

    def select_comparison_answer(self, question, sentences):
        """
        Build a comparison from the PDF.

        Structure:
        1. First subject definition and explanation
        2. Second subject definition and explanation
        3. Relevant comparison statement

        Only source-supported sentences are used.
        """

        subjects = self.extract_comparison_subjects(
            question
        )

        if len(subjects) != 2:

            return self.rank_sentences(
                question,
                sentences
            )[:3]

        selected = []
        seen = set()

        for subject in subjects:

            explanation = self.select_subject_explanation(
                subject,
                sentences,
                max_sentences=3
            )

            for item in explanation:

                key = self.normalize(item["text"])

                if key not in seen:
                    selected.append(item)
                    seen.add(key)

        # Find explicit relationship statements
        # from the retrieved PDF passages.

        relationship_patterns = [
            r"\b(?:subset|part|branch|subfield)\b",
            r"\b(?:broader|broadest)\b",
            r"\b(?:whereas|while|however|unlike)\b",
            r"\b(?:difference|different)\b",
            r"\b(?:not all|not every)\b"
        ]

        relationship_candidates = []

        for item in sentences:

            sentence = self.normalize(item["text"])

            key = sentence

            if key in seen:
                continue

            both_present = all(
                self.normalize(subject) in sentence
                for subject in subjects
            )

            if not both_present:
                continue

            relationship_score = sum(
                1
                for pattern in relationship_patterns
                if re.search(pattern, sentence)
            )

            if relationship_score > 0:

                relationship_candidates.append(
                    (
                        relationship_score,
                        -item.get("source_index", 999),
                        item
                    )
                )

        relationship_candidates.sort(
            key=lambda entry: (
                entry[0],
                entry[1]
            ),
            reverse=True
        )

        if relationship_candidates:

            item = relationship_candidates[0][2]

            key = self.normalize(item["text"])

            if key not in seen:
                selected.append(item)
                seen.add(key)

        if not selected:

            selected = self.rank_sentences(
                question,
                sentences
            )[:3]

        return selected

    # ==================================================
    # 20. ASK QUESTION
    # ==================================================

    def ask_question(self, question, top_k=3):

        if not self.document_loaded:

            return {
                "success": False,
                "answer": (
                    "Please upload a PDF document first."
                ),
                "sources": []
            }

        if (
            not isinstance(question, str)
            or not question.strip()
        ):

            return {
                "success": False,
                "answer": (
                    "Please enter a valid question."
                ),
                "sources": []
            }

        question = question.strip()

        results = self.retriever.search(
            question,
            top_k=top_k
        )

        if not results:

            return {
                "success": False,
                "answer": (
                    "I couldn't find relevant information "
                    "in the uploaded document."
                ),
                "sources": []
            }

        sentences = self.extract_sentences(
            results
        )

        if not sentences:

            return {
                "success": False,
                "answer": (
                    "No suitable explanatory answer "
                    "was found in the document."
                ),
                "sources": results
            }

        question_type = self.detect_question_type(
            question
        )

        if question_type == "comparison":

            selected = self.select_comparison_answer(
                question,
                sentences
            )

        else:

            ranked = self.rank_sentences(
                question,
                sentences
            )

            if question_type == "short":

                selected = self.select_short_answer(
                    question,
                    ranked
                )

            else:

                selected = self.select_detailed_answer(
                    question,
                    ranked
                )

        if not selected:

            return {
                "success": False,
                "answer": (
                    "I couldn't find a suitable answer "
                    "in the uploaded document."
                ),
                "sources": results
            }

        answer_parts = []
        seen = set()

        for item in selected:

            sentence = item["text"].strip()
            key = self.normalize(sentence)

            if not sentence or key in seen:
                continue

            if self.is_practice_question(sentence):
                continue

            seen.add(key)
            answer_parts.append(sentence)

        if not answer_parts:

            return {
                "success": False,
                "answer": (
                    "No suitable explanatory answer "
                    "was found in the document."
                ),
                "sources": results
            }

        answer = " ".join(answer_parts)

        return {
            "success": True,
            "answer": answer,
            "sources": results,
            "question_type": question_type,
            "sentences_used": len(answer_parts)
        }

    # ==================================================
    # 21. DOCUMENT STATISTICS
    # ==================================================

    def get_document_stats(self):

        return {
            "document_loaded": self.document_loaded,
            "total_chunks": (
                self.retriever.get_total_chunks()
            )
        }
