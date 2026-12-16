import unittest
from extract import collect, require_coverage

class TestTransfer(unittest.TestCase):
    def test_distinct_questions_preserved(self):
        lines = [
            "? K1 | Paragraph 1 | Who qualifies? | terms | groups confused",
            "? K10 | Paragraph 1 | Did this person qualify? | receipt | unsupported inference",
        ]
        result, ids = collect([('A', '\n'.join(lines) + '\nPreference: shorter text'),
                               ('B', '? NONE')])
        self.assertEqual(list(ids), ['K1', 'K10'])
        self.assertEqual([s for s in result.splitlines() if s.startswith('? K')], lines)
        self.assertNotIn('Preference', result)
        with self.assertRaises(ValueError):
            require_coverage(ids, "K10 addressed")
        require_coverage(ids, "K1 and K10 addressed")

    def test_stop_incomplete_reports(self):
        valid = '? a1 | 1 | what? | record | inaccurate'
        for bad in ['', '? a | 1 | missing', valid + '\n? NONE', valid]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                collect([('owner1', valid), ('owner2', bad)])
