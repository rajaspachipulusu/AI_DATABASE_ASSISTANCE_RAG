"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : generate_sql.py

Description:
    Uses Ollama to generate SQL from a prompt.

Author  : Rajas Pachipulusu
===============================================================================
"""

import ollama

from config import LLM_MODEL


def generate_sql(prompt: str) -> str:
    """
    Generates SQL using the configured LLM.
    """

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()