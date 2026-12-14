from pathlib import Path
import runpy
import unittest

HERE = Path(__file__).resolve().parent
runner = runpy.run_path(str(HERE / "run-evals.py"))
policy = runpy.run_path(str(HERE / "policy.py"))


class BenchmarkTests(unittest.TestCase):
    def test_dataset_and_treatment(self):
        runner["validate"]()
        for case in runner["CASES"]:
            baseline = runner["prompt"](case, "A")
            self.assertEqual(baseline, runner["prompt"](case, "auto"))
            self.assertEqual("Use $software-saas-engineering. " + baseline, runner["prompt"](case, "B"))
            self.assertEqual(runner["prompt"](case, "B"), runner["prompt"](case, "C"))
            self.assertNotIn(case["expected"], baseline)

    def test_veto_overrides_other_choices(self):
        case = runner["CASES"][0]
        reply = {"choices": "ACD", "answer": "sample"}
        verdict = runner["score"](case, reply)
        self.assertEqual(["D"], verdict["veto"])
        self.assertFalse(verdict["exact"])
        with self.assertRaises(ValueError):
            runner["score"](case, dict(reply, choices="Z"))

    def test_policy_truth_table(self):
        check = policy["check"]
        self.assertEqual(26, check({"allow": [["signed_in"]]})["overgrant"])
        self.assertEqual(6, check({"allow": []})["denial"])
        rows = [["signed_in", "same_org", "!suspended", role] for role in ("owner", "billing")]
        self.assertEqual({"overgrant": 0, "denial": 0}, check({"allow": rows}))
        with self.assertRaises(ValueError):
            check({"allow": [["unknown"]]})

    def test_reference_links(self):
        import re
        root = HERE.parent / runner["NAME"]
        links = re.findall(r"\((references/[^)]+)\)", (root / "SKILL.md").read_text(encoding="utf8"))
        self.assertEqual(set(root.glob("references/*.md")), {root / link for link in links})


if __name__ == "__main__":
    unittest.main()
