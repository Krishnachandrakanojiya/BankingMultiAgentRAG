import json
from datetime import datetime
from pathlib import Path

from app.utils.security import mask_customer_id


class AuditLogger:
    """
    Lightweight audit logger for banking AI decisions.

    The audit log stores high-level decision metadata with masked customer
    identifiers. It avoids storing full PII such as customer name, income,
    credit score, or transaction details.
    """

    AUDIT_FILE = Path("audit.log")

    @staticmethod
    def log_event(
        event_type: str,
        customer_id: str,
        details: dict
    ) -> None:
        """
        Write an audit event to audit.log.

        Parameters
        ----------
        event_type : str
            Type of event being logged.

        customer_id : str
            Raw customer identifier. It will be masked before logging.

        details : dict
            Event metadata.
        """

        safe_details = {
            key: value
            for key, value in details.items()
            if key not in {
                "customer_name",
                "annual_income",
                "credit_score",
                "account_balance",
                "transaction_details"
            }
        }

        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": event_type,
            "masked_customer_id": mask_customer_id(customer_id),
            "details": safe_details
        }

        with open(AuditLogger.AUDIT_FILE, "a", encoding="utf-8") as file:
            file.write(json.dumps(entry) + "\n")