"""Dependency rehearsal. A supported target means derivable under the selected drafts."""
from pathlib import Path
import json
import hashlib
import argparse

ROOT=Path(__file__).resolve().parent.parent

def closure(rules,disabled):
    reached=set()
    while True:
        added={t for name,t,reqs in rules if name not in disabled and set(reqs)<=reached}
        if added<=reached: return reached
        reached|=added

def run():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--without',action='append',default=[])
    args=ap.parse_args()
    data=json.loads((ROOT/'routes/opening.json').read_text())
    for path,h in data['sha256'].items():
        if hashlib.sha256(ROOT.joinpath(path).read_bytes()).hexdigest()!=h:
            raise ValueError('Review text changed: '+path)
    rules=data['rules']
    names={name for name,t,r in rules}
    targets={t for name,t,r in rules}
    if len(names)!=len(rules) or set(args.without)-names:
        raise ValueError('Duplicate route or unknown exclusion')
    if set(data['sources'])!=names or set(data['sources'].values())-data['sha256'].keys():
        raise ValueError('Missing source')
    for name,t,prereqs in rules:
        if set(prereqs)-targets: raise ValueError('Dangling prerequisite for '+name)
    blocked=set(data['rejected'])
    if blocked-names: raise ValueError('Unknown rejection')
    if closure([('a','x',['y']),('b','y',['x'])],set()): raise ValueError('Self-support')
    base=closure(rules,blocked)
    if 'strong_h3' in base or 'all_races' in base: raise ValueError('Overclaim')
    for off,present,absent in data['rehearsals']:
        result=closure(rules,blocked|set(off))
        if not set(present)<=result or set(absent)&result:
            raise ValueError(('Unexpected dependencies',off))
    print('Opening arguments only. Every inferred conclusion is hypothetical.')
    print('Fingerprints',len(data['sha256']),'rehearsals',len(data['rehearsals']))
    print('Rejected routes:',', '.join(sorted(blocked)))
    result=closure(rules,blocked|set(args.without))
    for t in sorted(targets):
        active=[name for name,u,reqs in rules if u==t and name not in blocked and name not in args.without and set(reqs)<=result]
        print(t,'via',','.join(active) if active else 'NO ROUTE')
    print('Lost on request:',', '.join(sorted(base-result)) or 'none')

if __name__=='__main__':
    run()
