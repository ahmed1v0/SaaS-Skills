"""Static checks for public development fixtures and progressive disclosure."""
import json
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1] / "saas-builder"


class WorkflowIntelligenceTests(unittest.TestCase):
    def test_briefs_and_gold_are_separate_and_complete(self):
        briefs = json.loads((HERE / "workflow-intelligence-briefs.json").read_text(encoding="utf8"))
        gold = json.loads((HERE / "workflow-intelligence-gold.json").read_text(encoding="utf8"))
        self.assertEqual(8, len(briefs))
        self.assertEqual(len(briefs), len({b["id"] for b in briefs}))
        self.assertEqual({b["id"] for b in briefs}, set(gold))
        for b in briefs:
            self.assertEqual({"id", "prompt"}, set(b))
            self.assertTrue(b["prompt"].strip())
            for key in ("requirements", "questions"):
                concepts = gold[b["id"]][key]
                self.assertEqual(len(concepts), len(set(concepts)))
                self.assertTrue(all(isinstance(c, str) and c for c in concepts))
            self.assertTrue(gold[b["id"]]["requirements"])
        self.assertEqual([], gold["simple-label-edit"]["questions"])

    def test_core_and_workflow_reference_contract(self):
        core = (SKILL / "SKILL.md").read_text(encoding="utf8")
        self.assertLessEqual(len(core.split()), 1000)
        self.assertIn('version: "0.7.0"', core)
        guide = SKILL / "references" / "workflow-contracts.md"
        for section in re.split(r"^## ", guide.read_text(encoding="utf8"), flags=re.M)[1:]:
            for field in ("Discover/reuse", "Ask if unresolved", "Implement/invariants", "Verify", "Defer"):
                self.assertIn(f"**{field}:**", section)
        for path in (SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))):
            for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
                link = link.split("#", 1)[0]
                if link and "://" not in link and not link.startswith("mailto:"):
                    self.assertTrue((path.parent / link).is_file(), f"{path.name}: {link}")


if __name__ == "__main__":
    unittest.main()
