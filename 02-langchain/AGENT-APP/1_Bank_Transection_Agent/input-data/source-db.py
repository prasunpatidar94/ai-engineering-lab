
from datetime import datetime

# ==========================================
# 1. MOCK TRANSACTION DATABASE
# ==========================================

TRANSACTIONS = {
    "TXN1001": {
        "transaction_id": "TXN1001",
        "account_id": "ACC1001",
        "amount": 5000.00,
        "currency": "INR",
        "transaction_type": "UPI",
        "status": "PENDING",
        "receiver_status": "NOT_CREDITED",
        "transaction_date": "2026-12-05 10:30:00",
        "description": "UPI payment to Rahul"
    },

    "TXN1002": {
        "transaction_id": "TXN1002",
        "account_id": "ACC1002",
        "amount": 2500.00,
        "currency": "INR",
        "transaction_type": "IMPS",
        "status": "FAILED",
        "receiver_status": "NOT_CREDITED",
        "transaction_date": "2026-12-04 15:45:00",
        "description": "IMPS payment to Amit"
    },

    "TXN1003": {
        "transaction_id": "TXN1003",
        "account_id": "ACC1001",
        "amount": 1500.00,
        "currency": "INR",
        "transaction_type": "UPI",
        "status": "SUCCESS",
        "receiver_status": "CREDITED",
        "transaction_date": "2026-12-03 12:20:00",
        "description": "UPI payment to Priya"
    },

    "TXN1004": {
        "transaction_id": "TXN1004",
        "account_id": "ACC1003",
        "amount": 10000.00,
        "currency": "INR",
        "transaction_type": "NEFT",
        "status": "FAILED",
        "receiver_status": "NOT_CREDITED",
        "transaction_date": "2026-12-02 09:15:00",
        "description": "NEFT payment to Suresh"
    }
}


# ==========================================
# 2. MOCK REFUND POLICY DATABASE
# ==========================================

REFUND_POLICIES = {
    "PENDING": {
        "policy_id": "POL001",
        "status": "PENDING",
        "description": "Pending transactions require bank reconciliation.",
        "resolution": "Wait for the bank's confirmation.",
        "expected_resolution": "Up to 3 business days",
        "auto_refund": False
    },

    "FAILED": {
        "policy_id": "POL002",
        "status": "FAILED",
        "description": "Failed transactions may qualify for an automatic refund.",
        "resolution": "Refund processing depends on transaction type and bank rules.",
        "expected_resolution": "Subject to applicable banking timelines",
        "auto_refund": True
    },

    "SUCCESS": {
        "policy_id": "POL003",
        "status": "SUCCESS",
        "description": "Successful transactions are marked as completed.",
        "resolution": "Contact the beneficiary bank if the receiver disputes credit.",
        "expected_resolution": "Bank investigation required",
        "auto_refund": False
    }
}


# ==========================================
# 3. MOCK SUPPORT TICKET DATABASE
# ==========================================

SUPPORT_TICKETS = {}


# ==========================================
# 4. HELPER FUNCTION
# ==========================================

def generate_ticket_id():
    """Generate a unique support ticket ID."""

    return f"TKT{10001 + len(SUPPORT_TICKETS)}"
