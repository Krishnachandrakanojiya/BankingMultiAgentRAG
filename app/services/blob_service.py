import os
from io import BytesIO
from typing import Dict, List

from PyPDF2 import PdfReader
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv


class BlobStorageConnector:
    """
    Azure Blob Storage connector for banking policy documents.

    Supports TXT and PDF policy document ingestion. If Azure Blob Storage is
    unavailable, the connector uses local fallback policy text.
    """

    SUPPORTED_EXTENSIONS = (".txt", ".pdf")

    def __init__(self, connection_string: str = "", container_name: str = ""):
        load_dotenv()

        self.connection_string = connection_string or os.getenv(
            "BLOB_CONNECTION_STRING",
            ""
        )

        self.container_name = container_name or os.getenv(
            "BLOB_CONTAINER_NAME",
            "banking-policies"
        )

        self.blob_service_client = None

        self.local_policy_documents: Dict[str, str] = {
            "loan_policy.txt": (
                "Loan eligibility requires stable income, acceptable credit score, "
                "verified repayment capacity, and debt-to-income assessment."
            ),
            "fraud_policy.txt": (
                "High-value international transactions, unusual merchant activity, "
                "and rapid transaction velocity should be reviewed for fraud risk."
            ),
            "risk_policy.txt": (
                "Banking risk assessment must include compliance risk, operational risk, "
                "credit risk, and customer impact."
            ),
            "support_policy.txt": (
                "Premium customers should receive priority support. Vague customer issues "
                "should be clarified with a simple follow-up question."
            )
        }

        self._initialize_blob_client()

    def _initialize_blob_client(self):
        """
        Initialize Azure Blob Service client from the configured connection string.
        Falls back to local policy documents if client initialization fails.
        """

        try:
            if self.connection_string:
                self.blob_service_client = BlobServiceClient.from_connection_string(
                    self.connection_string
                )
        except Exception as error:
            print(f"Azure Blob client fallback active: {error}")
            self.blob_service_client = None

    def list_documents(self) -> List[str]:
        """
        List supported banking policy documents from Azure Blob Storage.

        Returns
        -------
        List[str]
            Names of supported policy documents with .txt or .pdf extension.
        """

        try:
            if self.blob_service_client:
                container_client = self.blob_service_client.get_container_client(
                    self.container_name
                )

                return [
                    blob.name
                    for blob in container_client.list_blobs()
                    if blob.name.lower().endswith(self.SUPPORTED_EXTENSIONS)
                ]

        except Exception as error:
            print(f"Azure Blob list fallback active: {error}")

        return list(self.local_policy_documents.keys())

    def download_document_text(self, document_name: str) -> str:
        """
        Download and extract text from a policy document.

        Supports:
        - TXT documents using UTF-8 decoding
        - PDF documents using PyPDF2 text extraction

        Parameters
        ----------
        document_name : str
            Name of the policy document in Azure Blob Storage.

        Returns
        -------
        str
            Extracted document text.
        """

        try:
            if self.blob_service_client:
                blob_client = self.blob_service_client.get_blob_client(
                    container=self.container_name,
                    blob=document_name
                )

                data = blob_client.download_blob().readall()

                if document_name.lower().endswith(".pdf"):
                    return self.extract_pdf_text(data)

                if document_name.lower().endswith(".txt"):
                    return data.decode("utf-8")

        except Exception as error:
            print(
                f"Azure Blob download fallback active for {document_name}: {error}"
            )

        return self.local_policy_documents.get(document_name, "")

    def load_all_policy_documents(self) -> List[str]:
        """
        Load all supported policy documents from Azure Blob Storage.

        Returns
        -------
        List[str]
            Extracted text from all supported policy documents.
        """

        documents = []

        for document_name in self.list_documents():
            text = self.download_document_text(document_name)

            if text:
                documents.append(text)

        if documents:
            return documents

        return list(self.local_policy_documents.values())

    @staticmethod
    def extract_pdf_text(pdf_bytes: bytes) -> str:
        """
        Extract text from PDF bytes using PyPDF2.

        Parameters
        ----------
        pdf_bytes : bytes
            Raw PDF file content.

        Returns
        -------
        str
            Extracted text from all readable PDF pages.
        """

        reader = PdfReader(BytesIO(pdf_bytes))
        pages = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(pages)