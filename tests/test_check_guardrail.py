import glob, os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from check_guardrail import score

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestChecker(unittest.TestCase):
    def test_every_template_scores_100(self):
        paths = glob.glob(os.path.join(ROOT, "templates", "*", "GUARDRAIL.md"))
        self.assertEqual(len(paths), 8)
        for p in paths:
            total, _ = score(open(p).read())
            self.assertEqual(total, 100, p)

    def test_weak_example_scores_low(self):
        total, _ = score(open(os.path.join(ROOT, "examples", "weak-guardrail.md")).read())
        self.assertLess(total, 70)

    def test_empty_scores_zero(self):
        self.assertEqual(score("")[0], 0)

    def test_weights_sum_to_100(self):
        _, results = score("")
        self.assertEqual(sum(w for _, _, w in results), 100)

if __name__ == "__main__":
    unittest.main()
