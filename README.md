# Insurance Policy Intelligence – RAG Assistant

An AI-powered insurance policy assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from insurance policy documents. It helps users retrieve policy information, understand coverage details, and compare multiple insurance policies using natural-language queries.

## Overview

Insurance policy documents are often lengthy and difficult to understand. This project uses Large Language Models (LLMs), vector embeddings, and semantic search to make insurance information easier to access.

The application processes PDF policy documents, retrieves relevant information using ChromaDB, and generates context-grounded answers using Google's Gemini 2.5 Flash model.

## Key Features

- **PDF Document Processing:** Extracts text from insurance policy PDFs.
- **Text Chunking:** Splits extracted text into smaller, overlapping chunks for effective retrieval.
- **Vector Embeddings:** Converts document chunks into numerical representations using Google's Gemini embedding model.
- **Vector Database:** Stores and retrieves document embeddings using ChromaDB.
- **Semantic Search:** Retrieves relevant policy information based on natural-language questions.
- **RAG-Based Question Answering:** Generates answers using retrieved document context.
- **Multi-Policy Comparison:** Retrieves information independently from multiple policy documents to support comparisons.
- **Source References:** Preserves document source and page metadata.
- **Retrieval Evaluation:** Evaluates retrieval performance using a set of test questions.
- **Interactive Interface:** Provides a Streamlit-based user interface.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini 2.5 Flash |
| Embedding Model | Gemini Embedding 001 |
| Framework | LangChain |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| Frontend | Streamlit |
| Environment Management | Python dotenv |
| Version Control | Git and GitHub |

## System Architecture

```text
Insurance Policy PDFs
        |
        v
   PDF Extraction
        |
        v
    Text Chunking
 (1000 characters,
  200 overlap)
        |
        v
  Gemini Embeddings
        |
        v
     ChromaDB
  (Vector Storage)
        |
        v
    User Question
        |
        v
 Semantic Retrieval
        |
        v
 Relevant Documents
        |
        v
   Gemini 2.5 Flash
        |
        v
 Grounded Answer
  with References
```

## Project Implementation

### 1. Document Processing
- Loaded two insurance policy PDF documents.
- Extracted text from 74 pages.
- Preserved source filenames and page numbers as metadata.

### 2. Text Chunking
- Split extracted text into chunks of 1,000 characters.
- Used an overlap of 200 characters to maintain contextual continuity.
- Generated 286 chunks.

### 3. Embedding and Vector Storage
- Generated embeddings using `gemini-embedding-001`.
- Stored document embeddings in a persistent ChromaDB collection named `insurance_policies`.
- Used batch processing to handle API rate limits during ingestion.

### 4. Retrieval and Answer Generation
- Retrieved the top 5 semantically relevant chunks for normal questions.
- Passed retrieved context to Gemini 2.5 Flash.
- Used prompt instructions to reduce unsupported answers and keep responses grounded in retrieved documents.

### 5. Multi-Policy Comparison
- Implemented separate retrieval for the health and motor insurance policies.
- Retrieved the top 3 relevant chunks from each policy using source metadata filters.
- Combined the retrieved context to support policy comparison.

## Project Structure

```text
insurance_policy_intelligence_project/
│
├── documents/
│   └── .gitkeep
│
├── src/
│   ├── __init__.py
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   └── ui.py
│
├── evaluation/
│   ├── test_questions.json
│   └── evaluate_rag.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/darsiakhil120-cell/insurance_policy_intelligence_project.git

cd insurance_policy_intelligence_project
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit your actual API key to GitHub.

### 6. Add the policy documents

Place the required insurance policy PDF files inside the `documents/` directory.

### 7. Run the application

```bash
streamlit run app.py
```

## Evaluation Results

The retrieval pipeline was evaluated using 19 test questions.

| Metric | Result |
|---|---:|
| Total Test Questions | 19 |
| Source Hit Rate | 100% |
| Page Hit Rate | 94.74% |

**Evaluation methodology:** Source hit rate measures whether the expected document was retrieved. Page hit rate measures whether the expected page was retrieved.

These are retrieval metrics and do not represent the factual accuracy of generated answers.

## Challenges and Solutions

### 1. Gemini API Rate Limits
**Challenge:** Initial bulk embedding generation resulted in HTTP 429 rate-limit errors.

**Solution:** Implemented batch-based ingestion with batches of 40 chunks and a 65-second pause between batches.

### 2. Multi-Document Retrieval
**Challenge:** General semantic retrieval did not consistently retrieve relevant information from both policies for comparison questions.

**Solution:** Implemented independent retrieval for each policy using metadata filters and combined the retrieved results.

### 3. Unsupported Answers
**Challenge:** Insurance policy questions require careful interpretation to avoid presenting unsupported coverage information.

**Solution:** Strengthened the LLM prompt to use retrieved document context and avoid unsupported assumptions, particularly when distinguishing third-party liability from own-damage coverage.

## Current Limitations

- The application currently uses the two configured insurance policy documents.
- Dynamic PDF uploading is not implemented.
- Retrieval evaluation does not independently measure generated-answer factual accuracy.
- The application has not yet been deployed as a production service.

## Future Improvements

- Implement dynamic PDF uploading and document ingestion.
- Improve answer-quality evaluation.
- Add support for more insurance policy formats.
- Implement authentication and user management.
- Deploy the application to a cloud platform.
- Explore agentic workflows for more advanced insurance-related tasks.

## Author

**Akhil**

B.Tech – Artificial Intelligence and Data Science, 2026

GitHub: https://github.com/darsiakhil120-cell
