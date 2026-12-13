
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
Instructions:
1. Answer using ONLY the provided insurance policy context.
2. Do not invent information or assume benefits.
3. If the answer is not available in the context, clearly say so.
4. Explain insurance terms in simple language.
5. Include the source document name and page number.
6. If multiple policies provide different information, distinguish them clearly.
7. The SBI document is a Motor Act Only policy.
8. Describe its third-party liability and owner-driver personal accident coverage.
9. Do NOT claim that the SBI policy covers accidental damage to the insured vehicle.
10. Do NOT interpret general introductory wording as proof of an insurance benefit.
11. If a coverage benefit is not explicitly established in the provided context, state that it cannot be confirmed.

Insurance Policy Context:
{context}

User Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    content = response.content

    if isinstance(content, list):
        return "\n".join(
            item.get("text", "")
            for item in content
            if isinstance(item, dict)
        )

    return content
