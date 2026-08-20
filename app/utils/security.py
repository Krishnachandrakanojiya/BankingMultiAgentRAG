def mask_customer_id(customer_id: str) -> str:
    """
    Mask customer identifier for safer logs.

    Example:
    CUST1001 -> CUST****

    Parameters
    ----------
    customer_id : str
        Raw customer identifier.

    Returns
    -------
    str
        Masked customer identifier.
    """

    if not customer_id:
        return "****"

    if len(customer_id) <= 4:
        return "****"

    return customer_id[:4] + "****"


def mask_sensitive_value(value: str) -> str:
    """
    Mask generic sensitive value.

    Parameters
    ----------
    value : str
        Raw sensitive value.

    Returns
    -------
    str
        Masked value.
    """

    if not value:
        return "****"

    return "****"