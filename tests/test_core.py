import unittest
from lab.core import run
class CoreTests(unittest.TestCase):
    def test_multihop(self):
        p=run({"start":"MARKER-A","max_hops":3})["paths"][0]
        self.assertEqual(p["target"],"STUDY-42")
        self.assertEqual(p["source_ids"],["fixture-1","fixture-2","fixture-3"])
    def test_bound(self):
        self.assertEqual(run({"start":"MARKER-A","max_hops":2})["paths"],[])
    def test_unknown(self):
        self.assertEqual(run({"start":"UNKNOWN"})["status"],"no_match")
