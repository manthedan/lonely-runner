"""Phase 7 independent certificate and real races, using only the project oracle and stdlib."""
from fractions import Fraction as F
from pathlib import Path
import sys

for parent in Path(__file__).resolve().parents:
    for root in (parent.joinpath('native'), parent.joinpath('base','native')):
        if root.joinpath('oracle.py').is_file():
            sys.path.insert(0,str(root))
            break
    else:
        continue
    break
import oracle
from bounds import need
from hostile import discarded, tight, invisible
from interval import certificate
from lifts import real_tests

def controls():
    for V,N in oracle.CANONICAL_SETS.values():
        need(oracle.exact_p_N(V,N)==oracle.exact_p_N([3*v for v in V],N),'dilation')
    need(oracle.verify_f_kill_mass() and oracle.verify_g2_barrier_exact()
         and oracle.verify_239_240_exact() and oracle.exact_L([1,3,4,7])[0]==F(1,5))
    print('Oracle canonical dilation x3',len(oracle.CANONICAL_SETS),'and four controls')

if __name__=='__main__':
    controls()
    real_tests(oracle)
    discarded()
    tight(oracle)
    invisible()
    certificate()
    print('PASS exact checks, no asymptotic or formal inference from isolated races')
