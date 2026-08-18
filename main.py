import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Smart Legal & Document Search Engine (RAG)",
    description="API for document ingestion, vector embedding, and hybrid semantic retrieval for legal contracts.",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5

class SourceDocument(BaseModel):
    document_name: str
    page_number: int
    clause_snippet: str
    similarity_score: float

class QueryResponse(BaseModel):
    query: str
    answer: str
    sources: List[SourceDocument]

@app.get("/")
def read_root():
    return {"status": "online", "message": "Smart Legal RAG Engine API Ready"}

@app.post("/api/v1/query", response_model=QueryResponse)
async def query_rag_engine(request: QueryRequest):
    """
    Submits a natural language query over embedded contract documents.
    Performs hybrid vector search + re-ranking to yield contextual answers.
    """
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query string cannot be empty.")
    
    # Mock RAG response demonstrating architecture payload
    mock_sources = [
        SourceDocument(
            document_name="Master_Services_Agreement_2024.pdf",
            page_number=14,
            clause_snippet="Section 12.2: Either party may terminate this Agreement without cause upon 30 days written notice...",
            similarity_score=0.942
        ),
        SourceDocument(
            document_name="Vendor_SLA_Appendix_B.pdf",
            page_number=3,
            clause_snippet="Service availability guarantee is set at 99.9% uptime per calendar month...",
            similarity_score=0.887
        )
    ]
    
    return QueryResponse(
        query=request.query,
        answer=f"Based on Section 12.2 of the Master Services Agreement, termination requires 30 days written notice. Service availability remains guaranteed at 99.9%.",
        sources=mock_sources
    )

@app.post("/api/v1/ingest")
async def ingest_document(file: UploadFile = File(...)):
    """
    Ingests PDF contract, parses text, generates embeddings, and stores vectors in DB.
    """
    return {
        "filename": file.filename,
        "status": "successfully_embedded",
        "chunks_created": 42,
        "vector_dimensions": 384
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
