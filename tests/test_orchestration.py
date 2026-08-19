import pytest

from app.orchestration.banking_orchestrator import (
    EnhancedBankingSequentialOrchestration
)


@pytest.mark.asyncio
async def test_banking_orchestration_runs_successfully():
    orchestrator = EnhancedBankingSequentialOrchestration()

    report = await orchestrator.process_query(
        customer_id="CUST1001",
        query="Evaluate fraud, loan eligibility, support, and risk."
    )

    assert report.customer_id == "CUST1001"
    assert len(report.activated_agents) == 6
    assert "Enhanced_Data_Gatherer" in report.activated_agents
    assert "Enhanced_Fraud_Analyst" in report.activated_agents
    assert "Enhanced_Loan_Analyst" in report.activated_agents
    assert "Enhanced_Support_Specialist" in report.activated_agents
    assert "Enhanced_Risk_Analyst" in report.activated_agents
    assert "Enhanced_Synthesis_Coordinator" in report.activated_agents
    assert report.final_recommendation is not None