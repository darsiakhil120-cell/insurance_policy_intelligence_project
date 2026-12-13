
import json
from pathlib import Path

from src.retriever import retrieve_documents
from src.llm import generate_answer


BASE_DIR = Path(__file__).resolve().parent.parent

QUESTIONS_FILE = BASE_DIR / "evaluation" / "test_questions.json"
RESULTS_FILE = BASE_DIR / "evaluation" / "evaluation_results.json"


def evaluate_rag():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as file:
        questions = json.load(file)

    results = []

    source_hits = 0
    page_hits = 0

    print(f"Starting evaluation of {len(questions)} questions...\n")

    for item in questions:

        question_id = item["id"]
        question = item["question"]
        expected_sources = item["expected_sources"]

        print(f"Evaluating Question {question_id}: {question}")

        try:

            retrieved_documents = retrieve_documents(question, k=5)

            answer = generate_answer(
                question,
                retrieved_documents
            )

            retrieved_sources = [
                {
                    "document": doc.metadata.get("source", "Unknown"),
                    "page": doc.metadata.get("page", "Unknown")
                }
                for doc in retrieved_documents
            ]

            source_found = any(
                expected["document"] == retrieved["document"]
                for expected in expected_sources
                for retrieved in retrieved_sources
            )

            page_found = any(
                expected["document"] == retrieved["document"]
                and expected["page"] == retrieved["page"]
                for expected in expected_sources
                for retrieved in retrieved_sources
            )

            if source_found:
                source_hits += 1

            if page_found:
                page_hits += 1

            results.append({
                "id": question_id,
                "question": question,
                "expected_answer": item["expected_answer"],
                "generated_answer": answer,
                "expected_sources": expected_sources,
                "retrieved_sources": retrieved_sources,
                "source_hit": source_found,
                "page_hit": page_found
            })

            print("Source hit:", source_found)
            print("Page hit:", page_found)
            print("Evaluation completed.\n")

        except Exception as error:

            print(f"Error evaluating question {question_id}: {error}\n")

            results.append({
                "id": question_id,
                "question": question,
                "error": str(error),
                "source_hit": False,
                "page_hit": False
            })

    total = len(questions)

    source_accuracy = (source_hits / total) * 100
    page_accuracy = (page_hits / total) * 100

    summary = {
        "total_questions": total,
        "source_hits": source_hits,
        "page_hits": page_hits,
        "source_retrieval_accuracy": round(source_accuracy, 2),
        "page_retrieval_accuracy": round(page_accuracy, 2)
    }

    output = {
        "summary": summary,
        "results": results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(output, file, indent=4, ensure_ascii=False)

    print("\n========== EVALUATION SUMMARY ==========")
    print("Total questions:", total)
    print("Source hits:", source_hits)
    print("Page hits:", page_hits)
    print("Source retrieval accuracy:", round(source_accuracy, 2), "%")
    print("Page retrieval accuracy:", round(page_accuracy, 2), "%")
    print("\nResults saved to:", RESULTS_FILE)


if __name__ == "__main__":
    evaluate_rag()
