import unittest
from route import route, require_coverage


class RouteTest(unittest.TestCase):
    reports = [("A", "? A01 | title | Who pays? | terms | inference\n"
                     "? A02 | body | Total? | receipt | arithmetic"),
               ("B", "? B01 | note | Who qualifies? | policy | eligibility")]

    def test_scope(self):
        change = "? E01 | summary | Unit? | terms | altered unit"
        text, ids = route(self.reports, "! F A01\n! C B01\n" + change + "\n! M E01")
        self.assertEqual(ids, {"A01": "F", "B01": "C", "E01": "M"})
        self.assertIn(self.reports[0][1].splitlines()[0], text)
        self.assertNotIn("A02", text)
        self.assertIn(change, text)
        with self.assertRaises(ValueError):
            require_coverage(ids, "A01 B01 E011")

    def test_empty(self):
        self.assertFalse(route(self.reports, "NONE")[1])

    def test_invalid(self):
        for text in ["", "! F A10", "! C B01\n! C B01", "! T A01", "? E01 | 3 | Who?"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                route(self.reports, text)
