"""Test dependencies of the chair synthesis, conditional on the indicated arguments."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'routes'))
from check import closure
sys.path.insert(0, str(root))
from routes3.check import rules as previous
rules=previous+[
    ('W','projection',['cells','residue','assignment']),
    ('K1','terminal_floor',['projection','density']),
    ('I','masked_inverse',[]),
    ('J3','bounded_geometry',['cells']),
    ('J6','arc',['bounded_geometry','projection','masked_inverse']),
    ('R','strip',[]),
    ('R5','arc_plus',['arc','strip']),
    ('Rcircle','circle_plus',['projection','strip']),
    ('prefix','prefix_sieve',[]),
    ('shell','shell_lower',[]),
    ('U6','pairing',['assignment']),
    ('K4','later_rows',['cells','residue']),
    ('K7','free_approx',['prefix_sieve','shell_lower','pairing','later_rows','projection','density']),
    ('K8','free_arc_lower',['free_approx','arc','terminal_floor']),
    ('V3','bounded_colors',['bounded_geometry']),
    ('V5','weighted_tests',['bounded_colors']),
    ('GTZ','inverse_theorem',[]),
    ('GT','leibman',[]),
    ('split','common_orbit',['inverse_theorem','leibman']),
    ('table','interval_transfer',['common_orbit']),
    ('generic','interval_transfer',['common_orbit']),
    ('V6','bounded_limit',['interval_transfer','weighted_tests']),
    ('V7','free_limit',['free_approx','bounded_limit']),
    ('positive','positive_limit',['terminal_floor','free_limit']),
    ('placement','strict_upper',['free_limit','moving_sites','density']),
    ('towers','exceptional_sharpness',['free_limit','later_rows'])]
tests=[
    (['A'],['projection','arc','free_limit'],['even_general','terminal_general']),
    (['W'],['even_general','terminal_general','bounded_limit'],['projection','free_limit']),
    (['I'],['free_limit','circle_plus'],['arc','arc_plus','free_arc_lower']),
    (['R'],['arc','free_limit'],['arc_plus','circle_plus']),
    (['table'],['free_limit'],[]),
    (['generic'],['free_limit'],[]),
    (['generic','table'],['arc_plus','free_approx'],['free_limit','bounded_limit']),
    (['split'],['free_approx','free_arc_lower'],['free_limit']),
    (['GT'],['arc_plus','terminal_general','free_approx'],['free_limit']),
    (['GTZ'],['projection','even_general'],['bounded_limit']),
    (['shell'],['arc','bounded_limit','projection'],['free_limit','free_approx']),
    (['prefix'],['terminal_floor','bounded_limit'],['free_limit','free_arc_lower']),
    (['K1'],['free_limit'],['positive_limit']),
    (['P'],['positive_limit','terminal_general'],['strict_upper']),
    (['K4'],['bounded_limit','projection'],['free_limit','exceptional_sharpness']),
    (['V5'],['free_approx','arc'],['bounded_limit','free_limit']),
    (['J3'],['circle_plus','even_general'],['arc','free_limit'])]
def require(ok,info):
    if not ok:
        raise RuntimeError(info)
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--without',action='append',default=[])
    args=ap.parse_args()
    lines=(root/'routes4/texts.sha256').read_text().splitlines()
    for line in lines:
        h,p=line.split('  ',1)
        file = root.joinpath(p)
        if not file.is_file() and p.startswith('../../blueprints/'):
            file = root.parent.joinpath('native', 'blueprints', file.name)
        require(sha256(file.read_bytes()).hexdigest()==h,p)
    names={n for n,t,pre in rules}
    full=closure(rules,set())
    require(len(names)==len(rules) and set(args.without)<=names,'rule names')
    require(full=={t for n,t,pre in rules},'unreachable')
    require(not {'ordinary_lrc','value_gamma','finite_sort'}&full,'scope')
    for off,keep,lose in tests:
        got=closure(rules,set(off))
        require(set(keep)<=got and not set(lose)&got,off)
    print('Chair synthesis, conditional routes only')
    print('Sources',len(lines),'rules',len(rules),'tests',len(tests))
    print('Results lost when both interval routes are disabled',*sorted(full-closure(rules,{'table','generic'})))
    print('Results lost without the inverse fraction step',*sorted(full-closure(rules,{'I'})))
    print('Requested losses',*sorted(full-closure(rules,set(args.without))))
if __name__=='__main__':
    main()
