# ingestion/chunking.py
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from app.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_documents(documents: List[Document]) -> List[Document]:
    """
    Splits documents into smaller chunks for embeddings.
    Uses RecursiveCharacterTextSplitter with configured chunk size and overlap.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_documents(documents)
    return chunks
