from src.vector_store import load_vector_store


def retrieve_documents(query, k=5):

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    return results


def retrieve_comparison_documents():

    vector_store = load_vector_store()

    health_query = (
        "What medical and hospitalization expenses "
        "are covered under the Health Protector policy?"
    )

    motor_query = (
        "What third-party liability and owner-driver "
        "personal accident coverage is provided "
        "under the SBI Motor Act Only Private Car policy?"
    )

    health_results = vector_store.similarity_search(
        health_query,
        k=3,
        filter={
            "source": "individual-health-protector-policy-wordings.pdf"
        }
    )

    motor_results = vector_store.similarity_search(
        motor_query,
        k=3,
        filter={
            "source": "insurance_pdf.pdf"
        }
    )

    return health_results + motor_results