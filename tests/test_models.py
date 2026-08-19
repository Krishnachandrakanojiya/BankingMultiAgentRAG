from app.models.banking_models import CustomerProfile


def test_customer_profile_validation():
    customer = CustomerProfile(
        customer_id="CUST1001",
        customer_name="Aarav Mehta",
        annual_income=1250000,
        credit_score=742,
        account_balance=185000,
        account_type="Premium Savings",
        employment_status="Full-time",
        existing_loans=1,
        risk_category="Medium"
    )

    assert customer.customer_id == "CUST1001"
    assert customer.credit_score == 742
    assert customer.annual_income > 0
