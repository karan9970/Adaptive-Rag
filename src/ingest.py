# src/ingest.py

from pathlib import Path
from pypdf import PdfReader


class PDFLoader:
    """
    Loads a PDF and extracts text page by page.
    """

    def __init__(self, pdf_path: Path):
        self.pdf_path = pdf_path

    def load(self):
        """
        Returns:
            List[dict]:
            [
                {"page": 1, "text": "..."},
                {"page": 2, "text": "..."}
            ]
        """

        reader = PdfReader(self.pdf_path)

        pages = []

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if text is None:
                text = ""

            pages.append(
                {
                    "page": page_number,
                    "text": text.strip()
                }
            )

        return pages