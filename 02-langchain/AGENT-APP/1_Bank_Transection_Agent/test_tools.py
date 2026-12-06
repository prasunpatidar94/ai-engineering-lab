
from tool import (
    get_transection,
    get_policy,
    create_ticket
)


# ==========================================
# TEST 1: TRANSACTION LOOKUP
# ==========================================

print("\n===== TEST 1: TRANSACTION LOOKUP =====")

result = get_transection.invoke({
    "transaction_id": "TXN1001"
})

print(result)


# ==========================================
# TEST 2: POLICY LOOKUP
# ==========================================

print("\n===== TEST 2: POLICY LOOKUP =====")

result = get_policy.invoke({
    "status": "PENDING"
})

print(result)


# ==========================================
# TEST 3: CREATE SUPPORT TICKET
# ==========================================

print("\n===== TEST 3: CREATE TICKET =====")

result = create_ticket.invoke({
    "transaction_id": "TXN1001",
    "issue_description": (
        "Customer debited but receiver not credited."
    )
})

print(result)


# ==========================================
# TEST 4: BLOCK INELIGIBLE TICKET
# ==========================================

print("\n===== TEST 4: POLICY VALIDATION =====")

result = create_ticket.invoke({
    "transaction_id": "TXN1002",
    "issue_description": "Failed transaction complaint."
})

print(result)
