"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : search_schema.py

Description:
    Searches the embedded database schema using semantic search.

Author  : Rajas Pachipulusu
===============================================================================
"""

from embeddings.chroma_client import get_collection
from embeddings.embedding_utils import generate_embedding


def search_schema(question: str, top_k: int = 3) -> list[dict]:
    """
    Searches the schema collection and returns the most relevant tables.
    """

    collection = get_collection()

    question_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    schema_documents = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):

        schema_documents.append(
            {
                "table": metadata["table"],
                "schema": document,
                "distance": distance
            }
        )

    return schema_documents


if __name__ == "__main__":

    while True:

        question = input("\nAsk: ")

        if question.lower() in ["exit", "quit"]:
            break

        results = search_schema(question)

        print("\nRelevant Tables")
        print("-" * 60)

        for result in results:

            print(f"\nTable : {result['table']}")
            print(f"Distance : {result['distance']:.4f}")
            print(result["schema"])