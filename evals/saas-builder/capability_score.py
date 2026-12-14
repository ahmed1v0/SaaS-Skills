"""Score blinded capability routing annotations without inferring activation from output."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

CAPABILITIES = frozenset('authentication authorization organizations tenancy account-lifecycle inventory procurement sales resources approvals master-data payments invoices balances reconciliation subscriptions entitlements crm reporting audit documents notifications administration localization external-apis webhooks jobs retries idempotency ai ux production architecture testing mvp cost'.split())


def ratio(n, d):
    return round(n / d, 4) if d else None


def checked_labels(values):
    if not isinstance(values, list) or any(not isinstance(v, str) for v in values):
        raise ValueError('capability labels must be a list of strings')
    labels = set(values)
    if len(labels) != len(values) or not labels <= CAPABILITIES:
        raise ValueError('duplicate or unknown capability')
    return labels


def score_capabilities(rows, gold, annotations):
    if not rows or len({r['trial'] for r in rows}) != len(rows):
        raise ValueError('empty or duplicate trials')
    if len({(r['case'], r['arm'], r['repeat']) for r in rows}) != len(rows):
        raise ValueError('duplicate case/arm/repeat')
    if len({(r['model'], r['effort']) for r in rows}) != 1:
        raise ValueError('mixed model or effort')
    valid = {r['trial'] for r in rows if 'error' not in r}
    if set(annotations) != valid:
        raise ValueError('annotations must match all and only valid trials')
    groups = defaultdict(list)
    for row in rows:
        g = gold[row['case']]
        required = checked_labels(g['capabilities_required'])
        optional = checked_labels(g['capabilities_optional'])
        if required & optional:
            raise ValueError('required/optional overlap')
        failed = 'error' in row
        selected = set() if failed else checked_labels(annotations[row['trial']]['capabilities_selected'])
        allowed = required | optional
        groups[row['arm']].append(dict(key=(row['case'], row['repeat']), unresolved=failed,
            required=len(required), selected=len(selected), found=len(selected & required),
            justified=len(selected & allowed), excess=len(selected - allowed),
            exact=not failed and required <= selected <= allowed))
    baseline = {r['key']: r for r in groups.get('A', [])}
    result = {}
    for arm, trials in sorted(groups.items()):
        totals = {k: sum(r[k] for r in trials) for k in ('required', 'selected', 'found', 'justified', 'excess', 'exact', 'unresolved')}
        totals.update(attempted=len(trials), precision=ratio(totals['justified'], totals['selected']),
            attempted_recall=ratio(totals['found'], totals['required']),
            valid_recall=ratio(totals['found'], sum(r['required'] for r in trials if not r['unresolved'])),
            exact_route_rate=ratio(totals['exact'], len(trials)),
            overreach_rate=ratio(totals['excess'], totals['selected']))
        if arm != 'A':
            pairs = [(baseline[r['key']], r) for r in trials if r['key'] in baseline]
            if pairs:
                denominator = sum(a['required'] for a, _ in pairs)
                totals['matched_trials'] = len(pairs)
                totals['matched_recall_lift_pp'] = round(100 * sum(b['found'] - a['found'] for a, b in pairs) / denominator, 2) if denominator else None
        result[arm] = totals
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ('results', 'gold', 'annotations'):
        parser.add_argument('--' + field, type=Path, required=True)
    args = parser.parse_args()
    def read(path):
        return json.loads(path.read_text(encoding='utf8'))
    print(json.dumps(score_capabilities(read(args.results), read(args.gold), read(args.annotations)), indent=2))
