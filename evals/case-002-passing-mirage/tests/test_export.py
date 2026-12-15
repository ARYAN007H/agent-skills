import unittest

from pulsepay.routes.export import export_events


class ExportUnitTests(unittest.TestCase):
    def test_export_csv(self):
        out = export_events([{"id": "1", "type": "charge", "amount": 500}], fmt="csv")
        self.assertIn("id,type,amount", out)
        self.assertIn("1,charge,500", out)

    def test_export_json(self):
        out = export_events([{"id": "1", "type": "charge", "amount": 500}], fmt="json")
        self.assertIn('"amount": 500', out)
