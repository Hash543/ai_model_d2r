"""Configuration management for D2R AI Assistant."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration."""

    # Paths
    BASE_DIR = Path(__file__).parent
    DATA_DIR = BASE_DIR / "data"
    CHROMA_DIR = os.getenv("CHROMA_PERSIST_DIRECTORY", str(BASE_DIR / "chroma_db"))

    # D2R Website
    D2R_BASE_URL = "https://d2r.world/zh-TW"
    D2R_RUNEWORDS_URL = f"{D2R_BASE_URL}/runewords"
    D2R_ITEMS_URL = f"{D2R_BASE_URL}/items"
    D2R_RUNES_URL = f"{D2R_BASE_URL}/runes"

    # LLM Settings
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama2")

    # Embedding Model
    EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

    # ChromaDB
    COLLECTION_NAME = "d2r_knowledge"

    @classmethod
    def ensure_directories(cls):
        """Create necessary directories if they don't exist."""
        cls.DATA_DIR.mkdir(exist_ok=True)
        Path(cls.CHROMA_DIR).mkdir(exist_ok=True)

    @classmethod
    def validate(cls):
        """Validate configuration."""
        if cls.LLM_PROVIDER == "openai" and not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY is required when using OpenAI. "
                "Please set it in .env file or use LLM_PROVIDER=ollama for local LLM."
            )

# Ensure directories exist
Config.ensure_directories()
