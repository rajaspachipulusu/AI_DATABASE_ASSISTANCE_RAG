"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : chroma_client.py

Description:
    Creates and manages the ChromaDB client.

Author  : Rajas Pachipulusu
===============================================================================
"""

import chromadb

from config import CHROMA_PATH, SCHEMA_COLLECTION


def get_client():
    """
    Returns the ChromaDB persistent client.
    """

    return chromadb.PersistentClient(path=str(CHROMA_PATH))


def get_collection():
    """
    Returns the schema collection.
    """

    client = get_client()

    return client.get_or_create_collection(
        name=SCHEMA_COLLECTION
    )