"""
Simple end-to-end test for RAG + SQL generation.
"""

from embeddings.search_schema import search_schema
from llm.prompts import build_sql_prompt
from llm.generate_sql import generate_sql


while True:

    question = input("\nAsk: ")

    if question.lower() == "exit":
        break

    schema = search_schema(question)

    prompt = build_sql_prompt(question, schema)

    print("\nPrompt")
    print("=" * 80)
    print(prompt)

    sql = generate_sql(prompt)

    print("\nGenerated SQL")
    print("=" * 80)
    print(sql)