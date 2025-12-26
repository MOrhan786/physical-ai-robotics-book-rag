"""
Simple test to verify AI agent structure without loading heavy models
"""
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_agent_structure():
    """Test that agent classes can be imported and instantiated"""
    print("Testing AI Agent Structure...")

    # Test Translation Agent structure
    try:
        from agents.src.translation_agent import TranslationAgent
        print("[OK] TranslationAgent class imported successfully")

        # Create instance without loading model (this will use fallback)
        agent = TranslationAgent(model_name="test_model")  # This won't actually load
        print("[OK] TranslationAgent instance created")

        # Test personalization agent
        from agents.src.personalization_agent import PersonalizationAgent, UserProfile
        print("[OK] PersonalizationAgent and UserProfile imported successfully")

        p_agent = PersonalizationAgent()
        print("[OK] PersonalizationAgent instance created")

        # Test quiz generator
        from agents.src.quiz_generator import QuizGenerator, QuizQuestion
        print("[OK] QuizGenerator and QuizQuestion imported successfully")

        q_agent = QuizGenerator()
        print("[OK] QuizGenerator instance created")

        # Test main coordinator
        from agents.src import AIAgents
        print("[OK] AIAgents imported successfully")

        main_agent = AIAgents()
        print("[OK] AIAgents instance created")

        print("\n[OK] All AI agent structures are working correctly!")
        return True

    except Exception as e:
        print(f"[ERROR] Error testing agent structure: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_basic_functionality():
    """Test basic functionality without external dependencies"""
    print("\nTesting Basic Functionality...")

    try:
        from agents.src.personalization_agent import PersonalizationAgent, UserProfile

        # Create personalization agent
        agent = PersonalizationAgent()

        # Create a sample profile
        profile = UserProfile(
            user_id="test_user_123",
            background="computer science",
            interests=["AI", "robotics"],
            learning_style="visual",
            preferred_difficulty="intermediate",
            learning_goals=["understand robotics"],
            progress_history={}
        )

        agent.register_user_profile(profile)
        print("[OK] User profile registered successfully")

        # Test content personalization with simple fallback
        sample_content = "Physical AI combines artificial intelligence with mechanical engineering."
        # Note: _apply_personalization is async, so we'll just check it exists
        assert hasattr(agent, '_apply_personalization')
        print("[OK] Personalization function exists")

        # Test quiz generation structure
        from agents.src.quiz_generator import QuizQuestion
        question = QuizQuestion(
            question_id="test_q1",
            question_text="What is Physical AI?",
            question_type="multiple_choice",
            options=["AI in robotics", "Medical AI", "Financial AI", "Game AI"],
            correct_answer="AI in robotics",
            explanation="Physical AI refers to AI in robotics context"
        )
        print("[OK] QuizQuestion structure works")

        print("[OK] All basic functionality tests passed!")
        return True

    except Exception as e:
        print(f"[ERROR] Error in basic functionality test: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print("Starting AI Agents Structure Test\n")

    success1 = test_agent_structure()
    success2 = test_basic_functionality()

    if success1 and success2:
        print("\n[SUCCESS] All tests passed! AI agents are properly structured.")
    else:
        print("\n[FAILURE] Some tests failed.")