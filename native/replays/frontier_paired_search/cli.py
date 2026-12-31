"""Exercise the packaged command line under the normal integer text limits."""
from fractions import Fraction as F
from pathlib import Path
from subprocess import check_output
from sys import executable
from digit_io import natural, show


def check(ok):
    if not ok:
        raise ArithmeticError("long integer interface")


def go(arg,data):
    return check_output([executable,"-OB","-S","search.py",arg,"1","--mode","exact"],
                        cwd=Path(__file__).resolve().parent,input=data).decode().splitlines()


decimal="6"+"0"*4299+"2"
expected=["Paired minimum in N^2 units 0","Depth and multiplier ((2, 2),)",
          "Unrestricted equality certified by zero or size test True"]
check(natural(decimal)==6*10**4300+2)
check(go(decimal,b"")==expected)
check(go("-",decimal.encode())==expected)
bits=4194304
n=(6<<bits)+2
check(n.bit_length()>131072*n.bit_length().bit_length())
check(go("-",(hex(n)+"\n").encode())==expected)
check(natural(show(n))==n and show(F(n,3))==hex(n)+"/3")
check(show((1,2,[3]))=="(1, 2, [3])")
print("PASS. Decimal 4301 digits via argument and stdin, hexadecimal 4194307 bits via stdin, exact zero at depth 2.")
