
from langchain_chroma import Chroma
from rag.embeddings import embeddings


vector_store = Chroma(
    collection_name="kerala_travel",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)


def retrieve_documents(query, k=4):

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    documents = []

    # Maximum distance allowed
    score_threshold = 1.10

    print("\nRETRIEVAL SCORES:")

    for document, score in results:

        print(f"\nDistance: {score}")

        if score <= score_threshold:
            print("Status: Relevant")
            documents.append(document)

        else:
            print("Status: Filtered out")

    return documents


if __name__ == "__main__":

    question = "What are the famous attractions in Munnar?"

    documents = retrieve_documents(question, k=4)

    print("\nRETRIEVED DOCUMENTS:")

    for index, document in enumerate(documents, start=1):

        print(f"\nDocument {index}:")
        print(document.page_content)
