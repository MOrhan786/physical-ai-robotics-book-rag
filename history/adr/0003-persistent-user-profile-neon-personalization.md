# ADR-0003: Persistent User Profile with Neon Database for Personalization

**Status**: Accepted
**Date**: 2025-12-25

## Context

The AI-Native Textbook requires personalization features that adapt content based on user background and learning progress. Users need to save their progress, receive personalized recommendations, and have a consistent experience across sessions. The system must work within free-tier constraints while providing persistent user state.

## Decision

We will implement persistent user profiles stored in Neon PostgreSQL database with JSON fields for storing user background information and personalization preferences. User progress tracking will be implemented with separate entities to maintain detailed learning history. This approach provides persistent personalization that enhances user experience across sessions while maintaining data consistency.

The system will include proper indexing for performance and connection pooling for efficiency within free-tier constraints.

## Alternatives Considered

- **Simple Prompt-based Personalization**: Simpler implementation but no persistence across sessions, limiting the personalization effectiveness
- **Client-side Storage Only**: Local storage approach would be client-specific with no cross-device persistence
- **External User Management Service**: Would add complexity and potential cost beyond free-tier constraints

## Consequences

**Positive:**
- Persistent personalization across sessions and devices
- Detailed user progress tracking for adaptive learning
- Consistent user experience across different access points
- Proper data validation and consistency through database constraints
- Support for complex personalization logic based on detailed user profiles

**Negative:**
- Additional database storage and connection requirements
- More complex data management and privacy considerations
- Need for proper data retention policies to comply with free-tier limits
- Additional complexity for data synchronization and backup

## References

- plan.md: Technical context for Neon database usage
- research.md: Personalization logic decision
- data-model.md: User and UserProgress entity definitions
- spec.md: Functional requirement FR-005 for personalized content delivery