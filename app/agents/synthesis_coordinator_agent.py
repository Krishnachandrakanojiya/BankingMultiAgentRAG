from datetime import datetime
from typing import Dict, List

from app.models.banking_models import (
    DataGatheringResult,
    EnhancedBankingReport,
    FraudAssessment,
    LoanAssessment,
    RiskAssessment,
    SupportAssessment,
    AgentExecutionMetric
)
from app.services.azure_openai_service import AzureOpenAIService


class EnhancedSynthesisCoordinatorAgent:
    def __init__(self, ai_service: AzureOpenAIService):
        self.name = "Enhanced_Synthesis_Coordinator"
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are an executive banking synthesis coordinator. "
                "Combine data, fraud, loan, support, and risk findings into a clear final report."
            )
        )

    async def analyze(
        self,
        query: str,
        data: DataGatheringResult,
        fraud: FraudAssessment,
        loan: LoanAssessment,
        support: SupportAssessment,
        risk: RiskAssessment,
        activated_agents: List[str],
        performance_metrics: List[AgentExecutionMetric],
        total_processing_time: float
    ) -> EnhancedBankingReport:
        customer = data.customer_profile

        data_summary = (
            f"Customer {customer.customer_name} has annual income of {customer.annual_income}, "
            f"credit score of {customer.credit_score}, account balance of {customer.account_balance}, "
            f"and {len(data.transactions)} recent transactions reviewed."
        )

        executive_summary = (
            f"The multi-agent banking system completed analysis for customer {customer.customer_id}. "
            f"Fraud risk score is {fraud.fraud_risk_score}. "
            f"Loan eligibility is {loan.loan_eligibility}. "
            f"Overall enterprise risk is {risk.compliance_risk}."
        )

        if fraud.requires_manual_review:
            final_recommendation = (
                "Proceed with caution. Complete manual fraud review before final loan or account action."
            )
            confidence_score = 0.78
        elif loan.loan_eligibility == "Eligible" and risk.overall_risk_score < 0.5:
            final_recommendation = (
                "Customer appears suitable for approval with standard monitoring and support follow-up."
            )
            confidence_score = 0.9
        else:
            final_recommendation = (
                "Customer requires conditional review before final decision."
            )
            confidence_score = 0.82

        return EnhancedBankingReport(
            customer_id=customer.customer_id,
            original_query=query,
            activated_agents=activated_agents,
            data_summary=data_summary,
            fraud_assessment=fraud,
            loan_assessment=loan,
            support_assessment=support,
            risk_assessment=risk,
            executive_summary=executive_summary,
            final_recommendation=final_recommendation,
            confidence_score=confidence_score,
            performance_metrics=performance_metrics,
            total_processing_time_seconds=total_processing_time,
            generated_at=datetime.now(),
            source_usage={
                "azure_sql": "Customer profile and transaction records",
                "chromadb": "Banking policy semantic search",
                "blob_storage": "Banking policy document source",
                "semantic_kernel": "Agent orchestration and reasoning framework"
            }
        )