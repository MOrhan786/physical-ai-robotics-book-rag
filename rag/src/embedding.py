from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np

class EmbeddingService:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize the embedding service with a pre-trained model.
        Using 'all-MiniLM-L6-v2' which is a lightweight model suitable for sentence embeddings.
        """
        self.model = SentenceTransformer(model_name)

    def encode(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of texts.

        Args:
            texts: List of text strings to encode

        Returns:
            List of embedding vectors (each as a list of floats)
        """
        embeddings = self.model.encode(texts)
        # Convert to list of lists for JSON serialization
        return [embedding.tolist() for embedding in embeddings]

    def encode_single(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.

        Args:
            text: Text string to encode

        Returns:
            Embedding vector as a list of floats
        """
        return self.encode([text])[0]

    def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate cosine similarity between two embeddings.

        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector

        Returns:
            Cosine similarity score between 0 and 1
        """
        emb1 = np.array(embedding1)
        emb2 = np.array(embedding2)

        # Normalize the embeddings
        emb1_norm = emb1 / np.linalg.norm(emb1)
        emb2_norm = emb2 / np.linalg.norm(emb2)

        # Calculate cosine similarity
        similarity = np.dot(emb1_norm, emb2_norm)

        # Ensure the result is between 0 and 1
        return float(max(0, min(1, (similarity + 1) / 2)))

# Global instance
embedding_service = EmbeddingService()