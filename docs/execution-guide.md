# Setup

## Clone

```bash
git clone <repository>
```

---

## Create Virtual Environment

```bash
python -m venv .venv
```

---

## Activate

Mac/Linux

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Download Ollama

Install Ollama.

---

## Pull Models

```bash
ollama pull nomic-embed-text
```

```bash
ollama pull qwen2.5:7b
```

or

```bash
ollama pull deepseek-r1:7b
```

---

## Create Database

```bash
python database/create_database.py
```

---

## Seed Data

```bash
python database/seed_data.py
```

---

## Create Embeddings

```bash
python -m embeddings.create_embeddings
```

---

## Run Application

```bash
python app.py
```

---

# Sample Questions

Show top 10 highest-paid employees.

Show average salary by department.

Show cloud projects.

List active employees in Bangalore.

Show top clients by project budget.

---

# What You Will Learn

By executing the project, you will gain hands-on experience with:

- SQLite
- ChromaDB
- Embeddings
- Semantic Search
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Text-to-SQL
- Local LLMs
- AI Pipelines
- Enterprise AI Application Design

You will also understand how modern AI assistants combine retrieval, reasoning, and database execution to answer natural language questions over structured data.