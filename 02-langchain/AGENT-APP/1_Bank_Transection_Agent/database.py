
class FinTechMockDatabase:

    def __init__(self):

        # ==================================
        # TRANSACTION DATABASE
        # ==================================

        self.transactions = {

            "TXN1001": {
                "transaction_id": "TXN1001",
                "account_id": "ACC1001",
                "amount": 5000,
                "currency": "INR",
                "payment_mode": "UPI",
                "status": "PENDING",
                "receiver_status": "NOT_CREDITED",
                "age_hours": 26,
                "transaction_date": "2026-12-05"
            },

            "TXN1002": {
                "transaction_id": "TXN1002",
                "account_id": "ACC1002",
                "amount": 2500,
                "currency": "INR",
                "payment_mode": "UPI",
                "status": "FAILED",
                "receiver_status": "NOT_CREDITED",
                "age_hours": 2,
                "transaction_date": "2026-12-04"
            },

            "TXN1003": {
                "transaction_id": "TXN1003",
                "account_id": "ACC1003",
                "amount": 1000,
                "currency": "INR",
                "payment_mode": "IMPS",
                "status": "SUCCESS",
                "receiver_status": "CREDITED",
                "age_hours": 1,
                "transaction_date": "2026-12-05"
            }
        }

        # ==================================
        # REFUND / TRANSACTION POLICIES
        # ==================================

        self.policies = {

            "PENDING": {
                "policy_name": "PENDING_TRANSACTION",
                "resolution": "RECONCILIATION",
                "support_required": True,
                "description": (
                    "For transactions pending beyond "
                    "24 hours, investigate and raise "
                    "a support request."
                )
            },

            "FAILED": {
                "policy_name": "FAILED_TRANSACTION",
                "resolution": "REFUND_PROCESS",
                "support_required": False,
                "description": (
                    "Failed transactions are eligible "
                    "for refund processing according "
                    "to the applicable banking policy."
                )
            },

            "SUCCESS": {
                "policy_name": "SUCCESS_TRANSACTION",
                "resolution": "NO_REFUND",
                "support_required": False,
                "description": (
                    "Transaction completed successfully. "
                    "Verify receiver credit before "
                    "considering further action."
                )
            }
        }

        # ==================================
        # SUPPORT TICKET DATABASE
        # ==================================

        self.tickets = []

    def get_transaction(self, transaction_id):

        return self.transactions.get(transaction_id)

    def get_policy(self, status):

        return self.policies.get(status)

    def create_ticket(
        self,
        transaction_id,
        issue_description
    ):

        ticket_id = f"TKT{10001 + len(self.tickets)}"

        ticket = {
            "ticket_id": ticket_id,
            "transaction_id": transaction_id,
            "issue_description": issue_description,
            "status": "OPEN"
        }

        self.tickets.append(ticket)

        return ticket
