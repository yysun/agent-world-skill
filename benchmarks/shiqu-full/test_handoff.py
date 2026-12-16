import unittest
from blind import order, src, check
from handoff import base, put, collect, require_coverage
from pathlib import Path
from tempfile import TemporaryDirectory

class BenchmarkTest(unittest.TestCase):
    def test_order(self):
        for i in range(1,7,2):
            self.assertEqual(sorted(order(i)),list('ABDE'))
            self.assertEqual(order(i),order(i+1)[::-1])

    def test_sources(self):
        check()
        for method in 'ABD':
            for b in (1,2,3):
                self.assertEqual(src(method,b).read_text().count('## '),6)

    def test_questions(self):
        original='? A1 | scene | What changed? | card | inferred'
        added='? A10 | scene | Who moved? | panel | reversed'
        packet,ids=collect([('art',original),('text','? NONE'),('coordinator',added)])
        self.assertIn(original,packet)
        self.assertIn(added,packet)
        with self.assertRaises(ValueError):
            require_coverage(ids,'A10 checked')
        require_coverage(ids,'A1 and A10')
        with self.assertRaises(ValueError):
            collect([('art',original),('editor',original)])

    def test_frozen_copy(self):
        with TemporaryDirectory() as w:
            p=Path(w)/'frozen'
            put(p,b'first')
            put(p,b'first')
            with self.assertRaises(AssertionError):
                put(p,b'changed')
            self.assertEqual(p.read_bytes(),b'first')
