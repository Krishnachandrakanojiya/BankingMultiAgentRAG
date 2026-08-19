from app.models.banking_models import DataGatheringResult, FraudAssessment, LoanAssessment, RiskAssessment
from app.services.azure_openai_service import AzureOpenAIService


class EnhancedRiskAnalystAgent:
    def __init__(self, ai_service: AzureOpenAIService):
        self.name = "Enhanced_Risk_Analyst"
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are an enterprise banking risk and compliance analyst. "
                "Assess operational, compliance, fraud, and credit risks."
            )
        )

    async def analyze(
        self,
        data: DataGatheringResult,
        fraud: FraudAssessment,
        loan: LoanAssessment
    ) -> RiskAssessment:
        compliance_flags = []
        mitigation_actions = []

        risk_score = 0.2

        if fraud.fraud_risk_score >= 0.6:
            compliance_flags.append("Fraud risk requires manual review.")
            mitigation_actions.append("Pause high-risk action until fraud review is completed.")
            risk_score += 0.3

        if loan.credit_risk_level.lower() in ["medium to high", "high"]:
            compliance_flags.append("Credit exposure requires additional approval.")
            mitigation_actions.append("Request enhanced credit verification.")
            risk_score += 0.25

        if any(transaction.is_international for transaction in data.transactions):
            compliance_flags.append("International transaction monitoring required.")
            mitigation_actions.append("Validate international transaction legitimacy.")
            risk_score += 0.15

        risk_score = min(risk_score, 1.0)

        if risk_score >= 0.7:
            compliance_risk = "High"
            operational_risk = "High"
        elif risk_score >= 0.4:
            compliance_risk = "Medium"
            operational_risk = "Medium"
        else:
            compliance_risk = "Low"
            operational_risk = "Low"

        return RiskAssessment(
            compliance_risk=compliance_risk,
            operational_risk=operational_risk,
            overall_risk_score=round(risk_score, 2),
            compliance_flags=compliance_flags,
            mitigation_actions=mitigation_actions
        )