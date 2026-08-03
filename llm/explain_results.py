"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : explain_results.py

Description:
    Converts SQL query results into a natural language explanation.

Author  : Rajas Pachipulusu
===============================================================================
"""

import ollama

from config import LLM_MODEL


def explain_results(question: str,
                    columns: list[str],
                    rows: list[tuple]) -> str:
    """
    Generates a human-readable explanation of SQL results.
    """

    prompt = f"""
User Question

{question}

Columns

{columns}

Rows

{rows}

Explain the results in simple English.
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

    return response["message"]["content"]