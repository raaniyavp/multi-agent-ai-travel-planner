
import os
from dotenv import load_dotenv

load_dotenv()

# Select AI provider: ollama (local) or groq (cloud)
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

# API keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Model settings
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


def get_chat_model(temperature=0):
    """Return the selected language model."""

    if AI_PROVIDER == "groq":
        if not GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY not found. Check your environment settings."
            )

        from langchain_groq import ChatGroq

        return ChatGroq(
            model=GROQ_MODEL,
            temperature=temperature,
            api_key=GROQ_API_KEY
        )

    elif AI_PROVIDER == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=OLLAMA_MODEL,
            temperature=temperature
        )

    else:
        raise ValueError(
            "Invalid AI_PROVIDER. Choose 'ollama' or 'groq'."
        )


