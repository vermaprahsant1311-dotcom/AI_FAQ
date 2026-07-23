import os
from dotenv import load_dotenv

load_dotenv()

# -----------------------
# Gemini
# -----------------------

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

LLM_MODEL = "gemini-3.5-flash"

EMBEDDING_MODEL = "models/gemini-embedding-001"

TEMPERATURE = 0.2

# -----------------------
# Vector DB
# -----------------------

VECTOR_DB_PATH = "vector_store"

TOP_K = 4

# -----------------------
# Chunk Settings
# -----------------------

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200