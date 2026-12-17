# I-STEM Payment Module – System Architecture

## 1. Overview

The Payment Module integrates Facility Booking Records (FBR), payment validation, transaction management, payment callbacks, and SQLite-based transaction persistence.

The current implementation uses synthetic sandbox data for demonstrating the payment workflow.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[Sample FBR Data] --> B[main.py]
    B --> C[FBR Validation]
    C --> D[Payment Calculation]
    D --> E[Payment Mode Validation]
    E --> F[Transaction Manager]
    F --> G[(SQLite Database)]

    H[Sample Payment Callback] --> I[Callback Validation]
    I --> J[Transaction Verification]
    J --> K[Payment Status Update]
    K --> F
    F --> G

    B -. Configured Credentials .-> L[API Client]
    L -.-> M[I-STEM Sandbox API]

    N[Automated Tests] --> O[API Client Tests]
    N --> P[Transaction Manager Tests]
    N --> Q[Database Tests]
```

## 3. Main Components

| Component | Responsibility |
|---|---|
| main.py | Controls the payment workflow |
| api_client.py | Handles sandbox API communication |
| transaction_manager.py | Registers transactions and prevents duplicates |
| transaction_database.py | Stores and retrieves transaction records |
| transactions.db | SQLite transaction database |
| test_api_client.py | Tests API client functionality |
| test_transaction_manager.py | Tests transaction management |
| test_transaction_database.py | Tests database functionality |

## 4. Transaction Workflow

1. Receive sample Facility Booking Record (FBR) data.
2. Validate required FBR fields and booking stage.
3. Calculate the payment amount and GST.
4. Validate the selected payment mode.
5. Register the transaction using the Transaction Manager.
6. Save transaction information in SQLite.
7. Validate the payment callback.
8. Verify the transaction reference, FBR number, and payment amount.
9. Update the payment status.
10. Save the updated status in SQLite.

## 5. Database Design

**Database:** SQLite

**Table:** transactions

| Field | Data Type | Description |
|---|---|---|
| transaction_id | TEXT | Unique transaction identifier |
| fbr_number | TEXT | Facility Booking Record number |
| amount | REAL | Transaction amount |
| status | TEXT | Payment status |

The transaction ID is the primary key to prevent duplicate records.

## 6. Security and Implementation Scope

- Sandbox credentials are read from environment variables.
- HTTPS is required for actual external API communication.
- Transaction IDs are checked for duplicates.
- Payment statuses are validated.
- Callback amounts and FBR references are checked against stored transactions.

**Current implementation limitations:** The local demonstration uses synthetic FBR and callback data. Sandbox authentication has not been verified because credentials were not provided. A production callback endpoint, callback signature verification, and replay protection remain to be implemented.

## 7. Testing

The project has successfully passed 15 automated tests covering API client operations, transaction management, and database storage.

A separate persistence demonstration confirmed that transaction records can be retrieved across separate program executions.