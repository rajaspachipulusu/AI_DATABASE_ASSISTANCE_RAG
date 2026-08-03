"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : create_embeddings.py

Description:
    Reads the SQLite database schema, generates embeddings using
    Ollama, and stores them in ChromaDB.

Author  : Rajas Pachipulusu
===============================================================================
"""

from config import SCHEMA_COLLECTION

from embeddings.chroma_client import get_client
from embeddings.embedding_utils import generate_embedding

from sql.schema_reader import read_schema


def create_schema_embeddings() -> None:
    """
    Creates embeddings for each database table and stores them in ChromaDB.
    """

    # -------------------------------------------------------------------------
    # Connect to ChromaDB
    # -------------------------------------------------------------------------

    client = get_client()

    # -------------------------------------------------------------------------
    # Delete existing collection (if present)
    # This ensures fresh embeddings every time the script runs.
    # -------------------------------------------------------------------------

    try:
        client.delete_collection(SCHEMA_COLLECTION)
        print(f"Deleted existing collection: {SCHEMA_COLLECTION}")
    except Exception:
        print("No existing collection found. Creating a new one.")

    # -------------------------------------------------------------------------
    # Create a new collection
    # -------------------------------------------------------------------------

    collection = client.get_or_create_collection(
        name=SCHEMA_COLLECTION
    )

    # -------------------------------------------------------------------------
    # Read database schema
    # -------------------------------------------------------------------------

    schema = read_schema()

    # Every table starts with "Table:"
    tables = schema.split("\nTable:")

    document_count = 0

    # -------------------------------------------------------------------------
    # Generate embedding for each table
    # -------------------------------------------------------------------------

    for table in tables:

        table = table.strip()

        if not table:
            continue

        lines = table.splitlines()

        table_name = lines[0].strip()

        embedding = generate_embedding(table)

        collection.add(
            ids=[table_name],
            documents=[table],
            embeddings=[embedding],
            metadatas=[
                {
                    "table": table_name
                }
            ]
        )

        document_count += 1

        print(f"Embedded table: {table_name}")

    print("\n========================================================")
    print(f"Successfully stored {document_count} schema documents.")
    print("========================================================")


if __name__ == "__main__":
    create_schema_embeddings()