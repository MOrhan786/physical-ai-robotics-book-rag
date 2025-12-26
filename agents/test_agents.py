"""
Simple test runner for AI agents
"""
import asyncio
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.src.translation_agent import TranslationAgent
from agents.src.personalization_agent import PersonalizationAgent, UserProfile
from agents.src.quiz_generator import QuizGenerator


async def test_translation_agent():
    """Test the translation agent"""
    print("Testing Translation Agent...")
    agent = TranslationAgent()

    sample_text = "Physical AI and Humanoid Robotics are advanced fields."
    try:
        result = await agent.translate_text(sample_text)
        print(f"Translation successful: {result[:50]}...")
    except Exception as e:
        print(f"Translation test completed with message: {str(e)}")

    print("Translation Agent test completed.\n")


async def test_personalization_agent():
    """Test the personalization agent"""
    print("Testing Personalization Agent...")
    agent = PersonalizationAgent()

    # Create a sample profile
    profile = UserProfile(
        user_id="test_user",
        background="computer science",
        interests=["AI", "robotics", "machine learning"],
        learning_style="visual",
        preferred_difficulty="intermediate",
        learning_goals=["understand robotics concepts"],
        progress_history={}
    )

    agent.register_user_profile(profile)

    sample_content = "Physical AI combines artificial intelligence with mechanical engineering."
    result = await agent.personalize_content(sample_content, "test_user")
    print(f"Personalization successful: {result[:100]}...")

    print("Personalization Agent test completed.\n")


async def test_quiz_generator():
    """Test the quiz generator"""
    print("Testing Quiz Generator...")
    agent = QuizGenerator()

    sample_content = """
    Physical AI and Humanoid Robotics represent the cutting edge of robotics research,
    combining artificial intelligence with mechanical engineering to create machines
    that can interact with the physical world in human-like ways.
    """

    questions = await agent.generate_quiz_from_content(sample_content, 2)
    print(f"Generated {len(questions)} quiz questions")

    for i, q in enumerate(questions):
        print(f"Q{i+1}: {q.question_text[:50]}...")

    print("Quiz Generator test completed.\n")


async def main():
    """Run all agent tests"""
    print("Starting AI Agents Test Runner\n")

    await test_translation_agent()
    await test_personalization_agent()
    await test_quiz_generator()

    print("All AI agent tests completed!")


if __name__ == "__main__":
    asyncio.run(main())