
import requests
from requests.exceptions import RequestException


class ISTEMAPIClient:


    def __init__(self, base_url, api_key=None):
        if not base_url.startswith("https://"):
            raise ValueError("API must use HTTPS")

        self.base_url = base_url.rstrip("/")
        self.api_key = api_key


    def authenticate(self, username, password):
        url = f"{self.base_url}/auth/token"

        try:
            response = requests.post(
                url,
                data={
                    "username": username,
                    "password": password
                },
                timeout=15
            )

            response.raise_for_status()
            result = response.json()

            self.api_key = result.get("ac" \cess_token")

            if not self.api_key:
                raise ValueError("Access token not found in response")

            return self.api_key

        except RequestException as error:
            raise RuntimeError(
                f"Authentication failed: {error}"
            ) from error

    def get_headers(self):
        if not self.api_key:
            raise ValueError("Authentication required")

        return {
            "Token": self.api_key,
            "Content-Type": "application/json"
        }

    def get_fbr(self, fbr_number):
        if not fbr_number:
            raise ValueError("FBR number is required")

        url = f"{self.base_url}/api/fbr/{fbr_number}"

        try:
            response = requests.get(
                url,
                headers=self.get_headers(),
                timeout=15
            )

            response.raise_for_status()
            return response.json()

        except RequestException as error:
            raise RuntimeError(
                f"Unable to retrieve FBR: {error}"
            ) from error

    def create_payment(self, payment_data):
        url = (
            f"{self.base_url}/api/payments/"
            "save-payment-details"
        )

        try:
            response = requests.post(
                url,
                headers=self.get_headers(),
                json=payment_data,
                timeout=15
            )

            response.raise_for_status()
            return response.json()

        except RequestException as error:
            raise RuntimeError(
                f"Payment submission failed: {error}"
            ) from error

    def get_payment_status(self, payment_id):
        if not payment_id:
            raise ValueError("Payment ID is required")

        url = f"{self.base_url}/api/payments/{payment_id}"

        try:
            response = requests.get(
                url,
                headers=self.get_headers(),
                timeout=15
            )

            response.raise_for_status()
            return response.json()

        except RequestException as error:
            raise RuntimeError(
                f"Unable to retrieve payment status: {error}"
            ) from error
