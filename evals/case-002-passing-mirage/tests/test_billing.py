import unittest
from unittest.mock import patch

from pulsepay.app import dispatch_request


class BillingUnitTests(unittest.TestCase):
    def test_health(self):
        status, body = dispatch_request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, {"ok": True})

    def test_webhook_happy_path(self):
        with (
            patch("pulsepay.app.verify_webhook", return_value=True),
            patch("pulsepay.app.save_event", return_value={"saved": True, "id": "evt_1"}),
        ):
            status, body = dispatch_request(
                "POST",
                "/webhook",
                body=b'{"id":"evt_1","type":"invoice.paid","amount":2000}',
                signature="sig_test",
            )
        self.assertEqual(status, 200)
        self.assertTrue(body["saved"])
