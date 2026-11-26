
import shutil
from pathlib import Path

from langchain_chroma import Chroma
from rag.document_loader import load_and_split_documents
from rag.embeddings import embeddings


def create_vector_store():

    # Remove old database because the embedding model has changed
    database_path = Path("chroma_db")

    if database_path.exists():
        shutil.rmtree(database_path)
        print("Old vector database removed.")

    # Load and split travel documents
    chunks = load_and_split_documents()

    if not chunks:
        print("No documents available!")
        return None

    # Create a fresh ChromaDB database
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="kerala_travel",
        persist_directory=str(database_path)
    )

    print("Vector database created successfully!")
    print("Total chunks stored:", len(chunks))

    return vector_store


if __name__ == "__main__":
    create_vector_store()
