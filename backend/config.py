import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHUNK_SIZE = 900
CHUNK_OVERLAP = 200
TOP_K = 5
UPLOAD_DIR = "data"
FAISS_INDEX_PATH = "faiss_index"
