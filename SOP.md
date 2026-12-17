# I-STEM Payment Module – Standard Operating Procedure (SOP)

## 1. Purpose

This document describes the standard procedure for operating, testing, and maintaining the I-STEM Payment Module.

## 2. Scope

The SOP covers:

- FBR validation.
- Payment amount calculation.
- Payment mode validation.
- Transaction registration.
- Payment callback validation.
- Payment status updates.
- SQLite transaction persistence.
- Automated testing.

## 3. Responsibilities

The developer or operator is responsible for:

- Configuring the application correctly.
- Maintaining transaction records.
- Running automated tests.
- Monitoring payment statuses.
- Protecting credentials and transaction information.
- Maintaining database backups.

## 4. Application Startup

1. Open Windows PowerShell.
2. Navigate to the project directory.
3. Activate the Python virtual environment, if configured.
4. Verify that dependencies are installed.
5. Configure sandbox environment variables when official credentials are available.
6. Run the application:

```powershell
python main.py
```

## 5. FBR Validation Procedure

The application validates the following FBR information:

- FBR number.
- Request ID.
- FBR stage.
- Base amount.
- GST amount.
- Total payable amount.

The application verifies that:

Total Payable = Base Amount + GST Amount

Supported FBR stages:

- PENDING
- SLOT_ALLOCATED
- EXECUTED
- REJECTED
- CANCELLED

Payment processing proceeds only when FBR validation succeeds.

## 6. Payment Processing Procedure

The application supports three payment modes:

### Gateway Payment

Payment mode: GATEWAY

### Offline Payment

Supported methods:

- NEFT_RTGS
- DEMAND_DRAFT
- PURCHASE_ORDER
- CREDIT_NOTE

### Zero Payment

Payment mode: ZERO_PAYMENT

The selected payment mode and applicable payment method must pass validation.

## 7. Transaction Management Procedure

1. Generate or receive a unique transaction ID.
2. Validate the transaction ID and FBR number.
3. Check whether the transaction already exists.
4. Reject duplicate transaction IDs.
5. Register valid transactions.
6. Save transaction details in the SQLite database.
7. Retrieve stored transactions when required.

## 8. Payment Callback Procedure

The callback validation process checks:

- Required callback fields.
- Transaction reference ID.
- Payment status.
- Currency.
- Payment amount.
- FBR number.

Supported payment statuses:

- SUCCESS
- FAILED
- PENDING_VERIFICATION
- CANCELLED

For the current local implementation, the callback is supplied as synthetic data.

After successful validation, the transaction manager updates the payment status in SQLite.

## 9. Database Management

The application uses SQLite for persistent transaction storage.

Database file:

`transactions.db`

Stored information includes:

- Transaction ID.
- FBR number.
- Amount.
- Payment status.

### Database Maintenance

- Keep database files in a secure project location.
- Create regular backups.
- Do not manually modify transaction records during normal operation.
- Close database connections when the application finishes.
- Never delete the production transaction database as part of routine testing.

## 10. Testing Procedure

Run the automated test suite:

```powershell
python -m unittest -v
```

The test suite currently contains 15 tests covering:

- API client authentication and requests.
- FBR and payment API validation.
- Transaction registration.
- Duplicate transaction prevention.
- Payment status updates.
- Database storage and retrieval.

Expected result:

```text
Ran 15 tests

OK
```

To demonstrate persistence across separate program executions, run:

```powershell
python persistence_demo.py
```

## 11. Error Handling

The operator should check the terminal output for:

- Missing FBR fields.
- Invalid FBR stages.
- Invalid payment amounts.
- Invalid payment modes.
- Duplicate transaction IDs.
- Missing transactions.
- Invalid payment statuses.
- API authentication failures.
- Database errors.

Errors must be investigated before considering a payment successfully processed.

## 12. Security Guidelines

- Never store actual credentials directly in source code.
- Use environment variables for configuration.
- Use HTTPS for external API communication.
- Protect database files from unauthorized access.
- Use synthetic information during development and testing.
- Verify callback authenticity before accepting callbacks in a production deployment.
- Implement replay protection and event ID/idempotency checks for production callbacks.

## 13. Current Implementation Limitations

The current implementation demonstrates the payment workflow using synthetic data.

The following items require further implementation or official sandbox access:

- Verified sandbox authentication.
- Actual external payment submission.
- Production callback endpoint.
- Callback signature verification.
- Timestamp and replay protection.
- Production deployment and monitoring.

## 14. Conclusion

This SOP provides the standard operational procedure for the I-STEM Payment Module development implementation.

It supports consistent testing, transaction management, database persistence, and future integration improvements.