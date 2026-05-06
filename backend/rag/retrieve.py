# rag/retrieve.py

import chromadb

from config import (
    CHROMA_PATH,
    COLLECTION_NAME,
    TOP_K
)

from rag.embedding_model import embedding_model

# =====================================================
# RETRIEVAL
# =====================================================

def retrieve_context(query):

    # ---------------------------------------------
    # CREATE CLIENT
    # ---------------------------------------------

    client = chromadb.PersistentClient(
        path=CHROMA_PATH
    )

    # ---------------------------------------------
    # GET COLLECTION
    # ---------------------------------------------

    collection = client.get_collection(
        COLLECTION_NAME
    )

    # ---------------------------------------------
    # EMBEDDING
    # ---------------------------------------------

    print("\nGenerating query embedding...")

    query_embedding = embedding_model.encode(
        query
    )

    # ---------------------------------------------
    # QUERY
    # ---------------------------------------------

    print("\nSearching ChromaDB...")

    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=TOP_K
    )

    docs = results["documents"][0]

    metas = results["metadatas"][0]

    # ---------------------------------------------
    # EMPTY RESULTS
    # ---------------------------------------------

    if len(docs) == 0:

        return "No relevant PDF context found."

    # ---------------------------------------------
    # BUILD CONTEXT
    # ---------------------------------------------

    context = ""

    for i, doc in enumerate(docs):

        source = metas[i]["source"]

        page = metas[i]["page"]

        context += (
            f"\n[Source: {source} | "
            f"Page: {page}]\n"
        )

        context += doc

        context += "\n"

    return context