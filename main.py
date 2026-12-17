
from decimal import Decimal
from api_client import ISTEMAPIClient
from transaction_manager import TransactionManager
import os


SANDBOX_BASE_URL = os.getenv("ISTEM_SANDBOX_URL")
SANDBOX_USERNAME = os.getenv("ISTEM_SANDBOX_USERNAME")
SANDBOX_PASSWORD = os.getenv("ISTEM_SANDBOX_PASSWORD")


# Sample FBR data
fbr = {
    "fbr_number": "9999000123",
    "request_id": 100123,
    "fbr_stage": "SLOT_ALLOCATED",
    "base_amount": "1000.00",
    "cgst_amount": "90.00",
    "sgst_amount": "90.00",
    "igst_amount": "0.00",
    "gst_amount": "180.00",
    "total_payable": "1180.00"
}


# Validate FBR
def validate_fbr(fbr):

    required_fields = [
        "fbr_number",
        "request_id",
        "fbr_stage",
        "base_amount",
        "gst_amount",
        "total_payable"
    ]

    for field in required_fields:
        if field not in fbr or fbr[field] in (None, ""):
            print("Missing FBR field:", field)
            return False

    valid_stages = [
        "PENDING",
        "SLOT_ALLOCATED",
        "EXECUTED",
        "REJECTED",
        "CANCELLED"
    ]

    if fbr["fbr_stage"] not in valid_stages:
        print("Invalid FBR stage")
        return False

    try:
        base = Decimal(fbr["base_amount"])
        gst = Decimal(fbr["gst_amount"])
        total = Decimal(fbr["total_payable"])
    except Exception:
        print("Invalid FBR amount")
        return False

    if base + gst != total:
        print("FBR amount mismatch")
        return False

    print("FBR validation successful")
    return True


# Calculate payment
def calculate_payment(fbr):

    base = Decimal(fbr["base_amount"])
    gst = Decimal(fbr["gst_amount"])
    total = base + gst

    print("Base Amount:", base)
    print("GST Amount:", gst)
    print("Total Payable:", total)


# Validate payment mode
def validate_payment_mode(payment_mode, payment_method=None):

    valid_modes = ["GATEWAY", "OFFLINE", "ZERO_PAYMENT"]

    valid_methods = [
        "NEFT_RTGS",
        "DEMAND_DRAFT",
        "PURCHASE_ORDER",
        "CREDIT_NOTE"
    ]

    if payment_mode not in valid_modes:
        print("Invalid payment mode")
        return False

    if payment_mode == "OFFLINE":
        if payment_method not in valid_methods:
            print("Invalid offline payment method")
            return False

    elif payment_method is not None:
        print("Payment method should only be used for OFFLINE")
        return False

    print("Payment mode:", payment_mode)
    return True


# Payment callback validation and database update
def payment_callback(data, transaction_manager=None):

    required_fields = [
        "trans_ref_id",
        "stat_pmt",
        "amount_paid",
        "currency",
        "booking_ref",
        "callback_time",
        "status_updated_by",
        "status_updated_at",
        "transaction_date",
        "fund_ref_no",
        "fbr_number"
    ]

    for field in required_fields:
        if field not in data or data[field] in (None, ""):
            print("Missing callback field:", field)
            return False

    valid_statuses = [
        "SUCCESS",
        "FAILED",
        "PENDING_VERIFICATION",
        "CANCELLED"
    ]

    if data["stat_pmt"] not in valid_statuses:
        print("Invalid payment status")
        return False

    if data["currency"] != "INR":
        print("Invalid currency")
        return False

    try:
        amount = Decimal(data["amount_paid"])

        if amount < 0:
            print("Invalid payment amount")
            return False

    except Exception:
        print("Invalid payment amount")
        return False

    # Update SQLite only when a transaction manager is supplied
    if transaction_manager is not None:

        transaction = transaction_manager.get_transaction(
            data["trans_ref_id"]
        )

        if transaction is None:
            print("Transaction not found in database")
            return False

        if transaction["fbr_number"] != data["fbr_number"]:
            print("FBR number mismatch")
            return False

        if Decimal(str(transaction["amount"])) != amount:
            print("Payment amount mismatch")
            return False

        try:
            transaction_manager.update_status(
                data["trans_ref_id"],
                data["stat_pmt"]
            )

            print("Transaction status saved to SQLite")

        except ValueError as error:
            print("Transaction update failed:", error)
            return False

    print("Callback validation successful")
    print("Payment Status:", data["stat_pmt"])

    return True


# Main program
def main():

    manager = TransactionManager()

    try:

        if validate_fbr(fbr):

            calculate_payment(fbr)

            # Test payment modes
            validate_payment_mode("GATEWAY")
            validate_payment_mode("OFFLINE", "NEFT_RTGS")
            validate_payment_mode("OFFLINE", "DEMAND_DRAFT")
            validate_payment_mode("OFFLINE", "PURCHASE_ORDER")
            validate_payment_mode("OFFLINE", "CREDIT_NOTE")
            validate_payment_mode("ZERO_PAYMENT")

            # Sample callback data
            callback_data = {
                "trans_ref_id": "SBX00000000001",
                "stat_pmt": "SUCCESS",
                "amount_paid": "1180.00",
                "currency": "INR",
                "booking_ref": "100123",
                "callback_time": "2026-11-25 11:32:08",
                "status_updated_by": "sandbox.custodian",
                "status_updated_at": "2026-11-25 11:32:05",
                "transaction_date": "2026-11-25 11:32:01",
                "fund_ref_no": "SBXBANK0000123",
                "fbr_number": "9999000123",
                "inv_number": "042/000777/26-27",
                "remarks": "Sandbox payment"
            }

            # Register transaction or retrieve existing record
            transaction_id = callback_data["trans_ref_id"]

            existing = manager.get_transaction(transaction_id)

            if existing is None:

                transaction = manager.register_transaction(
                    transaction_id,
                    fbr["fbr_number"],
                    fbr["total_payable"]
                )

                print("Transaction registered and saved:")
                print(transaction)

            else:

                if (
                    existing["fbr_number"] != fbr["fbr_number"]
                    or Decimal(str(existing["amount"]))
                    != Decimal(fbr["total_payable"])
                ):
                    print("Existing transaction details do not match FBR")
                    return

                print("Existing transaction loaded from SQLite:")
                print(existing)

            # Validate all callback statuses without changing database
            print("\nTesting callback statuses:")

            for status in [
                "SUCCESS",
                "FAILED",
                "PENDING_VERIFICATION",
                "CANCELLED"
            ]:

                test_data = callback_data.copy()
                test_data["stat_pmt"] = status

                payment_callback(test_data)

            # Process the actual sample SUCCESS callback
            print("\nProcessing sample payment callback:")

            payment_callback(callback_data, manager)

            # Display saved transaction
            print("\nFinal transaction record:")

            print(manager.get_transaction(transaction_id))

        else:
            print("FBR validation failed. Payment processing stopped.")

        # Sandbox API authentication
        if (
            SANDBOX_BASE_URL
            and SANDBOX_USERNAME
            and SANDBOX_PASSWORD
        ):

            client = ISTEMAPIClient(SANDBOX_BASE_URL)

            try:
                client.authenticate(
                    SANDBOX_USERNAME,
                    SANDBOX_PASSWORD
                )

                print("I-STEM authentication successful")

            except Exception as error:
                print("Authentication failed:", error)

        else:
            print("Sandbox configuration is incomplete")

    finally:
        manager.close()


if __name__ == "__main__":
    main()
