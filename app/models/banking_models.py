from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class CustomerProfile(BaseModel):
    customer_id: str
    customer_name: str
    annual_income: float = Field(gt=0)
    credit_score: int = Field(ge=300, le=850)
    account_balance: float
    account_type: str
    employment_status: str = "Full-time"
    existing_loans: int = Field(ge=0, default=0)
    risk_category: Optional[str] = None


class Transaction(BaseModel):
    transaction_id: str
    customer_id: str
    amount: float
    merchant_name: str
    merchant_category: str
    location: str
    transaction_type: str
    transaction_date: datetime
    status: str
    is_international: bool = False


class DataGatheringResult(BaseModel):
    customer_profile: CustomerProfile
    transactions: List[Transaction]
    policy_context: List[str]
    source_summary: str


class FraudAssessment(BaseModel):
    fraud_risk_score: float = Field(ge=0, le=1)
    suspicious_transactions: List[str]
    fraud_indicators: List[str]
    recommendation: str
    requires_manual_review: bool


class LoanAssessment(BaseModel):
    loan_eligibility: str
    approved_amount: float = Field(ge=0)
    debt_to_income_ratio: float = Field(ge=0)
    credit_risk_level: str
    reasoning: List[str]


class SupportAssessment(BaseModel):
    customer_intent: str
    customer_priority: str
    support_action: str
    recommendations: List[str]
    follow_up_question: Optional[str] = None


class RiskAssessment(BaseModel):
    compliance_risk: str
    operational_risk: str
    overall_risk_score: float = Field(ge=0, le=1)
    compliance_flags: List[str]
    mitigation_actions: List[str]


class AgentExecutionMetric(BaseModel):
    agent_name: str
    status: str
    execution_time_seconds: float
    notes: str


class EnhancedBankingReport(BaseModel):
    customer_id: str
    original_query: str
    activated_agents: List[str]

    data_summary: str
    fraud_assessment: FraudAssessment
    loan_assessment: LoanAssessment
    support_assessment: SupportAssessment
    risk_assessment: RiskAssessment

    executive_summary: str
    final_recommendation: str
    confidence_score: float = Field(ge=0, le=1)

    performance_metrics: List[AgentExecutionMetric]
    total_processing_time_seconds: float
    generated_at: datetime
    source_usage: Dict[str, Any]
