# """
# ===============================================================================
# Project : Enterprise Text-to-SQL AI Assistant

# File    : app.py

# Description:
#     Main entry point for the Enterprise AI Database Assistant.

# Flow:
#     User Question
#             ↓
#     Retrieve Relevant Schema (RAG)
#             ↓
#     Build Prompt
#             ↓
#     Generate SQL
#             ↓
#     Validate SQL
#             ↓
#     Execute SQL
#             ↓
#     Repair SQL (if needed)
#             ↓
#     Explain Results

# Author  : Rajas Pachipulusu
# ===============================================================================
# """

# from embeddings.search_schema import search_schema

# from llm.prompts import build_sql_prompt
# from llm.generate_sql import generate_sql
# from llm.repair_sql import repair_sql
# from llm.explain_results import explain_results

# from sql.validator import validate_sql
# from sql.execute import execute_sql


# def print_separator():
#     """Prints a separator line."""

#     print("=" * 80)


# def main():
#     """
#     Starts the Enterprise AI Database Assistant.
#     """

#     print_separator()
#     print("🤖 Enterprise AI Database Assistant")
#     print("Type 'exit' to quit.")
#     print_separator()

#     while True:

#         question = input("\nAsk: ").strip()

#         if question.lower() in ["exit", "quit"]:
#             print("\nGoodbye!")
#             break

#         try:

#             # ============================================================
#             # Step 1 : Retrieve Relevant Schema
#             # ============================================================

#             schema_documents = search_schema(question)

#             # ============================================================
#             # Step 2 : Build Prompt
#             # ============================================================

#             prompt = build_sql_prompt(
#                 question,
#                 schema_documents
#             )

#             # ============================================================
#             # Step 3 : Generate SQL
#             # ============================================================

#             sql = generate_sql(prompt)

#             print("\nGenerated SQL")
#             print("-" * 80)
#             print(sql)

#             # ============================================================
#             # Step 4 : Validate SQL
#             # ============================================================

#             if not validate_sql(sql):

#                 print("\n❌ SQL blocked by validator.")
#                 continue

#             # ============================================================
#             # Step 5 : Execute SQL
#             # ============================================================

#             max_attempts = 2

#             for attempt in range(max_attempts):

#                 try:

#                     columns, rows = execute_sql(sql)

#                     break

#                 except Exception as error:

#                     print("\nExecution Error")
#                     print("-" * 80)
#                     print(error)

#                     if attempt == max_attempts - 1:
#                         raise

#                     print("\nAttempting AI SQL Repair...")

#                     sql = repair_sql(
#                         question=question,
#                         original_sql=sql,
#                         sqlite_error=str(error),
#                         schema=prompt
#                     )

#                     print("\nRepaired SQL")
#                     print("-" * 80)
#                     print(sql)

#             # ============================================================
#             # Step 6 : Display Database Results
#             # ============================================================

#             print("\nDatabase Results")
#             print("-" * 80)

#             if not rows:

#                 print("No records found.")

#             else:

#                 print(columns)

#                 for row in rows[:20]:
#                     print(row)

#                 if len(rows) > 20:
#                     print(f"\nShowing first 20 of {len(rows)} rows.")

#             # ============================================================
#             # Step 7 : AI Explanation
#             # ============================================================

#             print("\nAI Explanation")
#             print("-" * 80)

#             explanation = explain_results(
#                 question=question,
#                 columns=columns,
#                 rows=rows
#             )

#             print(explanation)

#         except KeyboardInterrupt:

#             print("\n\nApplication terminated.")
#             break

#         except Exception as error:

#             print("\nUnexpected Error")
#             print("-" * 80)
#             print(error)


# if __name__ == "__main__":
#     main()


"""
===============================================================================
Enterprise AI Database Assistant
===============================================================================
"""

from assistant.ai_assistant import AIAssistant


def main():

    assistant = AIAssistant()

    print("=" * 80)
    print("Enterprise AI Database Assistant")
    print("=" * 80)

    while True:

        question = input("\nAsk: ")

        if question.lower() in ["exit", "quit"]:

            break

        try:

            response = assistant.ask(question)

            print("\nGenerated SQL")
            print("-" * 80)
            print(response["sql"])

            print("\nDatabase Result")
            print("-" * 80)

            print(response["columns"])

            for row in response["rows"][:20]:
                print(row)

            print("\nAI Explanation")
            print("-" * 80)

            print(response["explanation"])

        except Exception as error:

            print(error)


if __name__ == "__main__":

    main()