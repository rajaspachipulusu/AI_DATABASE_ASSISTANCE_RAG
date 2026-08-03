"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : execute.py

Description:
    Executes SQL queries against the SQLite database.

Author  : Rajas Pachipulusu
===============================================================================
"""

import sqlite3

from config import DATABASE_PATH


def execute_sql(query: str):
    """
    Executes the supplied SQL query.

    Returns:
        tuple[list[str], list[tuple]]

        columns : Column names
        rows    : Query results
    """

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    cursor.execute(query)

    rows = cursor.fetchall()

    columns = [column[0] for column in cursor.description] \
        if cursor.description else []

    connection.close()

    return columns, rows