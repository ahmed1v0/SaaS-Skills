import json
from pathlib import Path
import tempfile
import unittest

from eval_protocol import activation_signal, decode_reply, response_schema, unresolved_jobs


class ProtocolTests(unittest.TestCase):
    def test_schema_does_not_encode_expected_answer(self):
        schema = response_schema({"B": "one", "A": "two", "C": "three"})
        self.assertEqual(["A", "B", "C", "AB", "AC", "BC", "ABC"],
                         schema["properties"]["choices"]["enum"])
        self.assertFalse(schema["additionalProperties"])

    def test_strict_reply(self):
        self.assertEqual("AB", decode_reply('{"choices":"AB","answer":"ok"}', "AB")["choices"])
        for invalid in ('not JSON', '[]', '{"choices":"BA","answer":"ok"}',
                        '{"choices":"AA","answer":"ok"}', '{"choices":"A","answer":" "}',
                        '{"choices":"A","answer":1}', '{"choices":"A","answer":"ok","extra":1}'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                decode_reply(invalid, "AB")

    def test_activation_signal(self):
        marker = "a-random-secret"
        reply = decode_reply(json.dumps(dict(choices="A", answer="ok", activation_probe=marker)), "AB", True)
        self.assertEqual("observed", activation_signal(reply, marker))
        self.assertEqual("not_observed", activation_signal({}, marker))
        self.assertEqual("unexpected_marker", activation_signal({"activation_probe": "guess"}, marker))

    def test_unresolved_replay_preserves_trial_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "results.jsonl"
            rows = [dict(id="c01", arm="A", repeat=2, error="ValueError"),
                    dict(id="c02", arm="auto", repeat=1, exact=True)]
            path.write_text("\n".join(map(json.dumps, rows)), encoding="utf8")
            cases = [{"id": "c01"}, {"id": "c02"}]
            self.assertEqual([(cases[0], "A", 2)], unresolved_jobs([path], cases))
            with self.assertRaises(ValueError):
                unresolved_jobs([path, path], cases)


if __name__ == "__main__":
    unittest.main()
