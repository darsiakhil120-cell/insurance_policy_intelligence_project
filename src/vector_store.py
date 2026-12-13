
import os
import time
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_embeddings():

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY not found in .env file")

    return GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=GEMINI_API_KEY,
        batch_size=40
    )


def create_vector_store(chunks):

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="insurance_policies",
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )

    batch_size = 40

    for start in range(0, len(chunks), batch_size):

        batch = chunks[start:start + batch_size]

        vector_store.add_documents(documents=batch)

        print(
            f"Stored {min(start + batch_size, len(chunks))}"
            f" / {len(chunks)} chunks"
        )

        if start + batch_size < len(chunks):
            print("Waiting 65 seconds to respect API rate limits...")
            time.sleep(65)

    return vector_store


def load_vector_store():

    embeddings = get_embeddings()

    return Chroma(
        collection_name="insurance_policies",
        embedding_function=embeddings,
        persist_directory="chroma_db"
    )
