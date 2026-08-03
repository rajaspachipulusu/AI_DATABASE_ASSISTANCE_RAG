"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : validator.py

Description:
    Performs basic validation before executing SQL.

Author  : Rajas Pachipulusu
===============================================================================
"""


def validate_sql(query: str) -> bool:
    """
    Allows only SELECT queries.
    """

    query = query.strip().lower()

    return query.startswith("select")