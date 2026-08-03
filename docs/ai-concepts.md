# AI Concepts Used

## RAG

Retrieval-Augmented Generation.

Instead of giving the entire schema to the LLM,
only the relevant tables are retrieved.

---

## Embeddings

Convert text into vectors.

Example

```
employees

↓

[0.23, -0.18, ...]
```

---

## Semantic Search

Search by meaning instead of exact keywords.

---

## ChromaDB

Stores vectors.

Performs nearest-neighbor search.

---

## Prompt Engineering

Creates structured prompts for SQL generation.

---

## Self-Healing SQL

If SQL execution fails,

SQLite Error

↓

LLM repairs SQL

↓

Execute again

---

## AI Pipeline

Every module has one responsibility.

Makes the application scalable.