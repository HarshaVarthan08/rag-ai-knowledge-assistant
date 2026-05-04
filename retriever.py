import os
from langchain_community.vectorstores import FAISS
from app.embedder import get_embeddings
from app.config import EMBEDDINGS_DIR

def load_faiss_index():
    """Loads the FAISS vector database from the local directory."""
    index_path = os.path.join(EMBEDDINGS_DIR, "index.faiss")
    if not os.path.exists(index_path):
        raise FileNotFoundError(f"FAISS index not found at {index_path}. Please run ingestion script.")
    
    embeddings = get_embeddings()
    # Loading local FAISS index
    return FAISS.load_local(EMBEDDINGS_DIR, embeddings, allow_dangerous_deserialization=True)

def get_top_k_documents(query: str, k: int = 3):
    """Retrieves the top k most relevant documents."""
    vectorstore = load_faiss_index()
    retriever = vectorstore.as_retriever(search_kwargs={"k": k})
    return retriever.invoke(query)
