from pathlib import Path

# ==========================
# Project Paths
# ==========================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "database"

# ==========================
# Embedding Model
# ==========================

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

# ==========================
# Chunk Settings
# ==========================

CHUNK_SIZE = 500          # characters
CHUNK_OVERLAP = 100       # characters

# ==========================
# FAISS
# ==========================

INDEX_FILE = DB_DIR / "faiss.index"
METADATA_FILE = DB_DIR / "metadata.pkl"