import unittest
from app import build_payload


class TestDevicesService(unittest.TestCase):
    def test_healthz(self):
        code, data = build_payload("/healthz")
        self.assertEqual(code, 200)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["service"], "devices")

    def test_devices_list(self):
        code, data = build_payload("/devices")
        self.assertEqual(code, 200)
        self.assertEqual(data["variant"], 38)
        self.assertGreaterEqual(len(data["devices"]), 2)

    def test_not_found(self):
        code, _ = build_payload("/unknown")
        self.assertEqual(code, 404)


if __name__ == "__main__":
    unittest.main()