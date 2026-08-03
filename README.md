# AI_DATABASE_ASSISTANCE_RAG
Learn how to build a production-ready Text-to-SQL AI Assistant from scratch using Python, RAG, ChromaDB, Ollama, SQLite, embeddings, semantic search, prompt engineering, and local LLMs.


# 🤖 Enterprise AI Database Assistant (RAG + Text-to-SQL)

> Build an AI-powered database assistant that converts natural language into SQL using Retrieval-Augmented Generation (RAG), ChromaDB, Ollama, and SQLite.

---

## 📖 Overview

This project demonstrates how to build a **production-style AI Database Assistant** that allows users to interact with a relational database using plain English.

Instead of writing SQL manually, users can ask questions like:

```
Show the top 10 highest-paid employees.
```

or

```
Which departments have the highest average salary?
```

The application automatically:

- Retrieves the most relevant database schema using semantic search
- Generates SQL using a Large Language Model (LLM)
- Validates the generated SQL
- Executes it on SQLite
- Repairs invalid SQL automatically (Self-Healing SQL)
- Explains the results in natural language

Everything runs **100% locally** using **Ollama**.

No OpenAI API.
No cloud services.
No internet required.

---

# 🎯 What You'll Learn

By completing this project you will understand:

- Retrieval-Augmented Generation (RAG)
- Embeddings
- Semantic Search
- ChromaDB
- Prompt Engineering
- Local LLMs
- SQLite
- Text-to-SQL
- SQL Validation
- Self-Healing SQL
- AI Pipelines
- Enterprise AI Architecture

---

# 🏗 Architecture

```

User Question
│
▼
Generate Question Embedding
│
▼
Search ChromaDB
│
▼
Retrieve Relevant Tables
│
▼
Build Prompt
│
▼
DeepSeek / Qwen / Gemma
│
▼
Generate SQL
│
▼
Validate SQL
│
▼
Execute SQLite
│
▼
SQL Error?
│
├──────────► Yes
│              │
│              ▼
│       Repair SQL
│              │
│              ▼
└──────── Execute Again
│
▼
Explain Results
│
▼
Final Answer

```

---

# 🚀 Features

- ✅ Local AI using Ollama
- ✅ Schema Embeddings
- ✅ Semantic Search
- ✅ ChromaDB Vector Database
- ✅ Text-to-SQL
- ✅ SQL Validation
- ✅ Automatic SQL Repair
- ✅ AI Generated Explanation
- ✅ Modular Architecture
- ✅ Production-style Folder Structure

---

# 📂 Project Structure

See

```

docs/folder-structure.md

```

for complete explanation.

---

# 📚 Documentation

| Document | Description |
|-----------|-------------|
| architecture.md | Overall system design |
| project-flow.md | End-to-end AI pipeline |
| execution-guide.md | Setup & execution |
| packages.md | Python packages explained |
| ai-concepts.md | AI concepts used |
| folder-structure.md | File-by-file explanation |

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Programming Language |
| SQLite | Relational Database |
| Ollama | Local LLM Runtime |
| DeepSeek / Gemma / Qwen | SQL Generation |
| ChromaDB | Vector Database |
| Nomic Embed Text | Embedding Model |

---

# ⭐ Project Flow

```

Natural Language
↓

Schema Retrieval (RAG)

↓

Prompt Engineering

↓

SQL Generation

↓

SQL Validation

↓

SQL Execution

↓

Self-Healing SQL

↓

Natural Language Explanation

```

---

# 📚 Example Questions

```

Show top 10 highest-paid employees.

```

```

Show average salary by department.

```

```

List active employees in Bangalore.

```

```

Show the top five clients by project budget.

```

```

Which employees have Python skills?

```

---

# 🎓 Skills Gained

After completing this project you will understand:

- RAG
- Embeddings
- Prompt Engineering
- Vector Databases
- ChromaDB
- SQL Generation
- AI Pipelines
- Self-Healing AI Systems
- Enterprise AI Architecture

---

# 🚀 Future Improvements

- Hybrid Search
- Conversation Memory
- Multi-Database Support
- Query Optimization
- Streaming Responses
- Web UI
- FastAPI Backend
- Authentication
- Query History

---

# 📄 License

MIT License
