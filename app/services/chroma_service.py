import os
from typing import List

import chromadb
from dotenv import load_dotenv

from app.services.azure_openai_service import AzureOpenAIService


class ChromaDBManager:
    """
    ChromaDB vector store manager for banking policy RAG.

    This class:
    - Creates a persistent ChromaDB collection
    - Generates embeddings using Azure OpenAI text-embedding deployment
    - Indexes banking policy documents
    - Retrieves semantically relevant policy context
    """

    def __init__(
        self,
        ai_service: AzureOpenAIService | None = None,
        collection_name: str = "banking_policy_collection"
    ):
        load_dotenv()

        self.collection_name = collection_name
        self.persist_dir = os.getenv("CHROMA_PERSIST_DIR", "data/chroma")

        self.ai_service = ai_service or AzureOpenAIService()

        os.makedirs(self.persist_dir, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=self.persist_dir
        )

        self.collection = self.client.get_or_create_collection(
            name=self.collection_name
        )

        self.indexed_document_count = 0

    def index_documents(self, documents: List[str]):
        if not documents:
            print("No policy documents provided for ChromaDB indexing.")
            return

        ids = []
        embeddings = []
        metadatas = []
        valid_documents = []

        for index, document in enumerate(documents):
            document_id = f"policy_doc_{index + 1}"

            embedding = self.ai_service.generate_embedding(document)

            ids.append(document_id)
            embeddings.append(embedding)
            valid_documents.append(document)
            metadatas.append(
                {
                    "source": "banking_policy",
                    "document_index": index + 1
                }
            )

        self.collection.upsert(
            ids=ids,
            documents=valid_documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        self.indexed_document_count = len(valid_documents)

        print(
            f"Indexed {self.indexed_document_count} banking policy documents "
            "into ChromaDB vector store."
        )

    def semantic_search(self, query: str, top_k: int = 3) -> List[str]:
        try:
            query_embedding = self.ai_service.generate_embedding(query)

            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k
            )

            documents = results.get("documents", [])

            if documents and documents[0]:
                return documents[0]

        except Exception as error:
            print(f"ChromaDB semantic search fallback active: {error}")

        return [
            "No indexed documents found. Local fallback policy context used."
        ]

    def get_collection_count(self) -> int:
        try:
            return self.collection.count()
        except Exception:
            return self.indexed_document_count