# ADR-0002: RAG Implementation with Section-Based Chunking

**Status**: Accepted
**Date**: 2025-12-25

## Context

The AI-Native Textbook requires a Retrieval-Augmented Generation (RAG) system that allows users to ask questions about textbook content and receive accurate, grounded responses. The system must work within free-tier constraints while providing precise, relevant answers with proper citations. The textbook content is organized into chapters with multiple sections.

## Decision

We will implement a RAG system using Qdrant vector store with section-based chunking strategy. Each chapter section will be treated as a separate chunk for embedding and retrieval. This approach provides optimal balance between retrieval granularity and token efficiency.

The system will use sentence-transformers for embedding generation and implement re-ranking for improved accuracy. Citation generation will be included to verify grounding in the textbook content.

## Alternatives Considered

- **Chapter-based Chunking**: More efficient token usage but less precise retrieval, potentially returning entire chapters when only specific sections are relevant
- **Paragraph-based Chunking**: Most granular retrieval but likely exceeds free-tier token limits and increases vector store costs
- **Sliding Window Chunking**: Overlapping chunks might provide better context continuity but would increase storage requirements and complexity

## Consequences

**Positive:**
- Precise retrieval allowing specific sections to be returned
- Good balance between accuracy and token efficiency
- Enables proper citation of specific textbook sections
- Supports the grounding requirement for accurate responses
- Maintains context boundaries at natural section breaks

**Negative:**
- More complex chunking logic compared to simple chapter-based approach
- Potential for missing cross-section context in responses
- Requires careful section boundary definition to maintain content coherence

## References

- plan.md: Technical context for RAG implementation
- research.md: RAG indexing strategy decision
- spec.md: Functional requirement FR-003 for grounded responses