
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    texts = [doc["text"] for doc in documents]

    metadatas = [doc["metadata"] for doc in documents]

    chunks = text_splitter.create_documents(
        texts,
        metadatas=metadatas
    )

    return chunks
