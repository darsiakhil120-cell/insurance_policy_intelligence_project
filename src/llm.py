
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_llm():

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY not found in .env file")

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GEMINI_API_KEY,
        temperature=0
    )

    return llm


def generate_answer(query, retrieved_documents):

    llm = get_llm()

    context = ""

    for doc in retrieved_documents:

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        context += f"""
Source: {source}
Page: {page}
Content:
{doc.page_content}

"""

    prompt = f"""
You are an Insurance Policy Intelligence Assistant.

Answer the user's question using ONLY the provided insurance policy context.

Instructions:
1. Do not invent information.
2. If the answer is not available in the context, clearly say so.
3. Explain insurance terms in simple language.
4. Include the source document name and page number.
5. If multiple policies provide different information, distinguish them clearly.

Insurance Policy Context:
{context}

User Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content
