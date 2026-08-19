import os
from datetime import datetime, timedelta
from typing import List

import pyodbc
from dotenv import load_dotenv

from app.models.banking_models import CustomerProfile, Transaction


class DataConnector:
    """
    Azure SQL data connector.

    Reads customer profiles and banking transactions from Azure SQL Database.
    If Azure SQL connection fails, local fallback data is returned so the
    multi-agent system remains testable.
    """

    def __init__(self, connection_string: str = ""):
        load_dotenv()
        self.connection_string = connection_string or os.getenv(
            "AZURE_SQL_CONNECTION_STRING",
            ""
        )

    def _get_connection(self):
        if not self.connection_string:
            raise ValueError("AZURE_SQL_CONNECTION_STRING is not configured.")

        return pyodbc.connect(self.connection_string)

    def get_customer_profile(self, customer_id: str) -> CustomerProfile:
        try:
            with self._get_connection() as connection:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT
                        customer_id,
                        customer_name,
                        annual_income,
                        credit_score,
                        account_balance,
                        account_type,
                        employment_status,
                        existing_loans,
                        risk_category
                    FROM customer_profiles
                    WHERE customer_id = ?
                    """,
                    customer_id
                )

                row = cursor.fetchone()

                if row:
                    return CustomerProfile(
                        customer_id=row.customer_id,
                        customer_name=row.customer_name,
                        annual_income=float(row.annual_income),
                        credit_score=int(row.credit_score),
                        account_balance=float(row.account_balance),
                        account_type=row.account_type,
                        employment_status=row.employment_status,
                        existing_loans=int(row.existing_loans),
                        risk_category=row.risk_category
                    )

        except Exception as error:
            print(f"Azure SQL customer profile fallback active: {error}")

        return self._fallback_customer_profile(customer_id)

    def get_customer_transactions(self, customer_id: str) -> List[Transaction]:
        try:
            with self._get_connection() as connection:
                cursor = connection.cursor()

                cursor.execute(
                    """
                    SELECT
                        transaction_id,
                        customer_id,
                        transaction_date,
                        amount,
                        merchant_name,
                        merchant_category,
                        location,
                        status,
                        transaction_type,
                        is_international
                    FROM transactions
                    WHERE customer_id = ?
                    ORDER BY transaction_date DESC
                    """,
                    customer_id
                )

                rows = cursor.fetchall()

                if rows:
                    transactions = []

                    for row in rows:
                        transactions.append(
                            Transaction(
                                transaction_id=row.transaction_id,
                                customer_id=row.customer_id,
                                amount=float(row.amount),
                                merchant_name=row.merchant_name,
                                merchant_category=row.merchant_category,
                                location=row.location,
                                transaction_type=row.transaction_type,
                                transaction_date=row.transaction_date,
                                status=row.status,
                                is_international=bool(row.is_international)
                            )
                        )

                    return transactions

        except Exception as error:
            print(f"Azure SQL transaction fallback active: {error}")

        return self._fallback_transactions(customer_id)

    def _fallback_customer_profile(self, customer_id: str) -> CustomerProfile:
        return CustomerProfile(
            customer_id=customer_id,
            customer_name="Aarav Mehta",
            annual_income=1250000,
            credit_score=742,
            account_balance=185000,
            account_type="Premium Savings",
            employment_status="Full-time",
            existing_loans=1,
            risk_category="Medium"
        )

    def _fallback_transactions(self, customer_id: str) -> List[Transaction]:
        now = datetime.now()

        return [
            Transaction(
                transaction_id="TXN001",
                customer_id=customer_id,
                amount=4500,
                merchant_name="Amazon India",
                merchant_category="Shopping",
                location="Mumbai",
                transaction_type="Debit Card",
                transaction_date=now - timedelta(days=2),
                status="Completed",
                is_international=False
            ),
            Transaction(
                transaction_id="TXN002",
                customer_id=customer_id,
                amount=98000,
                merchant_name="Electronics Global",
                merchant_category="Electronics",
                location="Singapore",
                transaction_type="Credit Card",
                transaction_date=now - timedelta(hours=6),
                status="Completed",
                is_international=True
            ),
            Transaction(
                transaction_id="TXN003",
                customer_id=customer_id,
                amount=2500,
                merchant_name="Swiggy",
                merchant_category="Food",
                location="Ahmedabad",
                transaction_type="UPI",
                transaction_date=now - timedelta(days=1),
                status="Completed",
                is_international=False
            )
        ]