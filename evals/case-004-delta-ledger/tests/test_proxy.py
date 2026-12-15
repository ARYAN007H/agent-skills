import unittest

from proxy import handle_request


class ProxyTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(handle_request("/health"), (200, "ok"))

    def test_proxy(self):
        status, body = handle_request("/api", "10.0.0.1")
        self.assertEqual(status, 200)
        self.assertIn("10.0.0.1", body)
