INSERT INTO transactions (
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
)
VALUES
(
    'TXN001',
    'CUST1001',
    GETDATE(),
    4500.00,
    'Amazon India',
    'Shopping',
    'Mumbai',
    'Completed',
    'Debit Card',
    0
),
(
    'TXN002',
    'CUST1001',
    GETDATE(),
    98000.00,
    'Electronics Global',
    'Electronics',
    'Singapore',
    'Completed',
    'Credit Card',
    1
),
(
    'TXN003',
    'CUST1001',
    GETDATE(),
    2500.00,
    'Swiggy',
    'Food',
    'Ahmedabad',
    'Completed',
    'UPI',
    0
);