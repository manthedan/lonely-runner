"""Rigorous bounds in the many-form matching theorem."""
import runpy
from fractions import Fraction as F
from pathlib import Path

logs = runpy.run_path(str(Path(__file__).with_name("check_matching.py")))["logs"]
steps = (43,41,37,31,29,23,19,17,13,11,7,5)
powers = {11:[114,95,84,75,69],7:[68,59,52,48,44],5:[38,33,30]}

def upper(x):
    return F(-((-x * 10**6)//1),10**6)

def exponential_lower(x):
    result = term = F(1)
    for i in range(1,18):
        term *= x/i
        result += term
    return result

def run(k):
    a=upper(logs(F(47,47-k))[1]/logs(47)[0])
    for p in steps:
        assert 0<a<=1
        d=min(k,p)
        L=logs(p)[0]
        C=p-1+F(p-d,d)*(exponential_lower(a*L)-1)
        a=upper(a+max(F(0),logs(p/C)[1]/L))
        if p in powers and k-3<len(powers[p]):
            assert powers[p][k-3]*a<10
            print("p",p,"forms",k,"exponent",F(1)/a)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    for k in range(3,8):
        run(k)
