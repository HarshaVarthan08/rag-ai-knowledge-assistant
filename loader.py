# ingestion/loader.py
import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

def load_docs(path: str) -> List[Document]:
    """
    Loads all PDF documents from a given directory path.
    Uses PyPDFLoader for document extraction.
    """
    all_docs = []
    if not os.path.exists(path):
        return all_docs
        
    for filename in os.listdir(path):
        if filename.endswith(".pdf"):
            file_path = os.path.join(path, filename)
            loader = PyPDFLoader(file_path)
            docs = loader.load()
            all_docs.extend(docs)
            print(f"Loaded {len(docs)} pages from {filename}")
            
    return all_docs
