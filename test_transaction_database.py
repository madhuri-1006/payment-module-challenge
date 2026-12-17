
import os
import unittest

from transaction_database import TransactionDatabase


class TestTransactionDatabase(unittest.TestCase):

    def setUp(self):
        self.db = TransactionDatabase("test_transactions.db")

    def tearDown(self):
        self.db.close()
        if os.path.exists("test_transactions.db"):
            os.remove("test_transactions.db")

    def test_save_and_retrieve_transaction(self):
        self.db.save_transaction(
            "TXN001",
            "9999000123",
            1180.00,
            "SUCCESS"
        )

        result = self.db.get_transaction("TXN001")

        self.assertIsNotNone(result)
        self.assertEqual(result[0], "TXN001")
        self.assertEqual(result[1], "9999000123")
        self.assertEqual(result[2], 1180.00)
        self.assertEqual(result[3], "SUCCESS")


if __name__ == "__main__":
    unittest.main()
