# Checks and a small third speed

[Main results and proof index](README.md)

Run the [script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The first part of the replay checks signed records for integer scales $`H=3,5,7`$. It pairs records sharing $`Y,q`$ from [the proof](paths.md), tests recovery of the common factors, checks the distinction between equal and unequal $`b_i`$, and compares the spacing and interval bounds using exact fractions. It uses gcd one in the two hypotheses of (2), allowing $`(A,q)>1`$ in (6).

For the role of the real interval, take primes $`p\ge 11`$ with $`p\equiv2\bmod3`$ and $`p\not\equiv2\bmod5`$. Use

```math
H=c=p,\qquad Z=1,\qquad
(a_1,a_2)=(p-1,p-2),\qquad
(b_1,b_2)=(-p-2,-p-3).
```

Choose a positive $`Y`$ with

```math
Y\equiv1\bmod p,\qquad
b_iY\equiv-p\bmod a_i \quad(i=1,2),\qquad Y\ge p^6.
```

The three moduli are pairwise coprime and each $`b_i`$ is invertible at its respective modulus. This gives integer labels $`X_i=(-p-b_iY)/a_i`$ coprime to $`p`$, of size comparable to $`Y`$. Now $`A=B=g=1`$. In the group of this pair the spacing lower bound has scale $`p^{-3}`$, while the first interval bound alone has scale one. Equation (7) narrows the interval to length $`O(1/Y)`$.

The script repeats this construction for multiple $`Z`$ by replacing $`p`$ with $`q=pZ`$ in the congruences defining $`Y`$ and using $`Y\equiv1\bmod q`$. It also tests a family with $`A=g=p`$. The examples concern the spacing argument and do not assert a family of large weight.
