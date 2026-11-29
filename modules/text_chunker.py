
import re


# =====================================================
# 1. CLEAN TEXT
# =====================================================

def clean_text(text):
    """
    Clean extracted PDF text while preserving
    useful paragraph and section boundaries.
    """

    if not isinstance(text, str):
        return ""

    text = text.replace("\x00", "")
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n[ \t]+", "\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# =====================================================
# 2. IDENTIFY SECTION HEADINGS
# =====================================================

def is_section_heading(text):
    """
    Recognize common numbered and unnumbered
    section headings in study materials.
    """

    text = text.strip()

    if not text:
        return False

    if len(text) > 120:
        return False

    if re.match(
        r"^\d+(?:\.\d+)*[.)]?\s+[A-Z][^\n]{0,100}$",
        text
    ):
        return True

    if text.endswith((".", "?", "!", ";", ",")):
        return False

    words = text.split()

    if len(words) > 10:
        return False

    if text.isupper() and len(words) <= 10:
        return True

    return False


# =====================================================
# 3. SPLIT TEXT INTO SECTIONS
# =====================================================

def split_into_sections(text):
    """
    Separate PDF text into logical sections.

    Handles headings on separate lines and
    numbered headings embedded in paragraphs.
    """

    text = clean_text(text)

    if not text:
        return []

    # Add a boundary before numbered headings
    # that appear inside extracted paragraphs.
    #
    # Example:
    # "... decisions. 4. Deep Learning ..."
    #
    # becomes:
    # "... decisions.\\n4. Deep Learning ..."

    text = re.sub(
        r"(?<=[.!?])\s+(?=\d{1,2}\.\s+[A-Z])",
        "\n",
        text
    )

    lines = text.split("\n")

    sections = []
    current_section = []

    for line in lines:

        line = line.strip()

        if not line:
            if current_section:
                current_section.append("")
            continue

        if is_section_heading(line) and current_section:

            section_text = "\n".join(
                current_section
            ).strip()

            if section_text:
                sections.append(section_text)

            current_section = [line]

        else:
            current_section.append(line)

    if current_section:

        section_text = "\n".join(
            current_section
        ).strip()

        if section_text:
            sections.append(section_text)

    return sections


# =====================================================
# 4. SPLIT INTO SENTENCES
# =====================================================

def split_into_sentences(text):
    """
    Split text at sentence boundaries.

    Keeps complete sentences wherever possible.
    """

    text = clean_text(text)

    if not text:
        return []

    # Preserve section headings as separate units.

    lines = text.split("\n")
    sentences = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if is_section_heading(line):
            sentences.append(line)
            continue

        parts = re.split(
            r"(?<=[.!?])\s+(?=[A-Z0-9])",
            line
        )

        for part in parts:

            part = part.strip()

            if part:
                sentences.append(part)

    return sentences


# =====================================================
# 5. SPLIT OVERSIZED SENTENCES
# =====================================================

def split_long_sentence(text, chunk_size):
    """
    Split exceptionally long text into
    word-aligned segments.
    """

    words = text.split()

    if not words:
        return []

    pieces = []
    current = []

    for word in words:

        candidate = " ".join(
            current + [word]
        )

        if (
            current
            and len(candidate) > chunk_size
        ):

            pieces.append(
                " ".join(current)
            )

            current = [word]

        else:
            current.append(word)

    if current:
        pieces.append(
            " ".join(current)
        )

    return pieces


# =====================================================
# 6. BUILD SENTENCE-AWARE CHUNKS
# =====================================================

def build_chunks_from_sentences(
    sentences,
    chunk_size,
    overlap
):
    """
    Group complete sentences into chunks.

    When overlap is requested, reuse complete
    sentences rather than arbitrary characters.
    """

    if not sentences:
        return []

    expanded_sentences = []

    for sentence in sentences:

        if len(sentence) > chunk_size:

            expanded_sentences.extend(
                split_long_sentence(
                    sentence,
                    chunk_size
                )
            )

        else:
            expanded_sentences.append(
                sentence
            )

    chunks = []
    current_sentences = []

    for sentence in expanded_sentences:

        candidate_sentences = (
            current_sentences + [sentence]
        )

        candidate_text = " ".join(
            candidate_sentences
        )

        if (
            current_sentences
            and len(candidate_text) > chunk_size
        ):

            chunk = " ".join(
                current_sentences
            ).strip()

            if chunk:
                chunks.append(chunk)

            # Select trailing complete sentences
            # for overlap without exceeding
            # the requested overlap size.

            overlap_sentences = []
            overlap_length = 0

            if overlap > 0:

                for previous in reversed(
                    current_sentences
                ):

                    added_length = (
                        len(previous)
                        + (1 if overlap_sentences else 0)
                    )

                    if (
                        overlap_length + added_length
                        > overlap
                    ):
                        break

                    overlap_sentences.insert(
                        0,
                        previous
                    )

                    overlap_length += added_length

            # Do not allow overlap to consume
            # all available room for the new
            # sentence.

            while overlap_sentences:

                combined = " ".join(
                    overlap_sentences + [sentence]
                )

                if len(combined) <= chunk_size:
                    break

                overlap_sentences.pop(0)

            current_sentences = (
                overlap_sentences + [sentence]
            )

        else:

            current_sentences.append(
                sentence
            )

    if current_sentences:

        final_chunk = " ".join(
            current_sentences
        ).strip()

        if final_chunk:
            chunks.append(final_chunk)

    return chunks


# =====================================================
# 7. MAIN TEXT CHUNKING
# =====================================================

def split_text_into_chunks(
    text,
    chunk_size=1000,
    overlap=200
):
    """
    Divide extracted PDF text into
    topic-aware, sentence-aligned chunks.

    Preserves the existing function signature.
    """

    if chunk_size <= 0:
        raise ValueError(
            "chunk_size must be greater than zero."
        )

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be non-negative and "
            "smaller than chunk_size."
        )

    text = clean_text(text)

    if not text:
        return []

    sections = split_into_sections(text)

    all_chunks = []

    for section in sections:

        sentences = split_into_sentences(
            section
        )

        section_chunks = (
            build_chunks_from_sentences(
                sentences,
                chunk_size,
                overlap
            )
        )

        all_chunks.extend(
            section_chunks
        )

    return all_chunks


# =====================================================
# 8. PAGE-AWARE DOCUMENT CHUNKING
# =====================================================

def chunk_document(
    pdf_result,
    chunk_size=1000,
    overlap=200
):
    """
    Create page-aware chunks from the
    PDF Processor output.

    Preserves:
    - Page numbers
    - Chunk numbers
    - Text
    - Character counts
    """

    if not isinstance(pdf_result, dict):
        return []

    if not pdf_result.get("success", False):
        return []

    document_chunks = []

    for page in pdf_result.get("pages", []):

        if not isinstance(page, dict):
            continue

        page_number = page.get(
            "page_number", 0
        )

        page_text = page.get(
            "text", ""
        )

        chunks = split_text_into_chunks(
            page_text,
            chunk_size=chunk_size,
            overlap=overlap
        )

        for index, chunk in enumerate(
            chunks,
            start=1
        ):

            document_chunks.append({
                "page_number": page_number,
                "chunk_number": index,
                "text": chunk,
                "character_count": len(chunk)
            })

    return document_chunks
