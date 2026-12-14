import unittest
from capability_score import score_capabilities


class CapabilityScoreTests(unittest.TestCase):
    def setUp(self):
        self.gold = {'x': {'capabilities_required': ['authorization', 'inventory'],
                           'capabilities_optional': ['audit']}}
        base = dict(case='x', model='m', effort='low', repeat=1)
        self.rows = [dict(base, trial='a', arm='A'), dict(base, trial='b', arm='C'),
                     dict(base, trial='c', arm='C', repeat=2, error='timeout')]
        self.annotations = {'a': {'capabilities_selected': ['inventory', 'subscriptions']},
                            'b': {'capabilities_selected': ['authorization', 'inventory', 'audit']}}

    def test_precision_recall_overreach_and_unresolved(self):
        report = score_capabilities(self.rows, self.gold, self.annotations)
        self.assertEqual(.5, report['A']['precision'])
        self.assertEqual(.5, report['A']['overreach_rate'])
        self.assertEqual(1, report['C']['precision'])
        self.assertEqual(.5, report['C']['attempted_recall'])
        self.assertEqual(1, report['C']['valid_recall'])
        self.assertEqual(.5, report['C']['exact_route_rate'])
        self.assertEqual(50, report['C']['matched_recall_lift_pp'])
        self.assertEqual(1, report['C']['unresolved'])

    def test_invalid_annotations(self):
        for labels in (['inventory', 'inventory'], ['imaginary'], 'inventory'):
            with self.subTest(labels=labels), self.assertRaises(ValueError):
                score_capabilities(self.rows, self.gold, dict(self.annotations, b={'capabilities_selected': labels}))
        with self.assertRaises(ValueError):
            score_capabilities(self.rows, self.gold, {'a': self.annotations['a']})

    def test_no_capability_negative_control(self):
        gold = {'x': {'capabilities_required': [], 'capabilities_optional': []}}
        result = score_capabilities(self.rows[:1], gold, {'a': {'capabilities_selected': []}})['A']
        self.assertEqual(1, result['exact_route_rate'])
        self.assertIsNone(result['precision'])
        self.assertIsNone(result['attempted_recall'])


if __name__ == '__main__':
    unittest.main()
