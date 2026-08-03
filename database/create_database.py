"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : create_database.py

Description:
    Creates the SQLite database by executing the SQL statements present in
    schema.sql.

Author  : Rajas Pachipulusu
===============================================================================
"""

from pathlib import Path
import sqlite3


# ---------------------------------------------------------------------------
# File Paths
# ---------------------------------------------------------------------------

CURRENT_DIRECTORY = Path(__file__).resolve().parent

DATABASE_PATH = CURRENT_DIRECTORY / "company.db"

SCHEMA_PATH = CURRENT_DIRECTORY / "schema.sql"


def create_database() -> None:
    """
    Creates the SQLite database by executing schema.sql.

    Returns:
        None
    """

    print("Creating database...")

    with sqlite3.connect(DATABASE_PATH) as connection:

        cursor = connection.cursor()

        with open(SCHEMA_PATH, "r", encoding="utf-8") as schema_file:
            schema = schema_file.read()

        cursor.executescript(schema)

        connection.commit()

    print("Database created successfully.")


if __name__ == "__main__":
    create_database()