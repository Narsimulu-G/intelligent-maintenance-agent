
import unittest
from database import (
    create_table,
    insert_complaint,
    get_complaint
)


class TestDatabase(unittest.TestCase):

    def test_insert_and_retrieve_complaint(self):
        create_table()

        classification = {
            "complaint": "The motor is overheating.",
            "category": "Electrical",
            "priority": "High"
        }

        complaint_id = insert_complaint(classification)

        saved_record = get_complaint(complaint_id)

        self.assertIsNotNone(saved_record)
        self.assertEqual(saved_record[1], classification["complaint"])
        self.assertEqual(saved_record[2], classification["category"])
        self.assertEqual(saved_record[3], classification["priority"])


if __name__ == "__main__":
    unittest.main()
