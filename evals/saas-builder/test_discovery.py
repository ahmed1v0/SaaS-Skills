import unittest
from discovery import blind, score
from rework import summarize


class DiscoveryTests(unittest.TestCase):
    def test_blind_and_attempted_recall(self):
        base = dict(case='x', arm='A', model='m', effort='low', prompt='p', seconds=1)
        rows = [dict(base, trial='1', repeat=1, answer='a'), dict(base, trial='2', repeat=2, error='timeout')]
        self.assertEqual([{'trial':'1','case':'x','prompt':'p','answer':'a'}], blind(rows, 1))
        gold = {'x': {'requirements':['r'], 'questions':['q']}}
        a = {'1': dict(requirements_matched=['r'], requirements_proposed=1, questions_matched=['q'],
                       questions_proposed=2, critical=0, invented=0, unjustified=0, redundant=1)}
        result = score(rows, gold, a)['A']
        self.assertEqual(.5, result['questions_attempted_recall'])
        self.assertEqual(.5, result['questions_precision'])
        self.assertEqual(1, result['questions_valid_recall'])
        self.assertEqual(1, result['unresolved'])
        a['1']['questions_matched'] = ['q', 'q']
        with self.assertRaises(ValueError):
            score(rows, gold, a)

    def test_rework_reports_incomplete_sessions(self):
        row = dict(task='x', arm='A', repeat=1, completed=True, user_turns=3, agent_turns=3,
                   clarification_questions=2, redundant_questions=1, correction_turns=1,
                   rework_minutes=2, elapsed_minutes=5)
        result = summarize([row, dict(row, repeat=2, completed=False)])['A']
        self.assertEqual(2, result['attempted'])
        self.assertEqual(1, result['completed'])
        self.assertEqual(6, result['totals']['user_turns'])
        with self.assertRaises(ValueError):
            summarize([dict(row, correction_turns=4)])


if __name__ == '__main__':
    unittest.main()
