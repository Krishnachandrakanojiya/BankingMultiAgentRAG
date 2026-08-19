from app.models.banking_models import DataGatheringResult
from app.services.azure_openai_service import AzureOpenAIService
from app.services.blob_service import BlobStorageConnector
from app.services.chroma_service import ChromaDBManager
from app.services.sql_service import DataConnector


class EnhancedDataGathererAgent:
    def __init__(
        self,
        data_connector: DataConnector,
        blob_connector: BlobStorageConnector,
        chroma_manager: ChromaDBManager,
        ai_service: AzureOpenAIService
    ):
        self.name = "Enhanced_Data_Gatherer"
        self.data_connector = data_connector
        self.blob_connector = blob_connector
        self.chroma_manager = chroma_manager
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are a banking data gathering specialist. "
                "Retrieve customer profile, Azure SQL transactions, and "
                "relevant banking policy context from ChromaDB RAG."
            )
        )

    async def analyze(self, customer_id: str, query: str) -> DataGatheringResult:
        customer_profile = self.data_connector.get_customer_profile(customer_id)
        transactions = self.data_connector.get_customer_transactions(customer_id)

        policy_documents = self.blob_connector.load_all_policy_documents()

        self.chroma_manager.index_documents(policy_documents)

        policy_context = self.chroma_manager.semantic_search(
            query=query,
            top_k=3
        )

        return DataGatheringResult(
            customer_profile=customer_profile,
            transactions=transactions,
            policy_context=policy_context,
            source_summary=(
                "Customer profile and transactions retrieved through Azure SQL "
                "DataConnector. Policy documents loaded from Azure Blob Storage "
                "or local fallback. Policy context retrieved from ChromaDB vector search."
            )
        )