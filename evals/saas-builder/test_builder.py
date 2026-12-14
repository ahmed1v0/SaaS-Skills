import json
from pathlib import Path
import tempfile
import unittest

from run import HERE, install, load_cases, metrics, parse, question, schema


class BuilderTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases(HERE / "dev-cases.json")
        self.case = self.cases[0]
        self.gold = {x["id"]: x["expected"] for x in self.case["items"]}

    def test_dataset_and_no_gold_in_prompt_or_schema(self):
        self.assertEqual(12, len(self.cases))
        self.assertEqual(76, sum(len(c["items"]) for c in self.cases))
        self.assertNotIn('"expected"', question(self.case))
        self.assertEqual(set(self.gold), set(schema(self.case)["required"]))
        self.assertEqual(5, len(next(iter(schema(self.case)["properties"].values()))["enum"]))

    def test_parse_rejects_invalid_missing_extra_and_duplicate(self):
        self.assertEqual(self.gold, parse(json.dumps(self.gold), self.case))
        for invalid in ([], {}, dict(self.gold, extra="ASK"), dict(self.gold, s1="BAD")):
            with self.assertRaises(ValueError):
                parse(json.dumps(invalid), self.case)
        duplicate = json.dumps(self.gold)[:-1] + ', "s1":"REUSE"}'
        with self.assertRaises(ValueError):
            parse(duplicate, self.case)

    def test_unresolved_counts_against_attempted_accuracy(self):
        rows = [dict(case=self.case["id"], decisions=self.gold, seconds=1),
                dict(case=self.case["id"], error="timeout", seconds=2)]
        result = metrics(rows, self.cases)
        self.assertEqual(.5, result["attempted_accuracy"])
        self.assertEqual(1, result["valid_accuracy"])
        self.assertEqual(.5, result["labels"]["ASK"]["recall"])
        self.assertEqual(1, result["labels"]["ASK"]["precision"])
        self.assertEqual(1, result["unresolved"])

    def test_distinct_skill_variants_and_baseline(self):
        hashes = []
        for arm in "ABCDE":
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                hashes.append(install(root, arm))
                self.assertEqual(arm != "A", (root / ".agents/skills").exists())
        self.assertIsNone(hashes[0])
        self.assertEqual(4, len(set(hashes[1:])))


if __name__ == "__main__":
    unittest.main()
