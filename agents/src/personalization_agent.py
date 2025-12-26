"""
Personalization Agent for User-Targeted Educational Content
Implements the AI agent for personalized content delivery based on user background
"""
import asyncio
import logging
from typing import Dict, Any, Optional, List
from dataclasses import dataclass
import json

logger = logging.getLogger(__name__)


@dataclass
class UserProfile:
    """
    Data structure for user profile information
    """
    user_id: str
    background: str  # Educational background, expertise level
    interests: List[str]
    learning_style: str  # Visual, auditory, kinesthetic, etc.
    preferred_difficulty: str  # Beginner, intermediate, advanced
    learning_goals: List[str]
    progress_history: Dict[str, Any]  # Track what user has learned


class PersonalizationAgent:
    """
    AI Agent responsible for personalizing educational content
    Adjusts content complexity, examples, and explanations based on user profile
    """

    def __init__(self):
        """
        Initialize the personalization agent
        """
        self.user_profiles = {}
        self.content_templates = self._load_content_templates()

    def _load_content_templates(self) -> Dict[str, Any]:
        """
        Load content templates for different user profiles and learning styles
        """
        return {
            "beginner": {
                "explanation_style": "detailed, step-by-step explanations with simple examples",
                "content_depth": "foundational concepts with clear definitions",
                "examples": "simple, relatable examples from everyday life"
            },
            "intermediate": {
                "explanation_style": "moderate detail with some technical explanations",
                "content_depth": "core concepts with practical applications",
                "examples": "technical examples with real-world applications"
            },
            "advanced": {
                "explanation_style": "concise, technical explanations assuming prior knowledge",
                "content_depth": "advanced concepts with cutting-edge research references",
                "examples": "complex examples from industry and research"
            }
        }

    def register_user_profile(self, profile: UserProfile):
        """
        Register or update a user profile
        """
        self.user_profiles[profile.user_id] = profile
        logger.info(f"User profile registered for user: {profile.user_id}")

    async def get_user_profile(self, user_id: str) -> Optional[UserProfile]:
        """
        Retrieve user profile by user ID
        """
        return self.user_profiles.get(user_id)

    async def personalize_content(self, content: str, user_id: str) -> str:
        """
        Personalize content based on user profile
        """
        user_profile = await self.get_user_profile(user_id)
        if not user_profile:
            logger.warning(f"No profile found for user: {user_id}")
            return content  # Return original content if no profile

        logger.info(f"Personalizing content for user: {user_id}")

        # Apply personalization based on user profile
        personalized_content = await self._apply_personalization(
            content, user_profile
        )

        return personalized_content

    async def _apply_personalization(self, content: str, profile: UserProfile) -> str:
        """
        Apply personalization logic to content based on user profile
        """
        # Adjust content based on preferred difficulty
        difficulty_template = self.content_templates.get(
            profile.preferred_difficulty,
            self.content_templates["intermediate"]
        )

        # Modify content complexity
        content = await self._adjust_complexity(content, difficulty_template)

        # Add relevant examples based on user background
        content = await self._add_contextual_examples(content, profile)

        # Adjust explanation style based on learning style
        content = await self._adjust_explanation_style(content, profile.learning_style)

        # Incorporate user interests where relevant
        content = await self._incorporate_interests(content, profile.interests)

        return content

    async def _adjust_complexity(self, content: str, template: Dict[str, str]) -> str:
        """
        Adjust content complexity based on template
        """
        # This would involve more sophisticated NLP in a real implementation
        # For now, we'll add contextual notes about complexity level
        adjusted_content = f"[Complexity: {template['content_depth']}] {content}"
        return adjusted_content

    async def _add_contextual_examples(self, content: str, profile: UserProfile) -> str:
        """
        Add relevant examples based on user background
        """
        if profile.background:
            content += f"\n\nNote: Content adapted for background in {profile.background}."
        return content

    async def _adjust_explanation_style(self, content: str, learning_style: str) -> str:
        """
        Adjust explanation style based on learning style
        """
        if learning_style.lower() == "visual":
            content += "\n\n[Visual learners: Consider drawing diagrams to understand this concept]"
        elif learning_style.lower() == "kinesthetic":
            content += "\n\n[Kinesthetic learners: Try to think of hands-on applications of this concept]"
        return content

    async def _incorporate_interests(self, content: str, interests: List[str]) -> str:
        """
        Incorporate user interests into the content where relevant
        """
        if interests:
            interests_str = ", ".join(interests[:3])  # Limit to first 3 interests
            content += f"\n\n[Relevant to interests: {interests_str}]"
        return content

    async def suggest_learning_path(self, user_id: str, available_chapters: List[str]) -> List[str]:
        """
        Suggest a personalized learning path based on user profile
        """
        user_profile = await self.get_user_profile(user_id)
        if not user_profile:
            # Default order if no profile
            return available_chapters

        # Simple logic: prioritize chapters that align with user interests
        # In a real implementation, this would be more sophisticated
        suggested_path = []

        for chapter in available_chapters:
            # Check if chapter title aligns with user interests
            chapter_lower = chapter.lower()
            if any(interest.lower() in chapter_lower for interest in user_profile.interests):
                suggested_path.insert(0, chapter)  # Higher priority
            else:
                suggested_path.append(chapter)  # Normal priority

        return suggested_path


# Singleton instance for use in the application
personalization_agent = PersonalizationAgent()


async def personalize_content(content: str, user_id: str) -> str:
    """
    Convenience function to personalize content using the singleton agent
    """
    return await personalization_agent.personalize_content(content, user_id)


if __name__ == "__main__":
    # Example usage
    async def main():
        # Create a sample user profile
        sample_profile = UserProfile(
            user_id="test_user_123",
            background="computer science",
            interests=["machine learning", "robotics", "AI"],
            learning_style="visual",
            preferred_difficulty="intermediate",
            learning_goals=["understand robotics", "implement AI systems"],
            progress_history={}
        )

        # Register the profile
        personalization_agent.register_user_profile(sample_profile)

        # Sample content to personalize
        sample_content = "Physical AI and Humanoid Robotics represent the cutting edge of robotics research, combining artificial intelligence with mechanical engineering to create machines that can interact with the physical world in human-like ways."

        # Personalize the content
        personalized = await personalization_agent.personalize_content(sample_content, "test_user_123")
        print(f"Original: {sample_content}")
        print(f"Personalized: {personalized}")

    asyncio.run(main())