import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_community.vectorstores import FAISS
from ingestion.loader import load_docs
from ingestion.chunking import chunk_documents
from app.embedder import get_embeddings
from app.config import DATA_DIR, EMBEDDINGS_DIR
from app.utils import ensure_dir

def run_ingestion():
    ensure_dir(DATA_DIR)
    ensure_dir(EMBEDDINGS_DIR)
    
    print("Loading documents...")
    documents = load_docs(DATA_DIR)
    if not documents:
        print("No documents found. Please add PDFs to data/ directory.")
        return
        
    print("Chunking documents...")
    chunks = chunk_documents(documents)
    
    print("Initializing embeddings model...")
    embeddings = get_embeddings()
    
    print("Creating FAISS index...")
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    print(f"Saving FAISS index locally to {EMBEDDINGS_DIR}...")
    vectorstore.save_local(EMBEDDINGS_DIR)
    print("Ingestion pipeline completed successfully!")

if __name__ == "__main__":
    run_ingestion()
