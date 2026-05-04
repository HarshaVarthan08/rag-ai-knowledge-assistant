import traceback
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.rag_pipeline import run_rag_pipeline

app = FastAPI(title="RAG Pipeline API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryResponse(BaseModel):
    answer: str

@app.get("/query", response_model=QueryResponse)
def query_endpoint(q: str):
    """
    Endpoint to query the RAG system.
    """
    if not q:
        raise HTTPException(status_code=400, detail="Query parameter 'q' is required.")
        
    try:
        print(f"DEBUG: Received request for query: {q}")
        answer = run_rag_pipeline(q)
        print("DEBUG: Successfully executed RAG pipeline")
        return QueryResponse(answer=answer)
    except Exception as e:
        print("DEBUG: 500 Internal Server Error in /query endpoint:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
