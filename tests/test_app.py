"""Unit tests for app payloads. Run with: python3 -m unittest discover tests"""

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import app  # noqa: E402


class TestPayloads(unittest.TestCase):
    def test_health_status_ok(self):
        payload = app.health_payload()
        self.assertEqual(payload["status"], "ok")
        self.assertIn("version", payload)

    def test_home_has_message(self):
        payload = app.home_payload()
        self.assertIn("message", payload)
        self.assertEqual(payload["app"], app.APP_NAME)


if __name__ == "__main__":
    unittest.main()
