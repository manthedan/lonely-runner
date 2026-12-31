"""Read a positive decimal or hexadecimal integer. A single dash reads stdin."""
from fractions import Fraction
import sys


def natural(s):
    if s=='-':
        s=sys.stdin.read().strip()
    if s.startswith(('0x','0X')):
        n=int(s,16)
    elif s.isascii() and s.isdecimal():
        n=0
        for i in range(0,len(s),500):
            piece=s[i:i+500]
            n=n*10**len(piece)+int(piece)
    else:
        raise ValueError("Expected decimal or hexadecimal digits")
    if n<=0:
        raise ValueError("Expected a positive integer")
    return n


def show(v):
    if isinstance(v,int):
        return str(v) if v.bit_length()<=2048 else hex(v)
    if isinstance(v,Fraction):
        a,b=v.numerator,v.denominator
        return show(a) if b==1 else show(a)+"/"+show(b)
    if isinstance(v,(list,tuple)):
        pair="[]" if isinstance(v,list) else "()"
        suffix="," if isinstance(v,tuple) and len(v)==1 else ""
        return pair[0]+", ".join(show(x) for x in v)+suffix+pair[1]
    raise TypeError("Expected an integer, fraction or sequence")
