"""Compare route failures before and after the second research wave."""
import argparse
import hashlib
import json
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'routes'))
from check import closure

def verify(condition,reason):
    if not condition:
        raise ValueError(reason)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--without',action='append',default=[])
    args=ap.parse_args()
    data=json.loads((root/'routes/opening.json').read_text())
    hashes=data['sha256'].copy()
    for line in (root/'routes2/texts.sha256').read_text().splitlines():
        digest,path=line.split('  ',1)
        hashes[path]=digest
    for path,h in hashes.items():
        verify(hashlib.sha256(root.joinpath(path).read_bytes()).hexdigest()==h,path)
    first=data['rules']
    rejected=set(data['rejected'])
    initial=closure(first,rejected)
    shared=[('residues','residual_charge',[]),('harmony','harmonic_approx',[])]
    # Refine the opening map to show the dependencies BOTH versions share.
    rows=[]
    for name,target,inputs in first:
        req=inputs[:]
        if name=='A6_8':req.append('residual_charge')
        if name=='A9_10':req.append('harmonic_approx')
        rows.append((name,target,req))
    rows+=shared+[
        ('U2_5','arbitrary_locations',['residual_charge']),
        ('R1','prefix_law',['arbitrary_locations','harmonic_approx']),
        ('R2_3','allocation',['arbitrary_locations']),
        ('U6_9','scattered_lower',['arbitrary_locations','basic_prime_estimates']),
        ('J','optimized_locations',['scattered_lower','harmonic_approx']),
        ('K','finite_transition',['optimized_locations']),
        ('V','rare_endpoint',['optimized_locations']),
        ('X','exact_cut',[]),
        ('Y','binary_thresholds',['exact_cut']),
        ('Z','six_choices',['binary_thresholds']),
        ('finite_rule','finite_greedy',['allocation']),
        ('same_primes','pointwise_prime_list',['optimized_locations']),
        ('no_gcd','cut_without_divisor',['exact_cut']),
        ('binary_exact','exact_binary_for_six',['six_choices'])]
    rejected|={'finite_rule','same_primes','no_gcd','binary_exact'}
    targets={t for _,t,_ in rows}
    names={n for n,_,_ in rows}
    verify(len(names)==len(rows) and not set(args.without)-names,'Check route names')
    verify(all(set(r)<=targets for _,_,r in rows),'Missing prerequisite')
    final=closure(rows,rejected)
    verify(initial<=final and 'all_races' not in final,'Opening or unrestricted')
    verify(not {'finite_greedy','exact_binary_for_six','pointwise_prime_list','cut_without_divisor'}&final,'Rejected inference')
    cases=[
        (['A6_8'], ['prefix_law','allocation','prefix_inverse','optimized_locations'],['individual_large_budget']),
        (['A6_8','U2_5'],['exact_cut','small_budget_H3'],['prefix_law','allocation','optimized_locations']),
        (['U2_5'],['prefix_law','allocation','exact_cut'],['scattered_lower']),
        (['residues'],['exact_cut','binary_thresholds'],['allocation','prefix_law','optimized_locations']),
        (['harmony'],['allocation','arbitrary_locations','exact_cut'],['prefix_law','optimized_locations']),
        (['K'],['optimized_locations','rare_endpoint'],['finite_transition']),
        (['V'],['optimized_locations','finite_transition'],['rare_endpoint']),
        (['X'],['optimized_locations','allocation'],['binary_thresholds','six_choices']),
        (['Y'],['exact_cut','optimized_locations'],['binary_thresholds','six_choices']),
        (['Z'],['binary_thresholds','exact_cut'],['six_choices'])]
    for off,keep,lose in cases:
        result=closure(rows,rejected|set(off))
        verify(set(keep)<=result and not set(lose)&result,off)
    print('Hypothetical routes. No result receives a review grade.')
    print('Source hashes',len(hashes),'scenarios',len(cases))
    print('Rejected in either wave',*sorted(rejected))
    for off in (['A6_8'],['U2_5'],['residues'],['harmony'],['X'],args.without):
        blocked=rejected|set(off)
        before=initial-closure(first,blocked)
        after=final-closure(rows,blocked)
        print('Disabled',','.join(off) or 'none')
        print('Earlier targets recovered through a second route',*sorted(before-after))
        print('Currently lost',*sorted(after))

if __name__=='__main__':
    main()
