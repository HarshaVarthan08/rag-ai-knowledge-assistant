import traceback
from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from app.retriever import get_top_k_documents

def build_context(docs):
    """Builds a single context string from retrieved document chunks."""
    if not docs:
        return ""
    return "\n\n".join([doc.page_content for doc in docs])

def run_rag_pipeline(query: str) -> str:
    print(f"DEBUG: Starting run_rag_pipeline for query: {query}")
    try:
        # Retrieve documents safely
        docs = get_top_k_documents(query, k=3)
        
        if not docs:
            print("DEBUG: Retrieval returned empty results.")
            return "No relevant documents found."
            
        print(f"DEBUG: Retrieved {len(docs)} documents.")
        
        # Safely construct context
        context = build_context(docs)
        
        # Build prompt
        prompt_template = PromptTemplate(
            input_variables=["context", "query"],
            template=(
                "Answer the question using ONLY the context below:\n\n"
                "{context}\n\n"
                "Question: {query}"
            )
        )
        prompt = prompt_template.format(context=context, query=query)
        
        # Initialize Local LLM via Ollama
        llm = Ollama(model="tinyllama")
        
        # Generate Answer
        print("DEBUG: Calling Ollama local LLM...")
        try:
            response = llm.invoke(prompt)
            return response
        except Exception as e:
            print("DEBUG: Ollama LLM call failed. Falling back to context preview.")
            return "LLM failed. Context:\n" + context[:500]
            
    except Exception as e:
        print("DEBUG: Exception inside run_rag_pipeline:")
        traceback.print_exc()
        raise e
