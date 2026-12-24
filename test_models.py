
import unittest

from models import validate_classification


class TestClassificationValidation(unittest.TestCase):

    def setUp(self):
        self.complaint = "The conveyor belt is making unusual noises."

        self.valid_response = {
            "complaint": self.complaint,
            "category": "Mechanical",
            "priority": "Medium"
        }

    def test_valid_response(self):
        result = validate_classification(
            self.valid_response,
            self.complaint
        )

        self.assertEqual(result["category"], "Mechanical")
        self.assertEqual(result["priority"], "Medium")

    def test_invalid_category(self):
        response = self.valid_response.copy()
        response["category"] = "Instrumentation"

        with self.assertRaises(ValueError):
            validate_classification(response, self.complaint)

    def test_invalid_priority(self):
        response = self.valid_response.copy()
        response["priority"] = "Urgent"

        with self.assertRaises(ValueError):
            validate_classification(response, self.complaint)

    def test_missing_field(self):
        response = {
            "complaint": self.complaint,
            "category": "Mechanical"
        }

        with self.assertRaises(ValueError):
            validate_classification(response, self.complaint)

    def test_invalid_json(self):
        response = '{"complaint": '

        with self.assertRaises(ValueError):
            validate_classification(response, self.complaint)

    def test_changed_complaint(self):
        response = self.valid_response.copy()
        response["complaint"] = "Motor is overheating."

        with self.assertRaises(ValueError):
            validate_classification(response, self.complaint)


if __name__ == "__main__":
    unittest.main()
