# ADR-0004: On-Demand Urdu Translation with Client-Side Processing

**Status**: Accepted
**Date**: 2025-12-25

## Context

The AI-Native Textbook requires Urdu translation functionality to support diverse learners. The system must provide fast translation while optimizing for free-tier token usage and minimizing server load. The translation feature should be accessible with minimal delay to maintain user engagement.

## Decision

We will implement on-demand Urdu translation with client-side API calls that translate content in real-time when requested by users. Translation results will be cached temporarily to optimize repeated access. This approach provides real-time translation with on-demand processing, optimizing free-tier token usage by only translating content as requested by users.

The system will include proper caching mechanisms with expiration to balance performance and token usage.

## Alternatives Considered

- **Pre-generated Translation on Load**: Would provide faster display of translated content but require significant upfront token usage and storage for all possible translations
- **Server-Side Batch Translation**: Would allow more control but increase server processing load and potentially exceed free-tier limits
- **Hybrid Approach**: Pre-generate common translations but generate others on-demand would add complexity without significant benefit

## Consequences

**Positive:**
- Optimized free-tier token usage by only translating requested content
- Real-time translation capability for any content
- Reduced upfront processing and storage requirements
- Flexible translation for dynamic content
- Better resource allocation for actual usage patterns

**Negative:**
- Potential delay during initial translation requests
- Dependency on external translation APIs
- Need for proper caching strategies to maintain performance
- Possible increased latency during translation API calls

## References

- plan.md: Technical context for translation functionality
- research.md: Urdu translation approach decision
- spec.md: Functional requirement FR-004 for Urdu translation functionality