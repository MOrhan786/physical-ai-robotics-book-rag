"""
Quiz Generator Agent for Auto-Generated Assessments
Implements the AI agent for generating quizzes from chapter content as specified in the constitution
"""
import asyncio
import logging
from typing import Dict, Any, List, Optional
import re
import json
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class QuizQuestion:
    """
    Data structure for quiz questions
    """
    question_id: str
    question_text: str
    question_type: str  # multiple_choice, true_false, short_answer
    options: Optional[List[str]] = None  # For multiple choice
    correct_answer: str = ""
    explanation: str = ""
    difficulty: str = "medium"  # easy, medium, hard


class QuizGenerator:
    """
    AI Agent responsible for generating quizzes from chapter content
    Creates auto-generated assessments based on educational material
    """

    def __init__(self):
        """
        Initialize the quiz generator
        """
        self.question_templates = self._load_question_templates()

    def _load_question_templates(self) -> Dict[str, List[str]]:
        """
        Load question templates for different types of content
        """
        return {
            "definition": [
                "What is the definition of {}?",
                "Define the term {}.",
                "Which of the following best describes {}?"
            ],
            "process": [
                "What is the correct order of steps for {}?",
                "How does the {} process work?",
                "Which step comes first in the {} procedure?"
            ],
            "concept": [
                "What is the main concept behind {}?",
                "How does {} relate to {}?",
                "What are the key components of {}?"
            ],
            "application": [
                "How would you apply {} in a real-world scenario?",
                "What is an example of {} in practice?",
                "When would you use {}?"
            ]
        }

    async def generate_quiz_from_content(self, content: str, num_questions: int = 5) -> List[QuizQuestion]:
        """
        Generate quiz questions from chapter content
        """
        logger.info(f"Generating {num_questions} quiz questions from content")

        # Extract key terms and concepts from content
        key_terms = await self._extract_key_terms(content)
        key_concepts = await self._extract_key_concepts(content)

        # Generate questions based on extracted terms and concepts
        questions = []
        all_terms = key_terms + key_concepts

        for i in range(min(num_questions, len(all_terms))):
            if i < len(key_terms):
                term = key_terms[i]
                question = await self._generate_question_for_term(term, content)
                if question:
                    questions.append(question)
            else:
                concept = key_concepts[i - len(key_terms)]
                question = await self._generate_question_for_concept(concept, content)
                if question:
                    questions.append(question)

        logger.info(f"Generated {len(questions)} quiz questions")

        return questions

    async def _extract_key_terms(self, content: str) -> List[str]:
        """
        Extract key terms from content using NLP techniques
        """
        # Simple approach: extract capitalized words, technical terms, etc.
        # In a real implementation, this would use more sophisticated NLP

        # Find capitalized words that look like technical terms
        capitalized_words = re.findall(r'\b[A-Z][a-z]+\b', content)
        # Filter for likely technical terms
        technical_terms = [word for word in capitalized_words
                          if len(word) > 3 and word.lower() not in
                          ['The', 'And', 'For', 'Are', 'But', 'Not', 'Use', 'Can', 'Will', 'Have']]

        # Remove duplicates while preserving order
        unique_terms = list(dict.fromkeys(technical_terms))

        return unique_terms[:20]  # Limit to top 20 terms

    async def _extract_key_concepts(self, content: str) -> List[str]:
        """
        Extract key concepts and topics from content
        """
        # Look for concepts mentioned in the content
        # This is a simplified approach - would be more sophisticated in practice

        concept_indicators = [
            r'concept of (\w+)',
            r'principle of (\w+)',
            r'idea of (\w+)',
            r'theory of (\w+)',
            r'framework for (\w+)',
            r'method for (\w+)',
            r'approach to (\w+)',
            r'technique of (\w+)',
            r'strategy for (\w+)',
            r'model of (\w+)'
        ]

        concepts = []
        for pattern in concept_indicators:
            matches = re.findall(pattern, content, re.IGNORECASE)
            concepts.extend(matches)

        # Remove duplicates while preserving order
        unique_concepts = list(dict.fromkeys(concepts))

        return unique_concepts[:10]  # Limit to top 10 concepts

    async def _generate_question_for_term(self, term: str, content: str) -> Optional[QuizQuestion]:
        """
        Generate a question for a specific term
        """
        try:
            # Determine question type based on term
            question_type = "multiple_choice"
            difficulty = "medium"

            # Select a template for this term type
            template = self.question_templates["definition"][0]
            question_text = template.format(term)

            # Generate options and correct answer
            # This would involve more sophisticated NLP in a real implementation
            options = [
                f"A definition of {term}",
                f"A process related to {term}",
                f"A concept similar to {term}",
                f"A technical specification of {term}"
            ]

            correct_answer = options[0]  # For definition questions, the first is often correct

            # Create explanation
            explanation = f"This question tests understanding of the term '{term}' as used in the chapter content."

            question = QuizQuestion(
                question_id=f"q_{len(content) % 1000}_{term.lower().replace(' ', '_')}",
                question_text=question_text,
                question_type=question_type,
                options=options,
                correct_answer=correct_answer,
                explanation=explanation,
                difficulty=difficulty
            )

            return question

        except Exception as e:
            logger.error(f"Error generating question for term {term}: {e}")
            return None

    async def _generate_question_for_concept(self, concept: str, content: str) -> Optional[QuizQuestion]:
        """
        Generate a question for a specific concept
        """
        try:
            # Determine question type based on concept
            question_type = "multiple_choice"
            difficulty = "medium"

            # Select a template for this concept type
            template = self.question_templates["concept"][0]
            question_text = template.format(concept)

            # Generate options and correct answer
            options = [
                f"The main idea behind {concept}",
                f"A secondary aspect of {concept}",
                f"An application of {concept}",
                f"A criticism of {concept}"
            ]

            correct_answer = options[0]  # The main idea is typically correct

            # Create explanation
            explanation = f"This question tests understanding of the concept '{concept}' as presented in the chapter."

            question = QuizQuestion(
                question_id=f"q_{len(content) % 1000}_{concept.lower().replace(' ', '_')}",
                question_text=question_text,
                question_type=question_type,
                options=options,
                correct_answer=correct_answer,
                explanation=explanation,
                difficulty=difficulty
            )

            return question

        except Exception as e:
            logger.error(f"Error generating question for concept {concept}: {e}")
            return None

    async def generate_quiz_json(self, content: str, num_questions: int = 5) -> str:
        """
        Generate quiz in JSON format
        """
        questions = await self.generate_quiz_from_content(content, num_questions)

        quiz_data = {
            "quiz_id": f"quiz_{len(content) % 1000}",
            "total_questions": len(questions),
            "questions": [
                {
                    "id": q.question_id,
                    "question": q.question_text,
                    "type": q.question_type,
                    "options": q.options,
                    "correct_answer": q.correct_answer,
                    "explanation": q.explanation,
                    "difficulty": q.difficulty
                } for q in questions
            ]
        }

        return json.dumps(quiz_data, indent=2)

    async def grade_quiz_response(self, question: QuizQuestion, user_answer: str) -> Dict[str, Any]:
        """
        Grade a user's quiz response
        """
        is_correct = user_answer.strip().lower() == question.correct_answer.strip().lower()

        result = {
            "question_id": question.question_id,
            "is_correct": is_correct,
            "correct_answer": question.correct_answer,
            "user_answer": user_answer,
            "explanation": question.explanation
        }

        return result


# Singleton instance for use in the application
quiz_generator = QuizGenerator()


async def generate_quiz(content: str, num_questions: int = 5) -> List[QuizQuestion]:
    """
    Convenience function to generate a quiz using the singleton generator
    """
    return await quiz_generator.generate_quiz_from_content(content, num_questions)


if __name__ == "__main__":
    # Example usage
    async def main():
        sample_content = """
        Physical AI and Humanoid Robotics represent the cutting edge of robotics research,
        combining artificial intelligence with mechanical engineering to create machines
        that can interact with the physical world in human-like ways. The Robotic Nervous
        System (ROS 2) serves as the middleware that enables communication between different
        components of a robotic system. It provides services such as hardware abstraction,
        device drivers, libraries, and message-passing functionalities. The Digital Twin
        concept involves creating a virtual representation of a physical robot that can be
        used for simulation, testing, and optimization. Gazebo and Unity are popular
        platforms for creating digital twins. The AI-Robot Brain (NVIDIA Isaac™) provides
        the computational framework for implementing artificial intelligence in robotic
        systems. Vision-Language-Action (VLA) models represent a new paradigm where robots
        can understand natural language commands and perform complex actions based on
        visual input.
        """

        questions = await quiz_generator.generate_quiz_from_content(sample_content, 3)
        print(f"Generated {len(questions)} quiz questions:")

        for i, question in enumerate(questions, 1):
            print(f"\nQ{i}: {question.question_text}")
            if question.options:
                for j, option in enumerate(question.options, 1):
                    print(f"  {j}. {option}")
            print(f"Correct Answer: {question.correct_answer}")
            print(f"Explanation: {question.explanation}")

    asyncio.run(main())