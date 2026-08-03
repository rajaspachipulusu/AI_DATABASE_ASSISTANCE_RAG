"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : ai_assistant.py

Description:
    Implements the complete AI assistant workflow including:

    - Schema Retrieval
    - Prompt Building
    - SQL Generation
    - SQL Validation
    - SQL Execution
    - SQL Repair
    - Result Explanation

Author  : Rajas Pachipulusu
===============================================================================
"""

from embeddings.search_schema import search_schema

from llm.prompts import build_sql_prompt
from llm.generate_sql import generate_sql
from llm.repair_sql import repair_sql
from llm.explain_results import explain_results

from sql.execute import execute_sql
from sql.validator import validate_sql


class AIAssistant:
    """
    Enterprise AI Database Assistant.
    """

    def __init__(self):

        self.max_attempts = 2

    def ask(self, question: str) -> dict:
        """
        Executes the complete AI pipeline.

        Returns a dictionary containing:

        - SQL
        - Columns
        - Rows
        - AI Explanation
        """

        # ------------------------------------------------------------
        # Retrieve Schema
        # ------------------------------------------------------------

        schema_documents = search_schema(question)

        # ------------------------------------------------------------
        # Prompt
        # ------------------------------------------------------------

        prompt = build_sql_prompt(
            question,
            schema_documents
        )

        # ------------------------------------------------------------
        # SQL Generation
        # ------------------------------------------------------------

        sql = generate_sql(prompt)

        if not validate_sql(sql):

            raise ValueError("Unsafe SQL generated.")

        # ------------------------------------------------------------
        # Execute SQL
        # ------------------------------------------------------------

        for attempt in range(self.max_attempts):

            try:

                columns, rows = execute_sql(sql)

                break

            except Exception as error:

                if attempt == self.max_attempts - 1:
                    raise

                sql = repair_sql(

                    question=question,

                    original_sql=sql,

                    sqlite_error=str(error),

                    schema=prompt

                )

        # ------------------------------------------------------------
        # Explain Result
        # ------------------------------------------------------------

        explanation = explain_results(

            question,

            columns,

            rows

        )

        return {

            "question": question,

            "sql": sql,

            "columns": columns,

            "rows": rows,

            "explanation": explanation

        }