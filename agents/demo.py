"""
Example demonstrating the AI agents working together
"""
import asyncio
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.src import AIAgents
from agents.src.personalization_agent import UserProfile


async def demonstrate_agents():
    """Demonstrate the AI agents working together"""
    print("AI Agents Demonstration")
    print("=" * 50)

    # Initialize the main AI agents coordinator
    ai_agents = AIAgents()

    # Create a sample user profile
    user_profile = UserProfile(
        user_id="demo_user_001",
        background="computer science student",
        interests=["AI", "robotics", "machine learning"],
        learning_style="visual",
        preferred_difficulty="intermediate",
        learning_goals=["understand robotics concepts", "implement AI systems"],
        progress_history={}
    )

    # Register the user profile with the personalization agent
    ai_agents.personalization_agent.register_user_profile(user_profile)

    # Sample chapter content
    sample_content = """
    Physical AI and Humanoid Robotics represent the cutting edge of robotics research,
    combining artificial intelligence with mechanical engineering to create machines
    that can interact with the physical world in human-like ways. The Robotic Nervous
    System (ROS 2) serves as the middleware that enables communication between different
    components of a robotic system. It provides services such as hardware abstraction,
    device drivers, libraries, and message-passing functionalities.
    """

    print("[BOOK] Original Chapter Content:")
    print(sample_content.strip())
    print()

    # 1. Apply personalization
    print("[TARGET] Applying Personalization...")
    personalized_content = await ai_agents.personalize_for_user(sample_content, "demo_user_001")
    print("Personalized Content:")
    print(personalized_content[:200] + "..." if len(personalized_content) > 200 else personalized_content)
    print()

    # 2. Generate Urdu translation
    print("[FLAG] Generating Urdu Translation...")
    urdu_translation = await ai_agents.translate_to_urdu(sample_content[:100])  # Shorter for demo
    print("Urdu Translation:")
    print(urdu_translation)
    print()

    # 3. Generate quiz
    print("[NOTE] Generating Quiz...")
    quiz_questions = await ai_agents.generate_quiz(sample_content, 2)  # Generate 2 questions
    print(f"Generated {len(quiz_questions)} quiz questions:")

    for i, question in enumerate(quiz_questions, 1):
        print(f"  Q{i}: {question.question_text}")
        if question.options:
            for j, option in enumerate(question.options, ord('A')):
                print(f"    {chr(j)}. {option}")
        print(f"  Correct Answer: {question.correct_answer}")
        print(f"  Explanation: {question.explanation}")
        print()

    # 4. Process entire chapter with all agents
    print("[ARROW] Processing Chapter with All Agents...")
    result = await ai_agents.process_chapter(sample_content, "demo_user_001")

    print("[CHECK] Chapter processing completed!")
    print(f"   - Original content length: {len(result['original_content'])} characters")
    print(f"   - Personalized content length: {len(result['personalized_content'])} characters")
    print(f"   - Urdu translation available: {len(result['urdu_translation']) > 0}")
    print(f"   - Quiz questions generated: {len(result['quiz'])}")


if __name__ == "__main__":
    print("Starting AI Agents Demonstration...\n")
    asyncio.run(demonstrate_agents())
    print("\n[SUCCESS] Demonstration completed successfully!")