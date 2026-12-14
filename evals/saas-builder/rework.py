"""Aggregate observed interaction logs; do not infer human corrections from model text."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import median


def summarize(sessions):
    groups = defaultdict(list)
    seen = set()
    fields = ('user_turns', 'agent_turns', 'clarification_questions', 'redundant_questions',
              'correction_turns', 'rework_minutes', 'elapsed_minutes')
    for row in sessions:
        key = (row['task'], row['arm'], row['repeat'])
        if key in seen or type(row['completed']) is not bool:
            raise ValueError('duplicate or invalid session')
        seen.add(key)
        if any(type(row[k]) is not int or row[k] < 0 for k in fields):
            raise ValueError('counts/minutes must be nonnegative integers')
        if (row['redundant_questions'] > row['clarification_questions'] or
                row['correction_turns'] > row['user_turns'] or row['rework_minutes'] > row['elapsed_minutes']):
            raise ValueError('inconsistent session counts')
        groups[row['arm']].append(row)
    return {arm: dict(attempted=len(rows), completed=sum(r['completed'] for r in rows),
                      totals={k: sum(r[k] for r in rows) for k in fields},
                      median_completed={k: median(r[k] for r in rows if r['completed'])
                                        for k in fields} if any(r['completed'] for r in rows) else None)
            for arm, rows in sorted(groups.items())}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sessions', type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(json.loads(args.sessions.read_text(encoding='utf8'))), indent=2))
