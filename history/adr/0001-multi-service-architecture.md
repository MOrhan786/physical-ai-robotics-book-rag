# ADR-0001: Multi-Service Architecture with Clean Separation of Concerns

**Status**: Accepted
**Date**: 2025-12-25

## Context

The AI-Native Textbook for Physical AI & Humanoid Robotics requires a scalable, maintainable architecture that supports multiple distinct functional areas: textbook content delivery, RAG-based AI interactions, user authentication and personalization, and specialized AI agents. The system must work within free-tier constraints while providing a mobile-friendly experience.

## Decision

We will implement a multi-service architecture with the following distinct services:

- **Backend Service**: FastAPI-based API service handling authentication, user management, and business logic
- **Website Service**: Docusaurus-based frontend for textbook presentation and user interaction
- **RAG Service**: Specialized service for vector storage, embedding, and retrieval-augmented generation
- **Agents Service**: Specialized AI services for translation, personalization, and content generation

This approach provides clear separation of concerns with each service having focused responsibilities.

## Alternatives Considered

- **Monolithic Architecture**: Single application handling all concerns would simplify deployment but reduce maintainability and make it harder to scale individual components
- **Two-Service Architecture**: Backend and Frontend only, with RAG and agents integrated into backend would reduce complexity but create tight coupling between different functional domains
- **Microservice Architecture**: More granular services for each specific function would provide maximum flexibility but increase operational complexity beyond what's needed

## Consequences

**Positive:**
- Clear separation of concerns improves maintainability
- Each service can be developed and deployed independently
- Services can be scaled independently based on demand
- Technology choices can be optimized per service domain
- Team members can work on different services without conflicts
- Free-tier resource allocation can be optimized per service

**Negative:**
- More complex deployment and infrastructure management
- Network communication overhead between services
- Potential consistency challenges across services
- More complex local development setup

## References

- plan.md: Project structure section
- research.md: Technology research findings
- data-model.md: Entity relationships