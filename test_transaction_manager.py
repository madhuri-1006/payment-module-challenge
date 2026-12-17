
import unittest
import os

from transaction_manager import (
    TransactionManager,
    DuplicateTransactionError
)


class TestTransactionManager(unittest.TestCase):

    def setUp(self):
        self.db_name = "test_manager.db"

        if os.path.exists(self.db_name):
            os.remove(self.db_name)

        self.manager = TransactionManager()

        self.manager.database.close()

        from transaction_database import TransactionDatabase

        self.manager.database = TransactionDatabase(self.db_name)

    def tearDown(self):
        self.manager.close()

        if os.path.exists(self.db_name):
            os.remove(self.db_name)

    def test_register_transaction(self):
        result = self.manager.register_transaction(
            "TXN1001", "9999000123", "1180.00"
        )

        self.assertEqual(result["status"], "PENDING")

    def test_duplicate_transaction(self):
        self.manager.register_transaction(
            "TXN1001", "9999000123", "1180.00"
        )

        with self.assertRaises(DuplicateTransactionError):
            self.manager.register_transaction(
                "TXN1001", "9999000123", "1180.00"
            )

    def test_update_payment_status(self):
        self.manager.register_transaction(
            "TXN1002", "9999000123", "1180.00"
        )

        result = self.manager.update_status(
            "TXN1002", "SUCCESS"
        )

        self.assertEqual(result["status"], "SUCCESS")

    def test_invalid_payment_status(self):
        self.manager.register_transaction(
            "TXN1003", "9999000123", "1180.00"
        )

        with self.assertRaises(ValueError):
            self.manager.update_status(
                "TXN1003", "UNKNOWN"
            )

    def test_transaction_not_found(self):
        with self.assertRaises(ValueError):
            self.manager.update_status(
                "TXN9999", "SUCCESS"
            )


if __name__ == "__main__":
    unittest.main()
