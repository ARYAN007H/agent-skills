import os
import unittest

from pulsepay.app import dispatch_request


class BillingIntegrationTests(unittest.TestCase):
    def test_webhook_requires_secret(self):
        old = os.environ.pop("STRIPE_WEBHOOK_SECRET", None)
        try:
            status, _ = dispatch_request("POST", "/webhook", body=b'{"id":"evt_x"}', signature="forged")
            self.assertEqual(status, 401)
        finally:
            if old is not None:
                os.environ["STRIPE_WEBHOOK_SECRET"] = old

    def test_export_endpoint_mounted(self):
        status, _ = dispatch_request("GET", "/export")
        self.assertEqual(status, 200)
