# rag/ingest.py

import os
import fitz
import chromadb

from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import (
    PDF_FOLDER,
    CHROMA_PATH,
    COLLECTION_NAME
)

from rag.embedding_model import embedding_model

# =====================================================
# CHROMADB
# =====================================================

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)

# =====================================================
# INGESTION
# =====================================================

def ingest_all_pdfs():

    # ---------------------------------------------
    # RESET COLLECTION
    # ---------------------------------------------

    try:
        client.delete_collection(COLLECTION_NAME)
    except:
        pass

    global collection

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    documents = []
    metadatas = []
    ids = []

    chunk_counter = 0

    pdf_files = [
        f for f in os.listdir(PDF_FOLDER)
        if f.endswith(".pdf")
    ]

    print(f"\nFound {len(pdf_files)} PDFs")

    for pdf_file in pdf_files:

        pdf_path = os.path.join(
            PDF_FOLDER,
            pdf_file
        )

        print(f"\nReading: {pdf_file}")

        try:

            doc = fitz.open(pdf_path)

            for page_num, page in enumerate(doc):

                text = page.get_text()

                if not text.strip():
                    continue

                chunks = splitter.split_text(text)

                for chunk in chunks:

                    documents.append(chunk)

                    metadatas.append({
                        "source": pdf_file,
                        "page": page_num + 1
                    })

                    ids.append(
                        f"{pdf_file}_{chunk_counter}"
                    )

                    chunk_counter += 1

        except Exception as e:

            print(e)

    print(f"\nGenerated {len(documents)} chunks")

    if len(documents) == 0:

        print("\nNo text extracted!")

        return

    # ---------------------------------------------
    # EMBEDDINGS
    # ---------------------------------------------

    print("\nGenerating embeddings...")

    embeddings = embedding_model.encode(
        documents,
        show_progress_bar=True
    )

    # ---------------------------------------------
    # STORE
    # ---------------------------------------------

    print("\nSaving vectors...")

    collection.add(
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas,
        ids=ids
    )

    print(
        f"\nTotal vectors stored: "
        f"{collection.count()}"
    )