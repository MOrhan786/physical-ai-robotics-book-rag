"""
Main AI Agents Module for the AI-Native Textbook
Coordinates the translation, personalization, and quiz generation agents
"""
import asyncio
import logging
from typing import Dict, Any, Optional
from .translation_agent import TranslationAgent, translate_content
from .personalization_agent import PersonalizationAgent, personalize_content
from .quiz_generator import QuizGenerator, generate_quiz

logger = logging.getLogger(__name__)


class AIAgents:
    """
    Main class that coordinates all AI agents for the textbook
    """

    def __init__(self):
        """
        Initialize all AI agents
        """
        self.translation_agent = TranslationAgent()
        self.personalization_agent = PersonalizationAgent()
        self.quiz_generator = QuizGenerator()

    async def process_chapter(self, chapter_content: str, user_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Process a chapter with all available AI agents
        """
        result = {
            "original_content": chapter_content,
            "personalized_content": chapter_content,
            "urdu_translation": "",
            "quiz": []
        }

        # Apply personalization if user ID is provided
        if user_id:
            result["personalized_content"] = await personalize_content(chapter_content, user_id)

        # Generate Urdu translation
        result["urdu_translation"] = await self.translation_agent.translate_chapter_content(chapter_content)

        # Generate quiz from content
        result["quiz"] = await generate_quiz(chapter_content, 5)  # Generate 5 questions

        return result

    async def translate_to_urdu(self, content: str) -> str:
        """
        Translate content to Urdu
        """
        return await self.translation_agent.translate_chapter_content(content)

    async def personalize_for_user(self, content: str, user_id: str) -> str:
        """
        Personalize content for a specific user
        """
        return await personalize_content(content, user_id)

    async def generate_quiz(self, content: str, num_questions: int = 5) -> Any:
        """
        Generate quiz from content
        """
        return await generate_quiz(content, num_questions)


# Singleton instance for use in the application
ai_agents = AIAgents()


async def process_chapter(chapter_content: str, user_id: Optional[str] = None) -> Dict[str, Any]:
    """
    Convenience function to process a chapter with all AI agents
    """
    return await ai_agents.process_chapter(chapter_content, user_id)


if __name__ == "__main__":
    # Example usage
    async def main():
        sample_content = """
        Physical AI and Humanoid Robotics represent the cutting edge of robotics research,
        combining artificial intelligence with mechanical engineering to create machines
        that can interact with the physical world in human-like ways. The Robotic Nervous
        System (ROS 2) serves as the middleware that enables communication between different
        components of a robotic system.
        """

        # Process the chapter with all AI agents
        result = await process_chapter(sample_content)

        print("Original Content:")
        print(result["original_content"][:200] + "...")
        print("\nUrdu Translation:")
        print(result["urdu_translation"][:200] + "...")
        print(f"\nGenerated {len(result['quiz'])} quiz questions")

    asyncio.run(main())