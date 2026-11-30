import copy
import unittest
from app.main import summarize_request


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        self.request = {"request_id": "REQ-1042", "service": "inkomen", "attachments": 3}

    def test_complete_request(self):
        self.assertEqual(summarize_request(self.request),
                         {"request_id": "REQ-1042", "service": "inkomen", "status": "ready"})

    def test_missing_attachments(self):
        self.request["attachments"] = 0
        self.assertEqual(summarize_request(self.request)["status"], "incomplete")

    def test_does_not_mutate_input(self):
        original = copy.deepcopy(self.request)
        summarize_request(self.request)
        self.assertEqual(self.request, original)

    def test_invalid_values(self):
        for field, values in {"request_id": [None, "REQ-1", "REQ-1042\n"],
                              "service": [None, "unknown"],
                              "attachments": [-1, 21, True, 1.5, "3"]}.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    request = dict(self.request, **{field: value})
                    with self.assertRaises(ValueError):
                        summarize_request(request)

    def test_input_shape(self):
        for request in [None, [], {}, dict(self.request, person_name="example")]:
            with self.subTest(request=request), self.assertRaises(ValueError):
                summarize_request(request)


if __name__ == "__main__":
    unittest.main()
