
from transaction_database import TransactionDatabase


class DuplicateTransactionError(Exception):
    """Raised when a transaction ID already exists."""
    pass


class TransactionManager:

    def __init__(self, database=None):
        self.database = database or TransactionDatabase()
        self.transactions = {}

    def register_transaction(self, transaction_id, fbr_number, amount):

        if not transaction_id:
            raise ValueError("Transaction ID is required")

        if not fbr_number:
            raise ValueError("FBR number is required")

        if (
            transaction_id in self.transactions
            or self.database.get_transaction(transaction_id)
        ):
            raise DuplicateTransactionError(
                "Duplicate transaction detected"
            )

        transaction = {
            "transaction_id": transaction_id,
            "fbr_number": fbr_number,
            "amount": amount,
            "status": "PENDING"
        }

        self.database.save_transaction(
            transaction_id,
            fbr_number,
            amount,
            "PENDING"
        )

        self.transactions[transaction_id] = transaction

        return transaction

    def update_status(self, transaction_id, status):

        allowed_statuses = [
            "PENDING",
            "SUCCESS",
            "FAILED",
            "PENDING_VERIFICATION",
            "CANCELLED"
        ]

        if status not in allowed_statuses:
            raise ValueError("Invalid payment status")

        transaction = self.get_transaction(transaction_id)

        if transaction is None:
            raise ValueError("Transaction not found")

        cursor = self.database.connection.cursor()

        cursor.execute(
            """
            UPDATE transactions
            SET status = ?
            WHERE transaction_id = ?
            """,
            (status, transaction_id)
        )

        self.database.connection.commit()

        transaction["status"] = status

        return transaction

    def get_transaction(self, transaction_id):

        if transaction_id in self.transactions:
            return self.transactions[transaction_id]

        result = self.database.get_transaction(transaction_id)

        if result is None:
            return None

        transaction = {
            "transaction_id": result[0],
            "fbr_number": result[1],
            "amount": result[2],
            "status": result[3]
        }

        self.transactions[transaction_id] = transaction

        return transaction

    def close(self):
        self.database.close()
