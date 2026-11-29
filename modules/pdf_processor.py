
import pymupdf as fitz
from pathlib import Path


def extract_pdf_text(pdf_file):
    """
    Extract text from a PDF file.

    Accepts a Streamlit uploaded file, PDF bytes,
    or a local PDF file path.

    Returns:
        dict: PDF information and extracted page content.
    """

    try:
        if isinstance(pdf_file, (str, Path)):
            document = fitz.open(str(pdf_file))
        elif isinstance(pdf_file, bytes):
            document = fitz.open(
                stream=pdf_file,
                filetype="pdf"
            )
        elif hasattr(pdf_file, "getvalue"):
            document = fitz.open(
                stream=pdf_file.getvalue(),
                filetype="pdf"
            )
        else:
            raise ValueError("Unsupported PDF input type.")

        pages = []
        all_text = []

        with document:
            total_pages = len(document)

            for page_number, page in enumerate(document, start=1):
                text = page.get_text("text").strip()

                pages.append({
                    "page_number": page_number,
                    "text": text,
                    "character_count": len(text)
                })

                if text:
                    all_text.append(text)

        full_text = "\n\n".join(all_text)

        return {
            "success": True,
            "total_pages": total_pages,
            "total_characters": len(full_text),
            "text": full_text,
            "pages": pages,
            "message": "PDF processed successfully."
        }

    except Exception as error:
        return {
            "success": False,
            "total_pages": 0,
            "total_characters": 0,
            "text": "",
            "pages": [],
            "message": str(error)
        }
