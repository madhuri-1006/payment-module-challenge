
import sqlite3


class TransactionDatabase:

    def __init__(self, db_name="transactions.db"):
        self.connection = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                transaction_id TEXT PRIMARY KEY,
                fbr_number TEXT NOT NULL,
                amount REAL NOT NULL,
                status TEXT NOT NULL
            )
        """)

        self.connection.commit()

    def save_transaction(self, transaction_id, fbr_number, amount, status):
        cursor = self.connection.cursor()

        cursor.execute("""
            INSERT INTO transactions
            (transaction_id, fbr_number, amount, status)
            VALUES (?, ?, ?, ?)
        """, (transaction_id, fbr_number, amount, status))

        self.connection.commit()

    def get_transaction(self, transaction_id):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT * FROM transactions WHERE transaction_id = ?",
            (transaction_id,)
        )

        return cursor.fetchone()

    def close(self):
        self.connection.close()
