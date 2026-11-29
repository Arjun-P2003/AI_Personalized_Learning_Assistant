
import random
import re


class QuizGenerator:
    """
    Generate multiple-choice questions from PDF text.

    Supports:
    - Definition questions
    - Subset relationships
    - Neural-network architecture
    - Feature learning
    - Resource requirements
    - Applications
    - Quiz evaluation

    Compatible with the existing Streamlit app.py.
    """

    def __init__(self):
        self.definition_pattern = re.compile(
            r"^([A-Z][A-Za-z]+"
            r"(?:\s+(?:[A-Z][A-Za-z]+|and|of)){0,5})"
            r"(?:\s*\(([A-Z]{2,8})\))?"
            r"\s+(?:is|are|refers to)\s+(.+)$"
        )

        self.learning_types = [
            "Supervised learning",
            "Unsupervised learning",
            "Reinforcement learning"
        ]

    # ==================================================
    # 1. TEXT UTILITIES
    # ==================================================

    @staticmethod
    def normalize_space(value):
        return re.sub(
            r"\s+",
            " ",
            str(value)
        ).strip()

    def normalize_phrase(self, value):
        return self.normalize_space(value).strip(
            " ,.;:!?-"
        )

    def canonical(self, value):
        return self.normalize_phrase(value).casefold()

    def contains(self, text, phrase):
        if not phrase:
            return False

        return bool(
            re.search(
                r"(?<!\w)" + re.escape(phrase) + r"(?!\w)",
                text,
                flags=re.IGNORECASE
            )
        )

    def replace_once(self, text, phrase):
        return re.sub(
            r"(?<!\w)" + re.escape(phrase) + r"(?!\w)",
            "________",
            text,
            count=1,
            flags=re.IGNORECASE
        )

    def meaningful_words(self, text):
        stop_words = {
            "the", "and", "with", "from", "that",
            "into", "this", "which", "for", "are",
            "can", "use", "uses", "using", "its",
            "each", "data", "model", "models"
        }

        return {
            word
            for word in re.findall(
                r"[a-z]+",
                self.canonical(text)
            )
            if len(word) > 2
            and word not in stop_words
        }

    def similar(self, first, second):
        a = self.canonical(first)
        b = self.canonical(second)

        if a == b:
            return True

        if a and b and (a in b or b in a):
            return True

        x = self.meaningful_words(a)
        y = self.meaningful_words(b)

        if not x or not y:
            return False

        overlap = len(x & y)

        return (
            overlap >= 2
            and overlap / min(len(x), len(y)) >= 0.7
        )

    def valid_phrase(self, phrase):
        phrase = self.normalize_phrase(phrase)

        return (
            3 <= len(phrase) <= 180
            and 1 <= len(phrase.split()) <= 24
            and bool(re.search(r"[A-Za-z]", phrase))
        )

    # ==================================================
    # 2. CLEAN PDF TEXT
    # ==================================================

    def clean_text(self, text):
        if not isinstance(text, str):
            return ""

        lines = []

        for raw in text.splitlines():
            line = self.normalize_space(raw)

            if line.casefold().startswith(
                "suggested practice questions"
            ):
                break

            if not line:
                continue

            if re.fullmatch(
                r"page\s+\d+",
                line,
                re.IGNORECASE
            ):
                continue

            if re.fullmatch(
                r"\d+\.\s+[A-Za-z][A-Za-z0-9 ,/&:+-]*",
                line
            ):
                continue

            if (
                "personalized learning assistant"
                in line.casefold()
                and "test material" in line.casefold()
            ):
                continue

            lines.append(line)

        return self.normalize_space(" ".join(lines))

    # ==================================================
    # 3. SENTENCE EXTRACTION
    # ==================================================

    def extract_sentences(self, text):
        cleaned = self.clean_text(text)

        if not cleaned:
            return []

        parts = re.split(
            r"(?<=[.!?])\s+(?=[A-Z])",
            cleaned
        )

        sentences = []
        seen = set()

        for part in parts:
            sentence = self.normalize_space(part)
            key = self.canonical(sentence)

            if len(sentence.split()) < 4:
                continue

            if sentence.endswith("?"):
                continue

            if key in seen:
                continue

            sentences.append(sentence)
            seen.add(key)

        return sentences

    # ==================================================
    # 4. DEFINITION EXTRACTION
    # ==================================================

    def extract_definitions(self, sentences):
        if isinstance(sentences, str):
            sentences = self.extract_sentences(sentences)

        definitions = []

        for sentence in sentences:
            match = self.definition_pattern.match(
                sentence
            )

            if not match:
                continue

            definitions.append({
                "term": self.normalize_phrase(
                    match.group(1)
                ),
                "abbreviation": match.group(2),
                "definition": self.normalize_phrase(
                    match.group(3)
                ),
                "sentence": sentence
            })

        return definitions

    # ==================================================
    # 5. FACT EXTRACTION
    # ==================================================

    def extract_facts(self, sentences):
        facts = []
        seen = set()

        def add(kind, subject, answer, sentence):
            subject = self.normalize_phrase(subject)
            answer = self.normalize_phrase(answer)

            if not self.valid_phrase(answer):
                return

            key = (
                kind,
                self.canonical(subject),
                self.canonical(answer)
            )

            if key in seen:
                return

            seen.add(key)

            facts.append({
                "kind": kind,
                "subject": subject,
                "answer": answer,
                "sentence": sentence
            })

        for sentence in sentences:
            definition = self.definition_pattern.match(
                sentence
            )

            if definition:
                term = self.normalize_phrase(
                    definition.group(1)
                )

                description = definition.group(3)

                subset = re.search(
                    r"\ba subset of\s+(.+?)"
                    r"(?=\s+that\b|[.!?]|$)",
                    description,
                    re.IGNORECASE
                )

                if subset:
                    add(
                        "subset",
                        term,
                        subset.group(1),
                        sentence
                    )

                mechanism = re.search(
                    r"\bthat uses\s+(.+?)(?:[.!?]|$)",
                    description,
                    re.IGNORECASE
                )

                if mechanism:
                    add(
                        "architecture",
                        term,
                        mechanism.group(1),
                        sentence
                    )

                if not subset and not mechanism:
                    add(
                        "definition",
                        term,
                        description,
                        sentence
                    )

            learning = re.search(
                r"^(.+?)\s+learns?\s+(.+?)(?:[.!?]|$)",
                sentence,
                re.IGNORECASE
            )

            if learning:
                add(
                    "learning",
                    learning.group(1),
                    learning.group(2),
                    sentence
                )

            resources = re.search(
                r"^(.+?)\s+"
                r"(?:can require|may require|requires)"
                r"\s+(.+?)"
                r"(?:,\s*depending\b|[.!?]|$)",
                sentence,
                re.IGNORECASE
            )

            if resources:
                add(
                    "resources",
                    resources.group(1),
                    resources.group(2),
                    sentence
                )

            applications = re.search(
                r"\b(?:applied to|used for|"
                r"applications include)\s+"
                r"(.+?)(?:[.!?]|$)",
                sentence,
                re.IGNORECASE
            )

            if applications:
                items = re.split(
                    r",\s*|\s+and\s+",
                    applications.group(1)
                )

                items = [
                    self.normalize_phrase(item)
                    for item in items
                    if self.valid_phrase(item)
                ]

                if len(items) >= 2:
                    facts.append({
                        "kind": "application_list",
                        "subject": "applications",
                        "answer": items,
                        "sentence": sentence
                    })

        return facts

    # ==================================================
    # 6. DOCUMENT ANSWER BANK
    # ==================================================

    def extract_answer_bank(self, sentences, facts):
        bank = []
        seen = set()

        def add(value, category):
            value = self.normalize_phrase(value)
            key = self.canonical(value)

            if not self.valid_phrase(value):
                return

            if key in seen:
                return

            seen.add(key)

            bank.append({
                "text": value,
                "category": category
            })

        # Extract named concepts from definitions.
        for definition in self.extract_definitions(
            sentences
        ):
            add(definition["term"], "concept")

        # NEW: Extract learning-type concepts that
        # are introduced without "is a" definitions.
        for sentence in sentences:
            for concept in self.learning_types:
                if self.contains(sentence, concept):
                    add(concept, "concept")

        # NEW: Extract named concepts appearing in
        # subset relationships.
        for fact in facts:
            if fact["kind"] == "subset":
                add(fact["subject"], "concept")
                add(fact["answer"], "concept")

        # Collect answers from other facts.
        for fact in facts:
            if fact["kind"] == "application_list":
                for item in fact["answer"]:
                    add(item, "application")
            else:
                add(
                    fact["answer"],
                    fact["kind"]
                )

        # Collect additional document phrases.
        patterns = [
            (
                r"\b(?:using|uses)\s+"
                r"(.+?)(?:[.!?]|$)",
                "architecture"
            ),
            (
                r"\b(?:trained on|trained using)\s+"
                r"(.+?)(?:[.!?]|$)",
                "architecture"
            ),
            (
                r"\b(?:include|includes)\s+"
                r"(.+?)(?:[.!?]|$)",
                "general"
            )
        ]

        for sentence in sentences:
            for pattern, category in patterns:
                match = re.search(
                    pattern,
                    sentence,
                    re.IGNORECASE
                )

                if not match:
                    continue

                parts = re.split(
                    r",\s*|\s+and\s+",
                    match.group(1)
                )

                for part in parts:
                    add(part, category)

        return bank

    # ==================================================
    # 7. DISTRACTOR SELECTION
    # ==================================================

    def select_distractors(
        self,
        answer,
        answer_bank,
        source_sentence,
        category="general",
        excluded=None
    ):
        excluded = excluded or []
        candidates = []

        for entry in answer_bank:
            value = entry["text"]

            # Concept questions must use concept
            # names, not arbitrary sentence fragments.
            if (
                category == "concept"
                and entry["category"] != "concept"
            ):
                continue

            # Application questions must use
            # alternative applications.
            if (
                category == "application"
                and entry["category"] != "application"
            ):
                continue

            if self.similar(value, answer):
                continue

            if self.contains(source_sentence, value):
                continue

            if any(
                self.similar(value, item)
                for item in excluded
            ):
                continue

            # Avoid neural-network synonyms.
            if (
                "neural network" in self.canonical(answer)
                and "neural network" in self.canonical(value)
            ):
                continue

            # Avoid grammatically broken distractors.
            if value.casefold().startswith(
                ("where ", "that ", "which ", "when ")
            ):
                continue

            candidates.append(entry)

        candidates.sort(
            key=lambda entry: (
                0 if entry["category"] == category else 1,
                abs(
                    len(entry["text"].split())
                    - len(answer.split())
                )
            )
        )

        selected = []

        for entry in candidates:
            value = entry["text"]

            if any(
                self.similar(value, old)
                for old in selected
            ):
                continue

            selected.append(value)

            if len(selected) == 3:
                break

        return selected if len(selected) == 3 else []

    # ==================================================
    # 8. BUILD QUESTION
    # ==================================================

    def make_question(
        self,
        question_text,
        answer,
        explanation,
        distractors,
        fact_id,
        priority=2
    ):
        if len(distractors) != 3:
            return None

        if self.contains(question_text, answer):
            return None

        options = [answer] + distractors

        for index, first in enumerate(options):
            for second in options[index + 1:]:
                if self.similar(first, second):
                    return None

        random.shuffle(options)

        return {
            "question": question_text,
            "options": options,
            "correct_answer": answer,
            "explanation": explanation,
            "question_type": "MCQ",
            "_fact_id": fact_id,
            "_priority": priority
        }

    # ==================================================
    # 9. FACT QUESTIONS
    # ==================================================

    def create_fact_questions(
        self,
        facts,
        answer_bank
    ):
        questions = []

        for fact in facts:
            kind = fact["kind"]
            subject = fact["subject"]
            answer = fact["answer"]
            sentence = fact["sentence"]

            if kind == "application_list":
                continue

            if kind == "subset":
                question_text = (
                    f"According to the PDF, {subject} "
                    "is a subset of which field?"
                )
                category = "concept"

            elif kind == "architecture":
                question_text = (
                    f"According to the PDF, "
                    f"what does {subject} use?"
                )
                category = "architecture"

            elif kind == "learning":
                question_text = (
                    "Complete the statement from the PDF:"
                    "\n\n"
                    + self.replace_once(sentence, answer)
                )
                category = "learning"

            elif kind == "resources":
                question_text = (
                    "Complete the characteristic "
                    "from the PDF:"
                    "\n\n"
                    + self.replace_once(sentence, answer)
                )
                category = "resources"

            elif kind == "definition":
                question_text = (
                    f"According to the PDF, "
                    f"which description defines {subject}?"
                )
                category = "definition"

            else:
                continue

            distractors = self.select_distractors(
                answer,
                answer_bank,
                sentence,
                category
            )

            priority = (
                0 if kind == "architecture" else 1
            )

            question = self.make_question(
                question_text,
                answer,
                sentence,
                distractors,
                fact_id=(
                    f"{kind}:"
                    f"{self.canonical(subject)}:"
                    f"{self.canonical(answer)}"
                ),
                priority=priority
            )

            if question:
                questions.append(question)

        return questions

    # ==================================================
    # 10. APPLICATION QUESTIONS
    # ==================================================

    def create_application_questions(
        self,
        facts,
        answer_bank
    ):
        questions = []

        for fact in facts:
            if fact["kind"] != "application_list":
                continue

            sentence = fact["sentence"]
            items = fact["answer"]

            for answer in items:
                blank = self.replace_once(
                    sentence,
                    answer
                )

                if blank == sentence:
                    continue

                distractors = self.select_distractors(
                    answer,
                    answer_bank,
                    sentence,
                    category="application",
                    excluded=items
                )

                question = self.make_question(
                    "Which exact phrase completes "
                    "this sentence from the PDF?"
                    "\n\n" + blank,
                    answer,
                    sentence,
                    distractors,
                    fact_id=(
                        "application:"
                        + self.canonical(sentence)
                    ),
                    priority=2
                )

                if question:
                    questions.append(question)
                    break

        return questions

    # ==================================================
    # 11. DEFINITION QUESTIONS
    # ==================================================

    def create_definition_questions(
        self,
        sentences,
        answer_bank
    ):
        questions = []

        concepts = [
            entry
            for entry in answer_bank
            if entry["category"] == "concept"
        ]

        for definition in self.extract_definitions(
            sentences
        ):
            answer = definition["term"]
            description = definition["definition"]
            sentence = definition["sentence"]

            if self.contains(description, answer):
                continue

            distractors = self.select_distractors(
                answer,
                concepts,
                sentence,
                category="concept"
            )

            question = self.make_question(
                "Which concept matches this "
                "description from the PDF?"
                "\n\n" + description,
                answer,
                sentence,
                distractors,
                fact_id=(
                    "definition:"
                    + self.canonical(answer)
                ),
                priority=3
            )

            if question:
                questions.append(question)

        return questions

    # ==================================================
    # 12. DUPLICATE DETECTION
    # ==================================================

    def duplicate_fact(self, candidate, selected):
        return any(
            candidate["_fact_id"] == item["_fact_id"]
            or self.similar(
                candidate["correct_answer"],
                item["correct_answer"]
            )
            for item in selected
        )

    # ==================================================
    # 13. GENERATE QUIZ
    # ==================================================

    def generate_quiz(
        self,
        text,
        num_questions=5
    ):
        if not isinstance(text, str):
            return []

        if not text.strip():
            return []

        if (
            not isinstance(num_questions, int)
            or isinstance(num_questions, bool)
            or num_questions <= 0
        ):
            return []

        sentences = self.extract_sentences(text)
        facts = self.extract_facts(sentences)

        answer_bank = self.extract_answer_bank(
            sentences,
            facts
        )

        candidates = (
            self.create_fact_questions(
                facts,
                answer_bank
            )
            + self.create_application_questions(
                facts,
                answer_bank
            )
            + self.create_definition_questions(
                sentences,
                answer_bank
            )
        )

        candidates.sort(
            key=lambda question: question["_priority"]
        )

        selected = []
        used_questions = set()
        used_sources = set()

        # First pass: different source sentences.
        # Second pass: independent facts from the
        # same source sentence.

        for distinct_sources in (True, False):
            for question in candidates:
                if len(selected) >= num_questions:
                    break

                key = self.canonical(
                    question["question"]
                )

                source = self.canonical(
                    question["explanation"]
                )

                if key in used_questions:
                    continue

                if (
                    distinct_sources
                    and source in used_sources
                ):
                    continue

                if self.duplicate_fact(
                    question,
                    selected
                ):
                    continue

                selected.append(question.copy())
                used_questions.add(key)
                used_sources.add(source)

        random.shuffle(selected)

        for index, question in enumerate(
            selected,
            start=1
        ):
            question["question_id"] = index
            question.pop("_fact_id", None)
            question.pop("_priority", None)

        return selected

    # ==================================================
    # 14. EVALUATE QUIZ
    # ==================================================

    def evaluate_quiz(
        self,
        questions,
        user_answers
    ):
        results = []
        correct_count = 0

        for question in questions:
            question_id = question["question_id"]

            selected = user_answers.get(
                question_id,
                ""
            )

            correct = question["correct_answer"]

            is_correct = (
                self.canonical(selected)
                == self.canonical(correct)
            )

            correct_count += int(is_correct)

            results.append({
                "question_id": question_id,
                "question": question["question"],
                "selected_answer": selected,
                "correct_answer": correct,
                "is_correct": is_correct,
                "explanation": question["explanation"]
            })

        total = len(questions)

        percentage = (
            round(correct_count / total * 100, 2)
            if total
            else 0.0
        )

        return {
            "total_questions": total,
            "correct_answers": correct_count,
            "incorrect_answers": total - correct_count,
            "score_percentage": percentage,
            "results": results
        }
