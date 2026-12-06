from FinTechMockDatabase import FinTechMockDatabase

# Create shared database instance
db = FinTechMockDatabase()

# Test transaction
transaction = db.get_transaction("TXN1001")

print("TRANSACTION DETAILS")
print(transaction)

# Test policy
policy = db.get_policy(transaction["status"])

print("\nPOLICY DETAILS")
print(policy)

# Test ticket creation
ticket = db.create_ticket(
    "TXN1001",
    "Customer debited but receiver not credited"
)

print("\nCREATED TICKET")
print(ticket)