# I-STEM Payment Module – Test Cases and Results

## 1. Introduction

This document describes the automated and manual tests performed on the I-STEM Payment Module.

Testing verifies API client functionality, transaction management, duplicate prevention, payment status validation, and SQLite persistence.

## 2. Testing Environment

| Item | Configuration |
|---|---|
| Programming Language | Python 3.13 |
| Operating System | Windows |
| HTTP Library | Requests |
| Database | SQLite |
| Testing Framework | unittest |

## 3. API Client Test Cases

| Test ID | Test Name | Expected Result | Actual Result |
|---|---|---|---|
| API-01 | test_authenticate_success | Authentication succeeds with a valid response | PASS |
| API-02 | test_authentication_required | Reject request without authentication | PASS |
| API-03 | test_create_payment_success | Payment details are submitted successfully | PASS |
| API-04 | test_fbr_number_required | Reject missing FBR number | PASS |
| API-05 | test_get_fbr_success | Retrieve FBR details successfully | PASS |
| API-06 | test_payment_id_required | Reject missing payment ID | PASS |
| API-07 | test_payment_requires_authentication | Require authentication before payment request | PASS |
| API-08 | test_payment_status_success | Retrieve payment status successfully | PASS |
| API-09 | test_reject_http_url | Reject non-HTTPS API URL | PASS |

**API Client Result: 9/9 Passed**

## 4. Transaction Manager Test Cases

| Test ID | Test Name | Expected Result | Actual Result |
|---|---|---|---|
| TM-01 | test_register_transaction | Register a valid transaction | PASS |
| TM-02 | test_duplicate_transaction | Reject duplicate transaction ID | PASS |
| TM-03 | test_update_payment_status | Update payment status successfully | PASS |
| TM-04 | test_invalid_payment_status | Reject invalid payment status | PASS |
| TM-05 | test_transaction_not_found | Reject update for unknown transaction | PASS |

**Transaction Manager Result: 5/5 Passed**

## 5. Database Test Cases

| Test ID | Test Name | Expected Result | Actual Result |
|---|---|---|---|
| DB-01 | test_save_and_retrieve_transaction | Save and retrieve transaction details using SQLite | PASS |

**Database Result: 1/1 Passed**

## 6. Manual Persistence Test

The persistence demonstration was executed using:

```powershell
python persistence_demo.py
```

The test verified that a transaction could be saved and retrieved using separate database connections.

Sample transaction:

```python
{
    'transaction_id': 'PERSIST001',
    'fbr_number': '9999000123',
    'amount': 1180.0,
    'status': 'PENDING'
}
```

The demonstration was also executed again to verify that an existing transaction could be retrieved without creating a duplicate.

**Result: Persistence demonstration passed.**

## 7. Main Workflow Test

The main program was executed using:

```powershell
python main.py
```

The observed results included:

- FBR validation successful.
- Payment calculation successful.
- Payment modes validated.
- Transaction registered and saved.
- Callback status validation successful.
- Payment status updated in SQLite.
- Final transaction retrieved with SUCCESS status.

**Result: Local payment workflow demonstrated successfully.**

## 8. How to Run All Automated Tests

Execute:

```powershell
python -m unittest -v
```

### Observed Test Summary

```text
Ran 15 tests

OK
```

| Test Category | Passed | Failed |
|---|---:|---:|
| API Client | 9 | 0 |
| Transaction Manager | 5 | 0 |
| Database | 1 | 0 |
| **Total** | **15** | **0** |

## 9. Testing Limitations

- API client tests use mocked HTTP responses.
- Sandbox authentication has not been verified against the actual I-STEM server.
- The persistence demonstration uses synthetic transaction data.
- Callback validation has been tested locally, not through a live payment gateway.
- Production callback signature verification and replay protection remain future implementation requirements.

## 10. Conclusion

All 15 automated tests passed successfully.

The persistence demonstration also confirmed that transaction records can be retrieved across separate program executions.

The local payment workflow successfully demonstrated FBR validation, payment calculations, transaction management, callback validation, and SQLite-based persistence.

Further sandbox and production testing will be required before deployment.