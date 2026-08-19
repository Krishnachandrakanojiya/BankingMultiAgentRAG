from app.services.blob_service import BlobStorageConnector
from app.services.chroma_service import ChromaDBManager
from app.services.sql_service import DataConnector


def test_sql_service_returns_customer_and_transactions():
    connector = DataConnector()

    customer = connector.get_customer_profile("CUST1001")
    transactions = connector.get_customer_transactions("CUST1001")

    assert customer.customer_id == "CUST1001"
    assert len(transactions) > 0


def test_blob_service_returns_policy_documents():
    blob = BlobStorageConnector()

    documents = blob.load_all_policy_documents()

    assert len(documents) == 4


def test_chroma_service_semantic_search():
    chroma = ChromaDBManager()

    documents = [
        "Loan eligibility requires income and credit score review.",
        "Fraud policy requires high-value transaction review.",
        "Support policy requires customer clarification."
    ]

    chroma.index_documents(documents)

    results = chroma.semantic_search("loan credit score")

    assert len(results) > 0