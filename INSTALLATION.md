# I-STEM Payment Module – Installation Guide

## 1. Introduction

This guide explains how to install, configure, and run the I-STEM Payment Module.

## 2. Prerequisites

Install the following software:

- Python 3.13 or compatible Python 3 version.
- Visual Studio Code (recommended).
- Git.
- Internet connection for installing Python dependencies.

## 3. Project Setup

Open Windows PowerShell.

Navigate to the project directory:

```powershell
cd C:\Users\madhu\payment-module-challenge
```

## 4. Create a Virtual Environment

Create an isolated Python environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

## 5. Install Dependencies

Install the required Python packages:

```powershell
python -m pip install -r requirements.txt
```

SQLite is included with Python, so no separate SQLite package installation is required.

## 6. Configuration

The application reads sandbox configuration from environment variables.

| Variable | Description |
|---|---|
| ISTEM_SANDBOX_URL | Official sandbox API base URL |
| ISTEM_SANDBOX_USERNAME | Sandbox username |
| ISTEM_SANDBOX_PASSWORD | Sandbox password |

Configure these variables only when the official sandbox details are provided.

Never commit actual credentials to GitHub.

The application can demonstrate its local payment workflow without sandbox credentials. In that case, it reports that sandbox configuration is incomplete.

## 7. Run the Application

Execute:

```powershell
python main.py
```

The application performs:

1. FBR validation.
2. Payment amount calculation.
3. Payment mode validation.
4. Transaction registration.
5. Callback validation.
6. Payment status updates.
7. SQLite transaction persistence.

## 8. Run Automated Tests

Execute:

```powershell
python -m unittest -v
```

The project currently contains 15 automated tests covering:

- API client operations.
- Transaction management.
- SQLite database operations.

All 15 tests have successfully passed.

## 9. Test Transaction Persistence

Run:

```powershell
python persistence_demo.py
```

The demonstration saves a transaction and retrieves it using a new database connection.

Running the demonstration again verifies that the saved record remains available.

## 10. Database Information

The application uses SQLite for persistent transaction storage.

The default database file is:

`transactions.db`

The database stores:

- Transaction ID.
- FBR number.
- Transaction amount.
- Payment status.

The persistence demonstration uses a separate database named `persistence_demo.db`.

## 11. Project Files

| File | Purpose |
|---|---|
| main.py | Main payment workflow |
| api_client.py | API communication |
| transaction_manager.py | Transaction management |
| transaction_database.py | SQLite integration |
| test_api_client.py | API client tests |
| test_transaction_manager.py | Transaction manager tests |
| test_transaction_database.py | Database tests |
| persistence_demo.py | Persistence demonstration |
| requirements.txt | Python dependencies |
| ARCHITECTURE.md | System architecture |
| API_DOCUMENTATION.md | API documentation |
| INSTALLATION.md | Installation instructions |

## 12. Important Notes

- Use synthetic data for demonstrations and testing.
- Do not include production credentials in the repository.
- Actual sandbox authentication requires official sandbox configuration.
- The current callback implementation is a local demonstration, not a production callback endpoint.
- Production deployment requires additional security measures, including callback signature verification and replay protection.