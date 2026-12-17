
import unittest
from unittest.mock import Mock, patch

from api_client import ISTEMAPIClient


class TestISTEMAPIClient(unittest.TestCase):

    def setUp(self):
        self.client = ISTEMAPIClient(
            "https://sandbox.example"
        )

    def test_reject_http_url(self):
        with self.assertRaises(ValueError):
            ISTEMAPIClient("http://example.com")

    def test_authentication_required(self):
        with self.assertRaises(ValueError):
            self.client.get_headers()

    def test_fbr_number_required(self):
        with self.assertRaises(ValueError):
            self.client.get_fbr("")

    def test_payment_id_required(self):
        with self.assertRaises(ValueError):
            self.client.get_payment_status("")

    def test_payment_requires_authentication(self):
        with self.assertRaises(ValueError):
            self.client.create_payment({})

    @patch("api_client.requests.post")
    def test_authenticate_success(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {
            "access_token": "test-token"
        }
        mock_post.return_value = mock_response

        token = self.client.authenticate(
            "test-user", "test-password"
        )

        self.assertEqual(token, "test-token")

    @patch("api_client.requests.get")
    def test_get_fbr_success(self, mock_get):
        self.client.api_key = "test-token"

        mock_response = Mock()
        mock_response.json.return_value = {
            "fbr_number": "9999000123"
        }
        mock_get.return_value = mock_response

        result = self.client.get_fbr("9999000123")

        self.assertEqual(
            result["fbr_number"], "9999000123"
        )

    @patch("api_client.requests.post")
    def test_create_payment_success(self, mock_post):
        self.client.api_key = "test-token"

        mock_response = Mock()
        mock_response.json.return_value = {
            "status": "SUCCESS"
        }
        mock_post.return_value = mock_response

        result = self.client.create_payment({
            "payment_mode": "GATEWAY"
        })

        self.assertEqual(result["status"], "SUCCESS")

    @patch("api_client.requests.get")
    def test_payment_status_success(self, mock_get):
        self.client.api_key = "test-token"

        mock_response = Mock()
        mock_response.json.return_value = {
            "status": "SUCCESS"
        }
        mock_get.return_value = mock_response

        result = self.client.get_payment_status("PAY001")

        self.assertEqual(result["status"], "SUCCESS")


if __name__ == "__main__":
    unittest.main()
