# Implementation Plan: AI-Native Textbook for Physical AI & Humanoid Robotics

**Branch**: `1-ai-textbook` | **Date**: 2025-12-25 | **Spec**: [link to spec](../spec.md)
**Input**: Feature specification from `/specs/1-ai-textbook/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Developing a fully AI-native, interactive, intelligent textbook that teaches the complete Physical AI & Humanoid Robotics domain as a full educational book. The product will consist of exactly 4 comprehensive chapters, a RAG-based chatbot for Q&A, user authentication, personalization features, and Urdu translation capability. The implementation will follow a phased approach with content generation, frontend setup, backend services, and integration phases.

## Technical Context

**Language/Version**: Python 3.11, JavaScript/TypeScript for frontend, Node.js for Docusaurus
**Primary Dependencies**: FastAPI, Docusaurus, Qdrant, Neon, Better-Auth, OpenAI/Anthropic API, Transformers
**Storage**: Neon PostgreSQL for user data, Qdrant for vector storage
**Testing**: pytest, Jest for frontend
**Target Platform**: Web application with mobile-friendly UI
**Project Type**: Web application with frontend/backend separation
**Performance Goals**: <200ms p95 for API responses, <2s for page loads, <10s for Urdu translation
**Constraints**: Must work within free-tier limits of Qdrant and Neon, mobile-friendly, <45 min total reading time
**Scale/Scope**: Single textbook application supporting multiple concurrent users

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Mission-driven education**: All 4 chapters will be comprehensive and suitable for RAG grounding (RESOLVED: Chapter structure defined in data model)
- **AI-native design**: Deep integration of personalization, summaries, quizzes, and grounded responses (RESOLVED: API contracts include chat and personalization endpoints)
- **Simplicity and speed**: Clean UI, fast loading, mobile-friendly, minimal dependencies (RESOLVED: Docusaurus frontend with optimized architecture)
- **Free-tier viability**: Must work entirely on Qdrant + Neon free tiers (RESOLVED: Data models and architecture designed for free-tier constraints)
- **Accuracy and grounding**: Chatbot responses must be strictly based on book content via RAG (RESOLVED: RAG service and API contracts ensure grounding)
- **Modularity**: Clean folder structure with /backend, /website, /rag, /agents separation (RESOLVED: Project structure implemented as planned)

## Project Structure

### Documentation (this feature)

```text
specs/1-ai-textbook/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/
│   ├── services/
│   ├── api/
│   └── main.py
└── tests/

website/
├── src/
│   ├── components/
│   ├── pages/
│   └── services/
└── tests/

rag/
├── src/
│   ├── embedding.py
│   ├── vector_store.py
│   └── rag_service.py
└── tests/

agents/
├── src/
│   ├── translation_agent.py
│   ├── personalization_agent.py
│   └── quiz_generator.py
└── tests/
```

**Structure Decision**: Multi-project structure with clear separation of concerns. Backend handles API and business logic, website contains Docusaurus frontend, rag handles vector storage and retrieval, and agents contain specialized AI functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |