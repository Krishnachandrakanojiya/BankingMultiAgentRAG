from app.models.banking_models import DataGatheringResult, FraudAssessment
from app.services.azure_openai_service import AzureOpenAIService


class EnhancedFraudAnalystAgent:
    def __init__(self, ai_service: AzureOpenAIService):
        self.name = "Enhanced_Fraud_Analyst"
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are a banking fraud detection expert. "
                "Analyze transactions for suspicious activity and assign a fraud risk score."
            )
        )

    async def analyze(self, data: DataGatheringResult) -> FraudAssessment:
        suspicious_transactions = []
        fraud_indicators = []
        score = 0.1

        for transaction in data.transactions:
            if transaction.amount >= 75000:
                suspicious_transactions.append(transaction.transaction_id)
                fraud_indicators.append(
                    f"High-value transaction detected: {transaction.amount} at {transaction.merchant_name}"
                )
                score += 0.3

            if transaction.is_international:
                suspicious_transactions.append(transaction.transaction_id)
                fraud_indicators.append(
                    f"International transaction detected in {transaction.location}"
                )
                score += 0.25

        score = min(score, 1.0)

        requires_review = score >= 0.6

        recommendation = (
            "Manual fraud review recommended before approving further sensitive actions."
            if requires_review
            else "No critical fraud concern detected. Continue standard monitoring."
        )

        return FraudAssessment(
            fraud_risk_score=round(score, 2),
            suspicious_transactions=list(set(suspicious_transactions)),
            fraud_indicators=fraud_indicators,
            recommendation=recommendation,
            requires_manual_review=requires_review
        )