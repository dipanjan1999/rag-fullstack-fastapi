# main.py

import os

from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File
from fastapi.middleware.cors import CORSMiddleware

from rag.ingest import ingest_all_pdfs
from rag.retrieve import retrieve_context

from llm.openrouter_llm import ask_llm

from config import PDF_FOLDER

# =====================================================
# FASTAPI
# =====================================================

app = FastAPI(
    title="Multi PDF RAG API"
)


# =====================================================
# STARTUP
# =====================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:3000"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():

    os.makedirs(PDF_FOLDER, exist_ok=True)

    print("\nStarting ingestion...")

    ingest_all_pdfs()

# =====================================================
# ROOT
# =====================================================

@app.get("/")
def home():

    return {
        "message": "RAG API Running"
    }

# =====================================================
# UPLOAD PDF
# =====================================================

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(
        PDF_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as f:

        f.write(await file.read())

    # ---------------------------------------------
    # REINGEST
    # ---------------------------------------------

    ingest_all_pdfs()

    return {
        "message": f"{file.filename} uploaded",
        "status": "success"
    }

# =====================================================
# ASK QUESTION
# =====================================================

@app.post("/ask")
def ask_question(data: dict):

    query = data.get("query")

    if not query:

        return {
            "error": "Query required"
        }

    # ---------------------------------------------
    # RETRIEVE
    # ---------------------------------------------

    context = retrieve_context(query)

    # ---------------------------------------------
    # LLM
    # ---------------------------------------------

    answer = ask_llm(
        query=query,
        context=context
    )

    return {
        "query": query,
        "answer": answer,
        "context": context[:3000]
    }