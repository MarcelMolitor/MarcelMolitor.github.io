"""Run a bounded, reproducible source inventory audit; no evidence claims."""
import argparse
import json
from pathlib import Path
from audit_source_status import audit_registry

SEEDS = {'10.1111/j.1476-5381.2011.01673.x', '10.1038/s41401-021-00853-8', '10.1186/s12974-015-0419-0'}

def plan(inventory, batch_size, batch_index):
    identifiers = {(r['kind'], r['identifier']) for r in inventory['sources']}
    priority = {('doi', d) for d in SEEDS}
    remaining = sorted(identifiers - priority)
    batches = max(1, (len(remaining) + batch_size - 1) // batch_size)
    index = batch_index % batches
    selected = priority | set(remaining[index * batch_size:(index + 1) * batch_size])
    return selected, identifiers | priority, index, batches

def self_test():
    sample = {'sources': [{'kind': 'pmid', 'identifier': str(i)} for i in range(1, 6)]}
    a, total, index, batches = plan(sample, 2, 0)
    b, _, _, _ = plan(sample, 2, 1)
    c, _, _, _ = plan(sample, 2, 2)
    assert batches == 3 and index == 0
    assert a | b | c == total
    assert a & b == {('doi', d) for d in SEEDS}
    assert plan(sample, 2, 3)[0] == a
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
    inventory = json.loads(Path(args.inventory).read_text(encoding='utf-8'))
    selected, total, index, batches = plan(inventory, args.batch_size, args.batch_index)
    data = {'literature': [{'pmid': v} for k, v in sorted(selected) if k == 'pmid']}
    rows = audit_registry(data, [v for k, v in sorted(selected) if k == 'doi'])
    print(json.dumps({'batch_index': index, 'batch_count': batches,
                      'total_candidate_identifiers': len(total),
                      'selected_identifiers': len(selected),
                      'deferred_identifiers': len(total - selected),
                      'results': rows}, indent=2))

if __name__ == '__main__':
    main()
