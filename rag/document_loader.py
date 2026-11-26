
import re
from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_and_split_documents(folder_path="documents"):

    documents = []
    folder = Path(folder_path)

    if not folder.exists():
        print("Documents folder not found!")
        return []

    for file_path in folder.iterdir():

        if file_path.suffix.lower() == ".txt":

            text = file_path.read_text(encoding="utf-8")

            # Find actual numbered destination headings
            matches = list(re.finditer(
                r"(?m)^\s*\d+\.\s+[A-Z][A-Z\s&'-]*\s*$",
                text
            ))

            # Keep only destination sections, not the guide title
            for index, match in enumerate(matches):

                start = match.start()

                if index + 1 < len(matches):
                    end = matches[index + 1].start()
                else:
                    end = len(text)

                section = text[start:end].strip()

                if section:
                    documents.append(
                        Document(
                            page_content=section,
                            metadata={"source": str(file_path)}
                        )
                    )

        elif file_path.suffix.lower() == ".pdf":

            reader = PdfReader(file_path)

            for page_number, page in enumerate(reader.pages):

                text = page.extract_text()

                if text:
                    documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": str(file_path),
                                "page": page_number + 1
                            }
                        )
                    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    chunks = load_and_split_documents()

    print("Total chunks created:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(f"\n--- CHUNK {index} ---")
        print(chunk.page_content)
        print("Metadata:", chunk.metadata)
