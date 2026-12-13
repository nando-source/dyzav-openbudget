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


def audit_dataset(payload):
    """Validate the synthetic dataset envelope and audit all records or none."""
    if not isinstance(payload, dict) or payload.get('synthetic') is not True:
        raise ValueError('Prototype accepts only explicitly synthetic datasets')
    records = payload.get('records')
    if not isinstance(records, list):
        raise ValueError('records must be a list')
    seen = set()
    results = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f'records[{index}] must be an object')
        record_id = record.get('id')
        if not isinstance(record_id, str) or not record_id.strip():
            raise ValueError(f'records[{index}].id must be a nonempty string')
        if record_id in seen:
            raise ValueError(f'records[{index}].id is duplicated')
        seen.add(record_id)
        try:
            results.append(audit(record))
        except (ValueError, ArithmeticError) as exc:
            raise ValueError(f'records[{index}]: {exc}') from exc
    return results


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON key: {key}')
        result[key] = value
    return result


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print('Usage: python audit.py DATASET.json', file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding='utf-8') as f:
            payload = json.load(f, object_pairs_hook=unique_keys)
        results = audit_dataset(payload)
    except (OSError, ValueError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(results, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
