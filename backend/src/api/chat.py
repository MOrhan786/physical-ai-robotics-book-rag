from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import sys
import os
import logging

# Add the rag module to the path so we can import it
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'rag', 'src'))

try:
    from rag_service import rag_service
except ImportError as e:
    logging.error(f"Failed to import RAG service: {e}")
    # Fallback to mock service if rag module is not available
    class MockRAGService:
        def answer_question(self, question: str):
            return {
                "answer": f"This is a simulated response to your question: '{question}'. In a real implementation, this would come from the RAG system based on the textbook content.",
                "sources": [
                    {"chapter_id": "1", "section": "introduction", "text_snippet": "This is a relevant text snippet..."}
                ],
                "context_used": ["This is a relevant text snippet from the textbook..."],
                "confidence_score": 0.85
            }

    rag_service = MockRAGService()

router = APIRouter()

@router.post("/")
async def ask_question(request: Dict[str, Any]):
    """Ask a question about the textbook content"""
    question = request.get("question", "")
    if not question:
        raise HTTPException(status_code=400, detail="Question is required")

    # Use the RAG service to generate an answer
    result = rag_service.answer_question(question)

    return {
        "question": question,
        "answer": result["answer"],
        "sources": result["sources"],
        "context_used": result["context_used"],
        "confidence_score": result.get("confidence_score", 0.0)
    }