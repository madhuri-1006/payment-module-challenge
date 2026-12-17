
from transaction_database import TransactionDatabase
from transaction_manager import TransactionManager

DB_FILE = "persistence_demo.db"
TRANSACTION_ID = "PERSIST001"


# First session: Save the transaction
manager = TransactionManager(
    TransactionDatabase(DB_FILE)
)

try:
    existing = manager.get_transaction(TRANSACTION_ID)

    if existing is None:
        manager.register_transaction(
            TRANSACTION_ID,
            "9999000123",
            "1180.00"
        )
        print("Transaction saved successfully!")
    else:
        print("Transaction already exists!")
finally:
    manager.close()


# Second session: Retrieve the saved transaction
manager = TransactionManager(
    TransactionDatabase(DB_FILE)
)

try:
    transaction = manager.get_transaction(TRANSACTION_ID)

    print("\nRetrieved transaction:")
    print(transaction)
finally:
    manager.close()
