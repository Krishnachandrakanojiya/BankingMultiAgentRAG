import os
from dataclasses import dataclass
from typing import List

from dotenv import load_dotenv
from openai import AzureOpenAI


@dataclass
class LocalChatAgent:
    name: str
    instructions: str
    framework: str = "Microsoft Semantic Kernel ChatCompletionAgent fallback"

    async def get_response(self, prompt: str) -> str:
        return (
            f"{self.name} processed the request using local deterministic "
            "analysis because Azure OpenAI ChatCompletionAgent is not active."
        )


class AzureOpenAIService:
    """
    Azure OpenAI service wrapper for chat agents and embeddings.

    This class supports:
    - Semantic Kernel ChatCompletionAgent creation when available
    - Azure OpenAI embedding generation for ChromaDB RAG
    - Local fallback when Azure credentials are unavailable
    """

    def __init__(self):
        load_dotenv()

        self.chat_endpoint = os.getenv("AZURE_TEXTGENERATOR_DEPLOYMENT_ENDPOINT")
        self.chat_key = os.getenv("AZURE_TEXTGENERATOR_DEPLOYMENT_KEY")
        self.chat_deployment = os.getenv("AZURE_TEXTGENERATOR_DEPLOYMENT_NAME")

        self.embedding_endpoint = os.getenv("AZURE_TEXTEMBEDDING_DEPLOYMENT_ENDPOINT")
        self.embedding_key = os.getenv("AZURE_TEXTEMBEDDING_DEPLOYMENT_KEY")
        self.embedding_deployment = os.getenv("AZURE_TEXTEMBEDDING_DEPLOYMENT_NAME")

        self.api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")

        self.kernel = None
        self.chat_service = None
        self.semantic_kernel_available = False

        self.embedding_client = None

        self._initialize_kernel()
        self._initialize_embedding_client()

    def _initialize_kernel(self):
        try:
            from semantic_kernel import Kernel
            from semantic_kernel.connectors.ai.open_ai import AzureChatCompletion

            self.kernel = Kernel()

            if self.chat_endpoint and self.chat_key and self.chat_deployment:
                self.chat_service = AzureChatCompletion(
                    deployment_name=self.chat_deployment,
                    endpoint=self.chat_endpoint,
                    api_key=self.chat_key
                )

                self.kernel.add_service(self.chat_service)
                self.semantic_kernel_available = True
            else:
                self.semantic_kernel_available = False

        except Exception:
            self.kernel = None
            self.chat_service = None
            self.semantic_kernel_available = False

    def _initialize_embedding_client(self):
        try:
            if self.embedding_endpoint and self.embedding_key:
                self.embedding_client = AzureOpenAI(
                    azure_endpoint=self.embedding_endpoint,
                    api_key=self.embedding_key,
                    api_version=self.api_version
                )
        except Exception:
            self.embedding_client = None

    def create_chat_agent(self, name: str, instructions: str):
        try:
            from semantic_kernel.agents import ChatCompletionAgent

            if self.kernel is not None and self.semantic_kernel_available:
                return ChatCompletionAgent(
                    kernel=self.kernel,
                    name=name,
                    instructions=instructions
                )
        except Exception:
            pass

        return LocalChatAgent(
            name=name,
            instructions=instructions
        )

    async def generate_response(
        self,
        prompt: str,
        fallback_response: Optional[str] = None
    ) -> str:
        if not self.chat_service or not self.kernel:
            return fallback_response or (
                "Local deterministic banking analysis used because Azure "
                "OpenAI service is not configured in this environment."
            )

        try:
            from semantic_kernel.contents import ChatHistory

            chat_history = ChatHistory()
            chat_history.add_user_message(prompt)

            response = await self.chat_service.get_chat_message_content(
                chat_history=chat_history,
                kernel=self.kernel
            )

            return str(response)

        except Exception:
            return fallback_response or (
                "Local deterministic banking analysis used because Azure "
                "OpenAI response generation failed."
            )

    def generate_embedding(self, text: str) -> List[float]:
        """Generate an embedding using Azure OpenAI text-embedding deployment.
        Falls back to deterministic local vector if Azure embedding is unavailable.
        """

        if self.embedding_client and self.embedding_deployment:
            try:
                response = self.embedding_client.embeddings.create(
                    model=self.embedding_deployment,
                    input=text
                )
                return response.data[0].embedding
            except Exception as error:
                print(f"Azure embedding fallback active: {error}")

        return self._local_embedding(text)

    def _local_embedding(self, text: str, dimension: int = 1536) -> List[float]:
        """Local deterministic fallback embedding.
        This keeps tests working even without Azure connectivity.
        """

        vector = [0.0] * dimension

        for index, character in enumerate(text.encode("utf-8")):
            vector[index % dimension] += float(character) / 255.0

        return vector

    def get_service_status(self) -> dict:
        return {
            "semantic_kernel_available": self.semantic_kernel_available,
            "azure_openai_configured": bool(
                self.chat_endpoint and self.chat_key and self.chat_deployment
            ),
            "embedding_configured": bool(
                self.embedding_endpoint and self.embedding_key and self.embedding_deployment
            ),
            "chat_deployment": self.chat_deployment or "Not configured",
            "embedding_deployment": self.embedding_deployment or "Not configured"
        }