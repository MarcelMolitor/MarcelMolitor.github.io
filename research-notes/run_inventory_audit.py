"""Run a bounded, reproducible source inventory audit; no evidence claims."""
import argparse
import json
import hashlib
from pathlib import Path
from audit_source_status import audit_registry, valid_pmid

SEEDS = {'10.1111/j.1476-5381.2011.01673.x', '10.1038/s41401-021-00853-8', '10.1186/s12974-015-0419-0'}

def plan(inventory, batch_size, batch_index):
    if type(batch_size) is not int or not 1 <= batch_size <= 30 or type(batch_index) is not int or batch_index < 0:
        raise ValueError('invalid batch parameters')
    identifiers = {(r['kind'], r['identifier']) for r in inventory['sources']}
    if any(k not in {'doi','pmid'} or not isinstance(v,str) or not v.strip() for k,v in identifiers):
        raise ValueError('invalid candidate identifiers')
    priority = {('doi', d) for d in SEEDS}
    remaining = sorted(identifiers - priority)
    batches = max(1, (len(remaining) + batch_size - 1) // batch_size)
    index = batch_index % batches
    selected = priority | set(remaining[index * batch_size:(index + 1) * batch_size])
    return selected, identifiers | priority, index, batches

def validate_coverage(selected, rows):
    expected = {k.upper() + ':' + v for k, v in selected}
    reported = [row['identifier'] for row in rows]
    if len(reported) != len(set(reported)) or set(reported) != expected:
        raise ValueError('screening results do not exactly cover selected identifiers')
    allowed = {'unverified','no_update_reported_not_clearance',
               'retraction_or_withdrawal_flag','update_requires_review'}
    for row in rows:
        for provider in ('crossref','pubmed'):
            if row[provider]['status'] not in allowed:
                raise ValueError('invalid provider screening status')
    return True


def self_test():
    sample = {'sources': [{'kind': 'pmid', 'identifier': str(i)} for i in range(1, 6)]}
    a, total, index, batches = plan(sample, 2, 0)
    b, _, _, _ = plan(sample, 2, 1)
    c, _, _, _ = plan(sample, 2, 2)
    if not (batches == 3 and index == 0 and a | b | c == total and a & b == {('doi', d) for d in SEEDS} and plan(sample, 2, 3)[0] == a):
        raise AssertionError('Batch planning regression')
    print('4 batch planning tests passed')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory', default='source-inventory.json')
    parser.add_argument('--batch-size', type=int, default=20)
    parser.add_argument('--batch-index', type=int, default=0)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not 1 <= args.batch_size <= 30 or args.batch_index < 0:
        parser.error('batch size must be 1–30 and index nonnegative')
    raw = Path(args.inventory).read_bytes()
    inventory = json.loads(raw)
    selected, total, index, batches = plan(inventory, args.batch_size, args.batch_index)
    data = {'literature': [{'pmid': v} for k, v in sorted(selected) if k == 'pmid' and valid_pmid(v)]}
    rows = audit_registry(data, [v for k, v in sorted(selected) if k == 'doi'])
    for k, v in sorted(selected):
        if k == 'pmid' and not valid_pmid(v):
            rows.append({'identifier': 'PMID:'+v, 'doi': None,
                         'pubmed': {'status':'unverified','error':'invalid candidate PMID'},
                         'crossref': {'status':'unverified','error':'no unique DOI from PMID'}})
    validate_coverage(selected, rows)
    print(json.dumps({'batch_index': index, 'batch_count': batches,
                      'inventory_sha256': hashlib.sha256(raw).hexdigest(),
                      'coverage_verified': True,
                      'total_candidate_identifiers': len(total),
                      'selected_identifiers': len(selected),
                      'deferred_identifiers': len(total - selected),
                      'results': rows}, indent=2))

if __name__ == '__main__':
    main()
