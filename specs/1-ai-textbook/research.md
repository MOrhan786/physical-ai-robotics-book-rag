# Research: AI-Native Textbook for Physical AI & Humanoid Robotics

## Phase 0: Research and Unknown Resolution

### Decision: Chapter content generation approach
**Rationale**: Sequential generation allows for iterative improvement and quality control while maintaining accuracy. Each chapter can be reviewed and refined before proceeding to the next, ensuring consistency and quality across all 4 chapters.
**Alternatives considered**:
- Parallel generation: Faster but harder to maintain consistency and quality control
- Hybrid approach: Some parallel work but with sequential review cycles

### Decision: RAG indexing strategy
**Rationale**: Chunk per section approach provides optimal balance between granularity/accuracy and token efficiency for free-tier constraints. This allows precise retrieval while staying within token limits.
**Alternatives considered**:
- Chunk per chapter: More efficient token usage but less precise retrieval
- Chunk per paragraph: Most granular but likely exceeds free-tier token limits

### Decision: Personalization logic
**Rationale**: Stored user profile in Neon provides persistent personalization that enhances user experience across sessions while maintaining data consistency. This approach enables sophisticated personalization features.
**Alternatives considered**:
- Simple prompt-based: Simpler but no persistence across sessions
- Local storage: Client-side only, no cross-device persistence

### Decision: Urdu translation approach
**Rationale**: Client-side API call approach provides real-time translation with on-demand processing, optimizing free-tier token usage by only translating content as requested by users.
**Alternatives considered**:
- Pre-generated on load: Faster display but would require significant upfront token usage and storage

### Technology Research Findings

#### Docusaurus Implementation
- Docusaurus is well-suited for documentation-heavy applications like textbooks
- Supports custom components for interactive features
- Can be deployed on Vercel with minimal configuration
- Plugin ecosystem supports search, versioning, and other textbook features

#### FastAPI Backend
- FastAPI provides excellent performance and automatic API documentation
- Pydantic models ensure data validation
- Built-in support for async operations
- Easy integration with Neon database and Qdrant vector store

#### Qdrant Vector Store
- Supports free-tier deployment
- Python client library available
- Good integration with embedding models
- Efficient similarity search for RAG implementation

#### Better-Auth Integration
- Simple integration with web applications
- Supports various authentication methods
- Good security practices out of the box
- Works well with both frontend and backend

#### Urdu Translation Options
- OpenAI/Anthropic API support for translation
- Hugging Face transformers with Urdu language models
- Google Cloud Translation API (if within free-tier limits)
- Client-side processing to minimize server load

### Architecture Patterns

#### RAG Implementation
- Embedding generation using sentence-transformers
- Chunking strategy for optimal retrieval
- Re-ranking for improved accuracy
- Citation generation for grounding verification

#### Mobile-First Design
- Responsive design principles
- Progressive Web App capabilities
- Optimized asset loading
- Offline-capable features where possible

### Integration Considerations

#### Frontend-Backend Communication
- REST API with JSON for most operations
- WebSocket for real-time features if needed
- Proper error handling and fallbacks
- Rate limiting to respect free-tier constraints

#### Database Design
- Neon PostgreSQL for user profiles and progress tracking
- Proper indexing for performance
- Connection pooling for efficiency
- Data retention policies for free-tier compliance