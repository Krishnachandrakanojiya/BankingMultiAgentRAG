from app.services.blob_service import BlobStorageConnector
from app.services.chroma_service import ChromaDBManager
from app.services.sql_service import DataConnector


def test_sql_connector_returns_transactions():
    connector = DataConnector()

    transactions = connector.get_customer_transactions("CUST1001")

    assert len(transactions) >= 1
    assert transactions[0].customer_id == "CUST1001"


def test_blob_connector_loads_policy_documents():
    blob = BlobStorageConnector()

    documents = blob.load_all_policy_documents()

    assert len(documents) >= 1


def test_chroma_indexes_and_searches_documents():
    blob = BlobStorageConnector()
    documents = blob.load_all_policy_documents()

    chroma = ChromaDBManager()
    chroma.index_documents(documents)

    results = chroma.semantic_search("loan eligibility credit score")

    assert len(results) >= 1