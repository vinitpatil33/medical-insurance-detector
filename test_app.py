import unittest

from app import app


class FormTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.data = dict(age="19", gender="female", bmi="27.9", children="0",
                         smoker="yes", region="southeast")

    def test_decimal_bmi(self):
        for response in (self.client.post("/predict_charges", data=self.data),
                         self.client.get("/predict_charges", query_string=self.data)):
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"Estimated charges: 25267.21", response.data)

    def test_invalid_input(self):
        for value in ("nan", "-1", "abc", "inf"):
            response = self.client.post("/predict_charges", data=dict(self.data, bmi=value))
            self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get("/predict_charges").status_code, 400)
