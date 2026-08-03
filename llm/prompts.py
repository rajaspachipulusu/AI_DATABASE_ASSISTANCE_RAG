"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : prompts.py

Description:
    Builds prompts for SQL generation.

Author  : Rajas Pachipulusu
===============================================================================
"""


def build_sql_prompt(question: str, schema_documents: list[dict]) -> str:
    """
    Builds the prompt sent to the LLM.
    """

    schema = ""

    for document in schema_documents:

        schema += document["schema"]
        schema += "\n\n"

    prompt = f"""
You are an expert SQLite developer.

Your job is to convert natural language into SQLite SQL.

Database Schema

{schema}

Rules

1. Generate ONLY SQLite SQL.
2. Do NOT explain.
3. Do NOT use Markdown.
4. Do NOT use ```sql```.
5. Return ONLY the SQL statement.
6. Use only tables and columns shown above.

User Question

{question}
"""

    return prompt