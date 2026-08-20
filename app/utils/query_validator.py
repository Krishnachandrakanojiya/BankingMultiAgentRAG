import re


class QueryValidator:
    """
    Validates incoming banking queries and customer identifiers.

    This helps reduce prompt injection attempts, unsafe requests,
    and malformed customer identifiers.
    """

    FORBIDDEN_PATTERNS = [
        r"password",
        r"api.?key",
        r"connection.?string",
        r"\.env",
        r"ignore.?previous",
        r"system.?prompt",
        r"developer.?message",
        r"secret",
        r"token"
    ]

    MAX_QUERY_LENGTH = 1000

    @staticmethod
    def validate_query(query: str) -> bool:
        """
        Validate user query before orchestration.

        Parameters
        ----------
        query : str
            User banking query.

        Returns
        -------
        bool
            True if query is valid.

        Raises
        ------
        ValueError
            If the query is empty, too long, or contains prohibited content.
        """

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        if len(query) > QueryValidator.MAX_QUERY_LENGTH:
            raise ValueError("Query exceeds maximum allowed length.")

        for pattern in QueryValidator.FORBIDDEN_PATTERNS:
            if re.search(pattern, query, re.IGNORECASE):
                raise ValueError("Query contains prohibited content.")

        return True

    @staticmethod
    def validate_customer_id(customer_id: str) -> bool:
        """
        Validate customer ID format.

        Parameters
        ----------
        customer_id : str
            Customer identifier.

        Returns
        -------
        bool
            True if customer ID is valid.

        Raises
        ------
        ValueError
            If the customer ID is missing or malformed.
        """

        if not customer_id or not customer_id.strip():
            raise ValueError("Customer ID cannot be empty.")

        if not re.match(r"^[A-Za-z0-9_-]+$", customer_id):
            raise ValueError("Customer ID contains invalid characters.")

        return True