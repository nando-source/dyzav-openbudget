"""Offline screening prototype. No external services or accusation engine."""
import json
import sys
from decimal import Decimal, InvalidOperation


def number(value):
    if value is None:
        return None
    if isinstance(value, (bool, float)):
        raise ValueError('Use exact decimal strings or integers')
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError('Invalid decimal') from exc
    if not result.is_finite() or result < 0:
        raise ValueError('Expected finite nonnegative amount')
    return result


def audit(record):
    fields = ('budget', 'committed', 'paid', 'physical_percent')
    v = {k: number(record.get(k)) for k in fields}
    flags = [{'rule': 'missing_field', 'field': k} for k in fields if v[k] is None]
    b, c, p, physical = (v[k] for k in fields)
    if physical is not None and physical > 100:
        raise ValueError('Physical progress must be 0–100')
    for left, right, rule in [(p,b,'paid_above_budget'),(c,b,'commitment_above_budget'),(p,c,'paid_above_commitment')]:
        if left is not None and right is not None and left > right:
            flags.append({'rule':rule,'difference':str(left-right)})
    if b is not None and b > 0 and p is not None and physical is not None:
        gap = p / b * 100 - physical
        if gap > 20:
            flags.append({'rule':'progress_gap','percentage_points':str(gap)})
    return {'id':record['id'],'flags':flags,'interpretation':'Screening only; requires human review.'}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        payload = json.load(f)
    if payload.get('synthetic') is not True:
        raise ValueError('Prototype accepts only explicitly synthetic datasets')
    print(json.dumps([audit(r) for r in payload['records']], indent=2))
