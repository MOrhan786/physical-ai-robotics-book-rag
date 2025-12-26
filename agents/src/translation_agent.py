"""
Translation Agent for Urdu Translation of Chapter Content
Implements the AI agent for one-click Urdu translation as specified in the constitution
"""
import asyncio
import logging
from typing import Dict, Any, Optional
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
import torch

logger = logging.getLogger(__name__)


class TranslationAgent:
    """
    AI Agent responsible for translating chapter content to Urdu
    Uses transformer models for accurate translation while maintaining educational context
    """

    def __init__(self, model_name: str = "Helsinki-NLP/opus-mt-en-ur"):
        """
        Initialize the translation agent with a pre-trained model
        """
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self.translation_pipeline = None
        self._load_model()

    def _load_model(self):
        """
        Load the translation model and tokenizer
        """
        try:
            self.translation_pipeline = pipeline(
                "translation",
                model=self.model_name,
                tokenizer=self.model_name
            )
            logger.info(f"Translation model {self.model_name} loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load translation model: {e}")
            # Fallback to a simpler approach if model loading fails
            self.translation_pipeline = None

    async def translate_text(self, text: str) -> str:
        """
        Translate English text to Urdu
        """
        if not text:
            return ""

        try:
            if self.translation_pipeline:
                # Limit text length to avoid model limitations
                max_length = 512
                if len(text) > max_length:
                    # Split text into chunks and translate each chunk
                    chunks = [text[i:i+max_length] for i in range(0, len(text), max_length)]
                    translated_chunks = []

                    for chunk in chunks:
                        result = self.translation_pipeline(chunk)
                        translated_chunks.append(result[0]['translation_text'])

                    return " ".join(translated_chunks)
                else:
                    result = self.translation_pipeline(text)
                    return result[0]['translation_text']
            else:
                # Fallback: return original text with note
                logger.warning("Translation model not available, returning original text")
                return f"[Translation unavailable] {text}"
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return f"[Translation error occurred] {text}"

    async def translate_chapter_content(self, chapter_content: str) -> str:
        """
        Translate entire chapter content to Urdu
        Maintains formatting and educational context
        """
        logger.info("Starting chapter translation to Urdu")

        # Split content into paragraphs to maintain structure
        paragraphs = chapter_content.split('\n\n')
        translated_paragraphs = []

        for paragraph in paragraphs:
            if paragraph.strip():
                translated = await self.translate_text(paragraph.strip())
                translated_paragraphs.append(translated)
            else:
                translated_paragraphs.append(paragraph)  # Preserve empty lines

        result = '\n\n'.join(translated_paragraphs)
        logger.info("Chapter translation completed")

        return result

    async def batch_translate(self, texts: list) -> list:
        """
        Translate multiple texts efficiently
        """
        results = []
        for text in texts:
            translated = await self.translate_text(text)
            results.append(translated)
        return results


# Singleton instance for use in the application
translation_agent = TranslationAgent()


async def translate_content(text: str) -> str:
    """
    Convenience function to translate content using the singleton agent
    """
    return await translation_agent.translate_text(text)


if __name__ == "__main__":
    # Example usage
    async def main():
        content = "Physical AI and Humanoid Robotics represent the cutting edge of robotics research, combining artificial intelligence with mechanical engineering to create machines that can interact with the physical world in human-like ways."
        translated = await translation_agent.translate_text(content)
        print(f"Original: {content}")
        print(f"Translated: {translated}")

    asyncio.run(main())