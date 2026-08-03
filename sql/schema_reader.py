"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : schema_reader.py

Description:
    Reads the SQLite database schema dynamically and formats it into
    a human-readable representation.

Author  : Rajas Pachipulusu
===============================================================================
"""

import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent.parent / "database" / "company.db"


def get_tables(cursor) -> list[str]:
    """
    Returns all table names from the SQLite database.
    """

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        ORDER BY name;
    """)

    return [row[0] for row in cursor.fetchall()]


def get_columns(cursor, table_name: str) -> list[tuple]:
    """
    Returns column information for a table.
    """

    cursor.execute(f"PRAGMA table_info({table_name});")

    return cursor.fetchall()


def read_schema() -> str:
    """
    Reads the database schema and returns a formatted string.
    """

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()

    schema = []

    tables = get_tables(cursor)

    for table in tables:

        schema.append(f"\nTable: {table}")

        columns = get_columns(cursor, table)

        for column in columns:

            column_name = column[1]
            data_type = column[2]

            schema.append(f"    {column_name} ({data_type})")

    connection.close()

    return "\n".join(schema)


if __name__ == "__main__":

    print(read_schema())