import os

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
DATA_PATH = "data/"
DB_FAISS_PATH = "vectorstore/db_faiss"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50