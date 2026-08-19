from app.models.banking_models import DataGatheringResult, LoanAssessment
from app.services.azure_openai_service import AzureOpenAIService


class EnhancedLoanAnalystAgent:
    def __init__(self, ai_service: AzureOpenAIService):
        self.name = "Enhanced_Loan_Analyst"
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are a loan eligibility and credit risk analyst. "
                "Evaluate customer income, credit score, repayment ability, and loan risk."
            )
        )

    async def analyze(self, data: DataGatheringResult) -> LoanAssessment:
        profile = data.customer_profile

        estimated_annual_debt = profile.existing_loans * 180000
        debt_to_income_ratio = estimated_annual_debt / profile.annual_income

        reasoning = []

        if profile.credit_score >= 700:
            reasoning.append("Credit score is within a strong lending range.")
        else:
            reasoning.append("Credit score requires additional review.")

        if debt_to_income_ratio <= 0.4:
            reasoning.append("Debt-to-income ratio is acceptable.")
        else:
            reasoning.append("Debt-to-income ratio is elevated.")

        if profile.employment_status.lower() == "full-time":
            reasoning.append("Stable employment supports repayment capacity.")

        if profile.credit_score >= 700 and debt_to_income_ratio <= 0.4:
            eligibility = "Eligible"
            approved_amount = min(profile.annual_income * 0.6, 750000)
            credit_risk = "Low to Medium"
        else:
            eligibility = "Conditional Review"
            approved_amount = min(profile.annual_income * 0.3, 400000)
            credit_risk = "Medium to High"

        return LoanAssessment(
            loan_eligibility=eligibility,
            approved_amount=round(approved_amount, 2),
            debt_to_income_ratio=round(debt_to_income_ratio, 2),
            credit_risk_level=credit_risk,
            reasoning=reasoning
        )