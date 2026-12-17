"""Проверки запускаются командой python -m unittest -v."""
import unittest
from app import app, VERSION, MESSAGE, COMMIT


class LabTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        page = response.get_data(as_text=True)
        for text in ("Тимашков К. С.", MESSAGE, "v" + VERSION):
            self.assertIn(text, page)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), dict(status="ok", version=VERSION, commit=COMMIT))

    def test_unknown_path(self):
        self.assertEqual(self.client.get("/missing").status_code, 404)


if __name__ == "__main__":
    unittest.main()
