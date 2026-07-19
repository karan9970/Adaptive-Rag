from typing import List, Dict


class TextChunker:
    """
    Splits documents into overlapping chunks.
    """

    def __init__(self, chunk_size: int = 500, overlap: int = 100):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def split(self, documents: List[Dict]) -> List[Dict]:

        chunks = []

        for document in documents:

            text = document["text"]
            metadata = document["metadata"]

            start = 0

            while start < len(text):

                end = start + self.chunk_size

                chunk_text = text[start:end]

                chunk = {
                    "text": chunk_text,
                    "metadata": metadata.copy()
                }

                chunks.append(chunk)

                start += self.chunk_size - self.overlap

        return chunks