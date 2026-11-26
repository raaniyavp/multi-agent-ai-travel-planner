# Multi-Agent AI Travel Planner with RAG

An AI-powered Kerala travel assistant built using Python, Streamlit, LangChain, ChromaDB, Ollama, Hugging Face embeddings, and Tavily.

## Features
- AI travel chatbot
- Kerala destination recommendations
- Personalized itinerary planning
- Hotel assistance
- Retrieval-Augmented Generation (RAG)
- ChromaDB semantic search
- Tavily live web search
- Conversation memory
- Query rewriting and classification

## Technology Stack
- Python
- Streamlit
- LangChain
- ChromaDB
- Hugging Face Sentence Transformers
- Ollama (Llama 3.2:1B)
- Tavily

## Run Locally

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Configure your Tavily API key in `.env`.
5. Install Ollama and run `ollama pull llama3.2:1b`.
6. Start the application: `streamlit run app.py`
7. Open http://localhost:8501.

## Project Structure
- `agents/` - Specialized travel agents
- `rag/` - RAG pipeline
- `documents/` - Travel documents
- `memory/` - Conversation memory
- `tools/` - Supporting tools
- `app.py` - Streamlit application
- `config.py` - Configuration

## Future Improvements
- Real-time weather integration
- Interactive maps and route planning
- Expanded travel knowledge base

## Author
B.Tech - Artificial Intelligence and Data Science

**Project:** Multi-Agent AI Travel Planner with RAG
