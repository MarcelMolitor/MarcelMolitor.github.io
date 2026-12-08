"""Conservative Crossref update screening; absence of flags is not clearance."""
import argparse
import datetime
import json
from urllib.parse import quote
from urllib.request import Request, urlopen


def classify(record):
    updates = record.get('updated-by', [])
    if not isinstance(updates, list):
        raise ValueError('unexpected updated-by format')
    kinds = [str(x.get('type', '')).lower() for x in updates]
    if any('retract' in k or 'withdraw' in k for k in kinds):
        return 'retraction_or_withdrawal_flag'
    if updates:
        return 'update_requires_review'
    return 'no_update_reported_not_clearance'


def audit(doi):
    result = {'doi': doi, 'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    try:
        url = 'https://api.crossref.org/works/' + quote(doi, safe='')
        with urlopen(Request(url, headers={'User-Agent': 'MOLITORResearchSourceAudit/1.0'}), timeout=15) as response:
            record = json.load(response)['message']
        if record['DOI'].lower() != doi.lower():
            raise ValueError('DOI mismatch')
        result.update(status=classify(record), updates=record.get('updated-by', []), source=url)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        result.update(status='unverified', error=str(exc))
    return result


def self_test():
    cases = [({}, 'no_update_reported_not_clearance'),
             ({'updated-by': [{'type': 'retraction'}]}, 'retraction_or_withdrawal_flag'),
             ({'updated-by': [{'type': 'withdrawal'}]}, 'retraction_or_withdrawal_flag'),
             ({'updated-by': [{'type': 'correction'}]}, 'update_requires_review'),
             ({'updated-by': [{'type': 'expression-of-concern'}]}, 'update_requires_review'),
             ({'updated-by': [{}]}, 'update_requires_review')]
    for record, expected in cases:
        assert classify(record) == expected
    print(f'{len(cases)} synthetic classification tests passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('doi', nargs='*')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
    if args.doi:
        print(json.dumps([audit(d) for d in args.doi], indent=2))
