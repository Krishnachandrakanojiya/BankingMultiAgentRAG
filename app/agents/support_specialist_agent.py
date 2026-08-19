from app.models.banking_models import DataGatheringResult, SupportAssessment
from app.services.azure_openai_service import AzureOpenAIService


class EnhancedSupportSpecialistAgent:
    def __init__(self, ai_service: AzureOpenAIService):
        self.name = "Enhanced_Support_Specialist"
        self.ai_service = ai_service

        self.agent = self.ai_service.create_chat_agent(
            name=self.name,
            instructions=(
                "You are a banking customer support specialist. "
                "Identify customer needs, recommend support actions, and ask one follow-up question if the query is vague."
            )
        )

    async def analyze(self, query: str, data: DataGatheringResult) -> SupportAssessment:
        profile = data.customer_profile
        query_lower = query.lower()

        follow_up_question = None

        if len(query_lower.split()) < 5 or "issue" in query_lower:
            follow_up_question = (
                "Could you tell me whether the issue is related to a card, transaction, loan, or account access?"
            )

        if profile.account_type.lower().startswith("premium"):
            priority = "High"
        else:
            priority = "Standard"

        if "loan" in query_lower:
            intent = "Loan inquiry"
            action = "Provide loan eligibility explanation and next steps."
            recommendations = [
                "Explain the approved amount and credit risk level.",
                "Share repayment and documentation requirements.",
                "Offer relationship-manager support if needed."
            ]
        elif "fraud" in query_lower or "transaction" in query_lower:
            intent = "Transaction or fraud concern"
            action = "Guide customer through transaction review process."
            recommendations = [
                "Verify suspicious transaction details.",
                "Recommend temporary card monitoring if required.",
                "Escalate if fraud risk is medium or high."
            ]
        else:
            intent = "General banking support"
            action = "Provide general support and clarify customer need."
            recommendations = [
                "Ask a simple follow-up question.",
                "Route to the correct specialist based on customer response."
            ]

        return SupportAssessment(
            customer_intent=intent,
            customer_priority=priority,
            support_action=action,
            recommendations=recommendations,
            follow_up_question=follow_up_question
        )