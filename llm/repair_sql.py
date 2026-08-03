"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : repair_sql.py

Description:
    Repairs SQL statements using SQLite execution errors.

Author  : Rajas Pachipulusu
===============================================================================
"""

import ollama

from config import LLM_MODEL


def repair_sql(
    question: str,
    original_sql: str,
    sqlite_error: str,
    schema: str
) -> str:
    """
    Uses the LLM to repair an invalid SQL query.
    """

    prompt = f"""
You are an expert SQLite developer.

The SQL below failed.

Database Schema

{schema}

User Question

{question}

Generated SQL

{original_sql}

SQLite Error

{sqlite_error}

Instructions

1. Fix the SQL.
2. Return ONLY SQL.
3. No explanation.
4. No markdown.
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