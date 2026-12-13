from pypdf import PdfReader
from pathlib import Path


def load_pdf(file_path):
    """
    Extract text from a PDF page by page.
    Preserve document name and page number.
    """

    reader = PdfReader(file_path)

    documents = []

    file_name = Path(file_path).name

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            documents.append({
                "text": text.strip(),
                "metadata": {
                    "source": file_name,
                    "page": page_number
                }
            })

    return documents


def load_multiple_pdfs(file_paths):
    """
    Extract text from multiple PDF files.
    """

    all_documents = []

    for file_path in file_paths:

        documents = load_pdf(file_path)

        all_documents.extend(documents)

    return all_documents
