"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : embedding_utils.py

Description:
    Helper functions for embedding generation.

Author  : Rajas Pachipulusu
===============================================================================
"""

import ollama

from config import EMBEDDING_MODEL


def generate_embedding(text: str) -> list[float]:
    """
    Generates an embedding for the supplied text.
    """

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response["embeddings"][0]