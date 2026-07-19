from src.ingest import PDFLoader
from src.config import DATA_DIR

pdf_path = DATA_DIR / "sample.pdf"

loader = PDFLoader(pdf_path)

pages = loader.load()

print(f"Pages loaded: {len(pages)}")

print()

print(pages[0])