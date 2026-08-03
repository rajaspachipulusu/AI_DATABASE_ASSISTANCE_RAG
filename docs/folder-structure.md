# Folder Structure

```
ai-database-assistant/
│
├── app.py
├── config.py
├── requirements.txt
│
├── database/
├── embeddings/
├── llm/
├── sql/
├── assistant/
├── docs/
└── tests/
```

---

## app.py

Application entry point.

Responsibilities

- Starts chatbot
- Accepts user input
- Displays AI output

---

## config.py

Stores project configuration.

Examples

- Database path
- Chroma path
- Ollama model
- Embedding model

Changing this file changes the entire application configuration.

---

## database/

Contains everything related to SQLite.

### create_database.py

Creates all database tables.

### seed_data.py

Populates the database with realistic enterprise data.

### company.db

SQLite database.

---

## embeddings/

Responsible for Retrieval-Augmented Generation.

### embedding_utils.py

Generates embeddings using Ollama.

### chroma_client.py

Creates ChromaDB connection.

### create_embeddings.py

Reads schema.

Creates embeddings.

Stores vectors.

### search_schema.py

Searches vector database.

Returns relevant tables.

---

## llm/

Responsible for all AI interactions.

### prompts.py

Creates prompts for the LLM.

### generate_sql.py

Generates SQL.

### repair_sql.py

Repairs invalid SQL.

### explain_results.py

Explains database results.

### memory.py

Stores conversation history.

---

## sql/

Responsible for SQL execution.

### execute.py

Runs SQL.

### validator.py

Blocks unsafe SQL.

### schema_reader.py

Reads SQLite schema.

---

## assistant/

Contains the AI pipeline.

### ai_assistant.py

Orchestrates the entire workflow.

---

## tests/

Unit tests.