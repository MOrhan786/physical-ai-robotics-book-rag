from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any
import os
from dotenv import load_dotenv
from .embedding import embedding_service

load_dotenv()

class VectorStore:
    def __init__(self):
        # Initialize Qdrant client
        self.client = QdrantClient(
            url=os.getenv("QDRANT_URL", "http://localhost:6333"),
            api_key=os.getenv("QDRANT_API_KEY")
        )

        # Define collection name
        self.collection_name = os.getenv("QDRANT_COLLECTION_NAME", "textbook_content")

        # Create collection if it doesn't exist
        self._create_collection()

    def _create_collection(self):
        """Create the collection for storing textbook content vectors"""
        try:
            # Check if collection exists
            self.client.get_collection(self.collection_name)
        except:
            # Create collection if it doesn't exist
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(
                    size=384,  # Size for sentence-transformers all-MiniLM-L6-v2
                    distance=models.Distance.COSINE
                )
            )

    def chunk_text(self, text: str, chunk_size: int = 512, overlap: int = 50) -> List[str]:
        """
        Chunk text into smaller pieces for better retrieval.

        Args:
            text: The text to chunk
            chunk_size: Maximum size of each chunk
            overlap: Number of characters to overlap between chunks

        Returns:
            List of text chunks
        """
        if len(text) <= chunk_size:
            return [text]

        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size

            # If this is not the last chunk, try to break at a sentence boundary
            if end < len(text):
                # Look for a good breaking point (sentence or paragraph end)
                temp_end = end
                while temp_end < len(text) and temp_end > start + chunk_size // 2:
                    if text[temp_end] in '.!?':
                        end = temp_end + 1
                        break
                    temp_end += 1
                else:
                    # If no good breaking point found, just break at chunk_size
                    end = start + chunk_size

            chunks.append(text[start:end])
            start = end - overlap if end - overlap > start else end

            # Handle case where we're near the end
            if start >= len(text):
                break

        return chunks

    def add_texts(self, texts: List[str], metadatas: List[Dict[str, Any]] = None, ids: List[str] = None):
        """Add texts to the vector store"""
        if ids is None:
            import uuid
            ids = [str(uuid.uuid4()) for _ in range(len(texts))]

        if metadatas is None:
            metadatas = [{}] * len(texts)

        # Generate embeddings using the embedding service
        embeddings = embedding_service.encode(texts)

        self.client.upsert(
            collection_name=self.collection_name,
            points=models.Batch(
                ids=ids,
                vectors=embeddings,
                payloads=[{"text": text, "metadata": meta} for text, meta in zip(texts, metadatas)]
            )
        )

    def add_chapter_content(self, chapter_id: str, title: str, content: str, module: str):
        """
        Add chapter content to the vector store with proper chunking.

        Args:
            chapter_id: Unique identifier for the chapter
            title: Chapter title
            content: Full chapter content
            module: Module identifier (ROS2, GazeboUnity, etc.)
        """
        # Chunk the content
        chunks = self.chunk_text(content)

        # Prepare metadata for each chunk
        metadatas = []
        for i, chunk in enumerate(chunks):
            metadata = {
                "chapter_id": chapter_id,
                "chapter_title": title,
                "module": module,
                "chunk_index": i,
                "total_chunks": len(chunks)
            }
            metadatas.append(metadata)

        # Generate unique IDs for each chunk
        ids = [f"{chapter_id}_chunk_{i}" for i in range(len(chunks))]

        # Add to vector store
        self.add_texts(chunks, metadatas, ids)

    def similarity_search(self, query: str, k: int = 4) -> List[Dict[str, Any]]:
        """Perform similarity search"""
        # Generate embedding for the query
        query_embedding = embedding_service.encode_single(query)

        # Perform search
        search_results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_embedding,
            limit=k
        )

        # Format results
        results = []
        for result in search_results:
            results.append({
                "text": result.payload["text"],
                "metadata": result.payload["metadata"],
                "score": result.score
            })

        return results

    def delete_collection(self):
        """Delete the collection"""
        self.client.delete_collection(self.collection_name)

# Global instance
vector_store = VectorStore()