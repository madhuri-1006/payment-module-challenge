# I-STEM Payment Module – API Integration Documentation

## 1. Overview

The I-STEM Payment Module uses a Python API client to communicate with the I-STEM sandbox API.

The API client supports:
- Authentication using username and password.
- Retrieving Facility Booking Records (FBR).
- Submitting payment details.
- Retrieving payment status.

The implementation uses Python's `requests` library.

## 2. Base URL Configuration

The API client requires an HTTPS base URL.

The following environment variables are used:

| Variable | Description |
|---|---|
| ISTEM_SANDBOX_URL | Sandbox API base URL |
| ISTEM_SANDBOX_USERNAME | Sandbox username |
| ISTEM_SANDBOX_PASSWORD | Sandbox password |

Credentials are read from environment variables rather than being hardcoded.

**Note:** Actual sandbox credentials and the confirmed API base URL have not been provided.

## 3. Authentication API

**Method:** POST

**Endpoint:** `/auth/token`

### Request Parameters

| Parameter | Description |
|---|---|
| username | Sandbox username |
| password | Sandbox password |

The client sends the username and password as form data.

### Expected Response

```json
{
  "access_token": "sample_access_token"
}
```

The returned access token is stored by the API client.

Authentication fails if the HTTP request fails or the response does not contain an access token.

## 4. Authentication Headers

Authenticated requests use the following headers:

```http
Token: sample_access_token
Content-Type: application/json
```

Requests requiring authentication are rejected locally if an access token is unavailable.

## 5. Retrieve FBR Details

**Method:** GET

**Endpoint:** `/api/fbr/{fbr_number}`

### Request Example

```http
GET /api/fbr/9999000123
```

The FBR number is required.

The API client returns the JSON response from the server.

## 6. Submit Payment Details

**Method:** POST

**Endpoint:** `/api/payments/save-payment-details`

The client submits payment information as a JSON request body.

### Request Example

The following is an illustrative payload, not a confirmed sandbox request schema.

```json
{
  "fbr_number": "9999000123",
  "payment_mode": "GATEWAY",
  "amount": "1180.00"
}
```

The API client returns the JSON response received from the server.

The exact required payment fields must follow the official sandbox specification.

## 7. Retrieve Payment Status

**Method:** GET

**Endpoint:** `/api/payments/{payment_id}`

### Request Example

```http
GET /api/payments/SBX00000000001
```

The payment ID is required.

The client returns the JSON response from the server.

## 8. Request Timeout

All HTTP requests use a timeout of 15 seconds.

This prevents requests from waiting indefinitely for a server response.

## 9. Error Handling

The API client handles the following situations:

| Condition | Error Handling |
|---|---|
| Non-HTTPS API URL | ValueError |
| Missing access token | ValueError |
| Missing FBR number | ValueError |
| Missing payment ID | ValueError |
| HTTP request failure | RuntimeError |
| Missing access token in authentication response | ValueError |

HTTP request failures are caught through the `RequestException` class.

## 10. Payment Callback

The project separately validates payment callback data in `main.py`.

The callback validation checks:
- Required callback fields.
- Payment status.
- Currency.
- Payment amount.
- Matching transaction reference.
- Matching FBR number.
- Matching transaction amount.

The current implementation processes sample callback data locally. A live callback endpoint and callback signature verification have not yet been implemented.

## 11. Dependencies

The API client uses:

- Python 3
- requests

Install the dependency using:

```bash
pip install -r requirements.txt
```

## 12. Testing

The API client has nine automated tests covering:

1. Successful authentication.
2. Authentication requirement.
3. Successful payment creation.
4. Required FBR number validation.
5. Successful FBR retrieval.
6. Required payment ID validation.
7. Payment authentication requirement.
8. Successful payment status retrieval.
9. HTTPS URL validation.

All nine API client tests have passed.

## 13. Implementation Limitations

- Sandbox authentication has not been verified because actual sandbox credentials and the confirmed base URL have not been provided.
- Actual payment submission against the I-STEM sandbox has not been demonstrated.
- Request and response examples must be checked against the official sandbox specification before live integration.
- Callback signature verification and replay protection remain to be implemented.