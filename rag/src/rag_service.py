from typing import List, Dict, Any
from .embedding import embedding_service
from .vector_store import vector_store
import json
import logging

class RAGService:
    def __init__(self):
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def query(self, question: str, top_k: int = 4) -> List[Dict[str, Any]]:
        """
        Query the RAG system with a question and return relevant documents.

        Args:
            question: The question to answer
            top_k: Number of top results to return

        Returns:
            List of documents with text and metadata
        """
        try:
            # Use the vector store to perform similarity search
            results = self.vector_store.similarity_search(question, k=top_k)
            return results
        except Exception as e:
            logging.error(f"Error in RAG query: {e}")
            # Return mock results as fallback
            return [
                {
                    "text": f"Error occurred during search: {str(e)}. This is a fallback response.",
                    "metadata": {"chapter_id": "1", "section": "error-fallback"},
                    "score": 0.0
                }
            ]

    def generate_answer(self, question: str, context: List[Dict[str, Any]]) -> str:
        """
        Generate an answer based on the question and context.

        Args:
            question: The question to answer
            context: List of relevant documents

        Returns:
            Generated answer string
        """
        # In a real implementation, we would use an LLM to generate the answer
        # based on the question and provided context

        # For now, return a mock answer
        return f"Based on the context, here's an answer to your question: '{question}'. This is a mock response from the RAG system."

    def get_sources(self, context: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Extract source information from the context for citation.

        Args:
            context: List of relevant documents

        Returns:
            List of source citations
        """
        sources = []
        for doc in context:
            source = {
                "chapter_id": doc.get("metadata", {}).get("chapter_id"),
                "section": doc.get("metadata", {}).get("section"),
                "text_snippet": doc.get("text", "")[:100] + "..." if len(doc.get("text", "")) > 100 else doc.get("text", "")
            }
            sources.append(source)
        return sources

    def answer_question(self, question: str) -> Dict[str, Any]:
        """
        Main method to answer a question using the RAG approach.

        Args:
            question: The question to answer

        Returns:
            Dictionary with answer and sources
        """
        # Query the vector store for relevant documents
        context = self.query(question)

        # Generate the answer based on context
        answer = self.generate_answer(question, context)

        # Get source citations
        sources = self.get_sources(context)

        # Calculate confidence score based on similarity scores
        confidence_score = self._calculate_confidence(context)

        return {
            "answer": answer,
            "sources": sources,
            "context_used": [doc["text"] for doc in context],
            "confidence_score": confidence_score
        }

    def _calculate_confidence(self, context: List[Dict[str, Any]]) -> float:
        """
        Calculate confidence score based on the similarity scores of retrieved documents.

        Args:
            context: List of retrieved documents with scores

        Returns:
            Confidence score between 0 and 1
        """
        if not context:
            return 0.0

        # Calculate average of the top scores
        scores = [doc.get("score", 0.0) for doc in context]
        avg_score = sum(scores) / len(scores)

        # Normalize to 0-1 range
        return min(1.0, max(0.0, avg_score))

# Global instance
rag_service = RAGService()