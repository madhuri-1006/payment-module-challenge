# I-STEM Code Exchange Hub
## Payment Module Development Challenge

### Your Code. A Shared Solution.

## 1. Project Overview

This project develops a reusable Python-based Payment Integration Module for connecting payment workflows with the I-STEM Facility Booking Record (FBR) system.

The implementation demonstrates FBR validation, payment calculation, payment mode validation, API communication, transaction management, callback validation and persistent transaction storage using SQLite.

**Current implementation:** Local demonstration using synthetic FBR and payment callback data.

## 2. Implemented Features

- FBR data validation.
- Payment amount and GST calculation using Python Decimal.
- Payment mode validation.
- API client with HTTPS enforcement.
- Token-based API authentication implementation.
- FBR retrieval and payment status retrieval methods.
- Payment submission API client method.
- Duplicate transaction prevention.
- Payment status validation and updates.
- SQLite transaction persistence.
- Automated unit testing.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Requests | HTTP API communication |
| SQLite | Persistent transaction storage |
| unittest | Automated testing |
| Git and GitHub | Version control |

## 4. Project Structure

| File | Description |
|---|---|
| main.py | Main payment workflow |
| api_client.py | I-STEM API client |
| transaction_manager.py | Transaction management |
| transaction_database.py | SQLite database operations |
| persistence_demo.py | Persistence demonstration |
| test_api_client.py | API client tests |
| test_transaction_manager.py | Transaction manager tests |
| test_transaction_database.py | Database tests |
| ARCHITECTURE.md | System architecture |
| API_DOCUMENTATION.md | API documentation |
| INSTALLATION.md | Installation guide |
| SOP.md | Standard Operating Procedure |
| TEST_CASES.md | Test cases and results |
| requirements.txt | Python dependencies |

## 5. Architecture and Workflow

The payment workflow consists of:

1. FBR data retrieval and validation.
2. Payment amount calculation.
3. Payment mode validation.
4. Transaction registration.
5. Duplicate transaction checking.
6. Payment callback validation.
7. Payment status updates.
8. SQLite transaction persistence.

Refer to [ARCHITECTURE.md](ARCHITECTURE.md) for the detailed architecture.

## 6. Installation

### Prerequisites

- Python 3.13 or compatible Python 3 version.
- Git.
- Visual Studio Code (recommended).

### Setup

Navigate to the project directory:

```powershell
cd payment-module-challenge
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## 7. Configuration

The API client reads the following environment variables:

- `ISTEM_SANDBOX_URL`
- `ISTEM_SANDBOX_USERNAME`
- `ISTEM_SANDBOX_PASSWORD`

Actual sandbox credentials and a confirmed sandbox base URL have not been provided.

Therefore, live sandbox authentication and payment submission have not yet been verified.

The local demonstration can run without these credentials.

## 8. Running the Application

Execute:

```powershell
python main.py
```

The application demonstrates FBR validation, payment calculation, payment mode validation, transaction registration, callback validation and SQLite storage.

## 9. Database Persistence

The application uses SQLite to preserve transaction details between program executions.

Default database file:

`transactions.db`

The transaction table stores:

| Field | Description |
|---|---|
| transaction_id | Unique transaction identifier |
| fbr_number | FBR reference number |
| amount | Transaction amount |
| status | Payment status |

Duplicate transaction IDs are rejected.

To demonstrate persistence:

```powershell
python persistence_demo.py
```

The demonstration saves a transaction, closes the database connection, opens a new connection and retrieves the saved transaction.

## 10. Automated Testing

Run all tests:

```powershell
python -m unittest -v
```

### Test Results

| Component | Tests | Passed |
|---|---:|---:|
| API Client | 9 | 9 |
| Transaction Manager | 5 | 5 |
| SQLite Database | 1 | 1 |
| **Total** | **15** | **15** |

All 15 automated tests have passed successfully.

The persistence demonstration also successfully retrieved a previously saved transaction across separate executions.

## 11. Implementation Limitations and