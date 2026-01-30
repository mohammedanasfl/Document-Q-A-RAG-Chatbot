from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import shutil
from typing import List

import config
from embeddings import get_embeddings
from vector_store import VectorStore
from document_loader import load_and_chunk_document
from rag import answer_question

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

embeddings = get_embeddings()
vector_store = VectorStore(embeddings)

os.makedirs(config.UPLOAD_DIR, exist_ok=True)

class QuestionRequest(BaseModel):
    question: str

@app.post("/upload")
async def upload_documents(files: List[UploadFile] = File(...)):
    uploaded_files = []
    
    for file in files:
        if is_already_ingested(file.filename):
            continue

        file_path = os.path.join(config.UPLOAD_DIR, file.filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        try:
            chunks = load_and_chunk_document(file_path)
            vector_store.upsert_documents(chunks)
            mark_ingested(file.filename)
            uploaded_files.append(file.filename)
        except Exception as e:
            import traceback
            traceback.print_exc()
            raise HTTPException(
                status_code=400,
                detail=f"Error processing {file.filename}: {str(e)}"
            )
    
    return {
        "message": f"Successfully uploaded {len(uploaded_files)} files",
        "files": uploaded_files
    }

@app.post("/ask")
async def ask_question(request: QuestionRequest):
    if not request.question:
        raise HTTPException(status_code=400, detail="Question is required")
    
    answer = answer_question(vector_store, request.question)
    return {"question": request.question, "answer": answer}

@app.get("/")
async def root():
    return {"message": "Document Q&A RAG API is running"}

INGESTED_FILE_LOG = "ingested_files.txt"

def is_already_ingested(filename):
    if not os.path.exists(INGESTED_FILE_LOG):
        return False
    with open(INGESTED_FILE_LOG, "r", encoding="utf-8") as f:
        return filename in f.read().splitlines()

def mark_ingested(filename):
    with open(INGESTED_FILE_LOG, "a", encoding="utf-8") as f:
        f.write(filename + "\n")
