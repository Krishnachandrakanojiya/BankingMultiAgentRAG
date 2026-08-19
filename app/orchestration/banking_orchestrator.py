from app.agents.data_gatherer_agent import EnhancedDataGathererAgent
from app.agents.fraud_analyst_agent import EnhancedFraudAnalystAgent
from app.agents.loan_analyst_agent import EnhancedLoanAnalystAgent
from app.agents.risk_analyst_agent import EnhancedRiskAnalystAgent
from app.agents.support_specialist_agent import EnhancedSupportSpecialistAgent
from app.agents.synthesis_coordinator_agent import EnhancedSynthesisCoordinatorAgent
from app.monitoring.agent_tracker import AgentActivationTracker
from app.monitoring.performance_monitor import PerformanceMonitor
from app.services.azure_openai_service import AzureOpenAIService
from app.services.blob_service import BlobStorageConnector
from app.services.chroma_service import ChromaDBManager
from app.services.sql_service import DataConnector


class EnhancedBankingSequentialOrchestration:
    """
    Central orchestrator for the enhanced banking multi-agent RAG system.

    Workflow:
    1. Enhanced Data Gatherer retrieves customer, transaction, and policy context.
    2. Enhanced Fraud Analyst evaluates suspicious transactions.
    3. Enhanced Loan Analyst evaluates loan eligibility.
    4. Enhanced Support Specialist recommends customer support actions.
    5. Enhanced Risk Analyst evaluates compliance and operational risk.
    6. Enhanced Synthesis Coordinator generates final banking report.
    """

    def __init__(self):
        self.ai_service = AzureOpenAIService()

        self.data_connector = DataConnector()
        self.blob_connector = BlobStorageConnector()
        self.chroma_manager = ChromaDBManager(
            ai_service=self.ai_service
        )

        self.tracker = AgentActivationTracker()
        self.performance_monitor = PerformanceMonitor()

        self.data_gatherer = EnhancedDataGathererAgent(
            data_connector=self.data_connector,
            blob_connector=self.blob_connector,
            chroma_manager=self.chroma_manager,
            ai_service=self.ai_service
        )

        self.fraud_analyst = EnhancedFraudAnalystAgent(
            ai_service=self.ai_service
        )

        self.loan_analyst = EnhancedLoanAnalystAgent(
            ai_service=self.ai_service
        )

        self.support_specialist = EnhancedSupportSpecialistAgent(
            ai_service=self.ai_service
        )

        self.risk_analyst = EnhancedRiskAnalystAgent(
            ai_service=self.ai_service
        )

        self.synthesis_coordinator = EnhancedSynthesisCoordinatorAgent(
            ai_service=self.ai_service
        )

    async def process_query(self, customer_id: str, query: str):
        self.performance_monitor.start()

        start = self.tracker.start_agent(self.data_gatherer.name)
        data_result = await self.data_gatherer.analyze(customer_id, query)
        self.tracker.end_agent(
            self.data_gatherer.name,
            start,
            notes="Customer profile, transactions, and policy context retrieved."
        )

        start = self.tracker.start_agent(self.fraud_analyst.name)
        fraud_result = await self.fraud_analyst.analyze(data_result)
        self.tracker.end_agent(
            self.fraud_analyst.name,
            start,
            notes="Fraud risk analysis completed."
        )

        start = self.tracker.start_agent(self.loan_analyst.name)
        loan_result = await self.loan_analyst.analyze(data_result)
        self.tracker.end_agent(
            self.loan_analyst.name,
            start,
            notes="Loan eligibility analysis completed."
        )

        start = self.tracker.start_agent(self.support_specialist.name)
        support_result = await self.support_specialist.analyze(
            query,
            data_result
        )
        self.tracker.end_agent(
            self.support_specialist.name,
            start,
            notes="Customer support recommendations completed."
        )

        start = self.tracker.start_agent(self.risk_analyst.name)
        risk_result = await self.risk_analyst.analyze(
            data_result,
            fraud_result,
            loan_result
        )
        self.tracker.end_agent(
            self.risk_analyst.name,
            start,
            notes="Enterprise risk and compliance assessment completed."
        )

        start = self.tracker.start_agent(self.synthesis_coordinator.name)

        final_report = await self.synthesis_coordinator.analyze(
            query=query,
            data=data_result,
            fraud=fraud_result,
            loan=loan_result,
            support=support_result,
            risk=risk_result,
            activated_agents=self.tracker.get_activated_agents(),
            performance_metrics=self.tracker.get_metrics(),
            total_processing_time=0.0
        )

        self.tracker.end_agent(
            self.synthesis_coordinator.name,
            start,
            notes="Final executive banking report generated."
        )

        total_time = self.performance_monitor.stop()

        final_report.performance_metrics = self.tracker.get_metrics()
        final_report.total_processing_time_seconds = max(total_time, 0.001)

        return final_report