"""Assumption tests for double and triple replacement proofs. No assurance grades."""
import argparse
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'routes'))
from check import closure

def require(cond,*data):
    if not cond:
        raise ValueError(data)

rules=[
 ('X','cells',[]),
 ('U4','residue',[]),
 ('U5','assignment',['residue']),
 ('mean','density',[]),
 ('Y','threshold',['cells','density']),
 ('low','cancellation',['cells']),
 ('C','inbound_certificate',[]),
 ('B','even_bounded',['cancellation','threshold','inbound_certificate']),
 ('H9','reserve_certificate',[]),
 ('H','even_bounded',['cancellation','threshold','reserve_certificate']),
 ('A','truncation',['density','residue']),
 ('even_all','even_general',['even_bounded','truncation']),
 ('specialize','even_step_one',['even_general']),
 ('alternate','even_step_one',['even_bounded','residue','density']),
 ('F','odd_certificate',[]),
 ('D','terminal_bounded',['cells','density','odd_certificate']),
 ('D8','terminal_general',['terminal_bounded','truncation']),
 ('P','moving_sites',['terminal_general']),
 ('finite','finite_moves',['cells']),
 ('L','additive',['cells','assignment']),
 ('S','uniform_error_example',['additive','density']),
 ('J','arithmetic',['assignment']),
 ('T1','terminal_transition',['terminal_general','additive']),
 ('T2','even_transition',['even_general','additive']),
 ('eval1','terminal_coefficient',['terminal_transition','arithmetic']),
 ('eval2','even_coefficient',['even_transition','arithmetic'])]
labels={n for n,t,pre in rules}
full=closure(rules,set())
focus=['even_step_one','even_general','terminal_general','moving_sites','additive',
       'terminal_coefficient','even_coefficient']
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--without',action='append',default=[])
    args=ap.parse_args()
    lines=(root/'routes3/texts.sha256').read_text().splitlines()
    for line in lines:
        h,p=line.split('  ',1)
        require(sha256(root.joinpath(p).read_bytes()).hexdigest()==h,p)
    require(len(labels)==len(rules) and not set(args.without)-labels,'bad rule label')
    require(full=={t for n,t,pre in rules} and set(focus)<=full,'dangling')
    tests=[
     (['B'],['even_general'],[]),
     (['H'],['even_general'],[]),
     (['B','H'],['terminal_general','threshold'],['even_step_one','even_general']),
     (['C','H9'],['terminal_coefficient'],['even_general']),
     (['A'],['even_step_one','additive'],['even_general','terminal_general']),
     (['low'],['threshold','terminal_coefficient'],['even_step_one']),
     (['F'],['even_coefficient','finite_moves'],['moving_sites','terminal_general']),
     (['U4'],['threshold','even_bounded','terminal_bounded'],['even_step_one','terminal_general','additive']),
     (['J'],['terminal_transition','even_transition'],['terminal_coefficient','even_coefficient']),
     (['Y'],['terminal_general','moving_sites','additive'],['even_general']),
     (['X'],['residue'],['finite_moves','terminal_general','even_general','additive'])]
    for off,yes,no in tests:
        got=closure(rules,set(off))
        require(set(yes)<=got and not set(no)&got,off)
    print('Frozen sources',len(lines),'assumption tests',len(tests))
    print('Minimal failures of size at most two, for the routes modeled here')
    for t in focus:
        failing=[]
        for k in (1,2):
            for group in combinations(sorted(labels),k):
                if any(set(v)<=set(group) for v in failing):
                    continue
                if t not in closure(rules,set(group)):
                    failing.append(group)
        print(t,*['+'.join(g) for g in failing])
    print('Requested losses',*sorted(full-closure(rules,set(args.without))))
if __name__=='__main__':
    main()
