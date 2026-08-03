"""
===============================================================================
Project : Enterprise Text-to-SQL AI Assistant

File    : config.py

Description:
    Stores application-wide configuration.

Author  : Rajas Pachipulusu
===============================================================================
"""

from pathlib import Path

# =============================================================================
# Paths
# =============================================================================

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "database" / "company.db"

CHROMA_PATH = BASE_DIR / "chroma_db"

# =============================================================================
# Ollama Models
# =============================================================================

LLM_MODEL = "qwen3:8b"

EMBEDDING_MODEL = "nomic-embed-text"

# =============================================================================
# Chroma Collection
# =============================================================================

SCHEMA_COLLECTION = "database_schema"