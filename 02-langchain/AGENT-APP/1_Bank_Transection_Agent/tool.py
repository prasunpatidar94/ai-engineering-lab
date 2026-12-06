from langchain.tools import tool
from database import FinTechMockDatabase
import json
db= FinTechMockDatabase()

# Trans Tool

@tool
def get_transection(transaction_id : str )->str:
    """
       Retrieve banking transaction details using transaction ID.

    Args:
        transaction_id: Unique transaction identifier,
                        for example TXN1001.
    """
    transaction =db.get_transaction(transaction_id)

    if not transaction:
        return json.dumps({
            "success": False,
            "message": "Transaction Not Found INVALID Id ..!"
        })
    return json.dumps({
        "success": True,
        "message": transaction
    })


# Policy get

@tool
def get_policy(status :str)-> str:
    """
    Retrieve banking policy based on transaction status.

    Args:
        status: Transaction status such as PENDING,
                FAILED or SUCCESS.
    """

    policy = db.get_policy(status.upper())

    if not policy:
        return json.dumps({
            "success": False,
            "message": "No policy found for this status."
        })

    return json.dumps({
        "success": True,
        "policy": policy
    })

@tool
def create_ticket(
    transaction_id : str,
    issue_description:str
)-> str:
    """
     Create a support ticket for an eligible banking transaction.

    Args:
        transaction_id: Transaction ID related to the complaint.
        issue_description: Description of the customer's issue.
    """
     # Verify transaction exists
    transaction = db.get_transaction(transaction_id)

    if not transaction:
        return json.dumps({
            "success": False,
            "message": "Cannot create ticket. Transaction not found."
        })

    # Verify applicable policy
    policy = db.get_policy(transaction["status"])

    if not policy:
        return json.dumps({
            "success": False,
            "message": "Cannot create ticket. Policy not found."
        })
    # Backend-enforced policy validation
    if not policy["support_required"]:
        return json.dumps({
            "success": False,
            "message": (
                "Ticket creation is not permitted "
                "under the current transaction policy."
            )
        })
    # Create ticket
    ticket = db.create_ticket(
        transaction_id,
        issue_description
    )

transection_tools= [
    get_transection,
    get_policy,
    create_ticket
]