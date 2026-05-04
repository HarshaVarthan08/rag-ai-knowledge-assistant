from langchain_huggingface import HuggingFaceEmbeddings

def get_embeddings():
    """
    Returns the HuggingFace local embeddings model instance using the new langchain_huggingface package.
    """
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    
    return HuggingFaceEmbeddings(
        model_name=model_name
    )
