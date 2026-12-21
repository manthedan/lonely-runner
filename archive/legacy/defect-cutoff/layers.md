# Simultaneous restrictions on prime powers

[Main results and proof index](README.md)

Use [the notation of the projection argument](projections.md), assuming $`Q`$ itself has at most $`(1-\delta)N/2`$ nonmultiples, with $`0<\delta<1`$ fixed. Write

```math
f(H)=p(V\cap H\mathbb Z),\qquad
\mathcal L(R)=\operatorname{lcm}(1,\ldots,\lfloor R\rfloor).
```

## 1. A bound on all prime powers

Take $`Y\ge2`$ and $`G\mid Q`$ containing the full powers in $`Q`$ of every prime $`p\ge Y`$. Set

```math
W=\mathcal L(Y^4),\qquad
H_j=\operatorname{lcm}(G,Q/\gcd(Q,W^j)),\qquad
V_j=V\cap H_j\mathbb Z ,\quad m_j=2|V_{j+1}\setminus V_j|/N
```

for $`j\ge0`$. Thus $`H_{j+1}\mid H_j`$ and $`\sum_j m_j\le1-\delta`$. Write $`F_j`$ for the miss of $`V_j`$. We claim

```math
f(H_j)\ll_\delta f(G)+Y^{-3/5}+m_j f(H_{j-1})
  \qquad(j\ge1). \tag{9}
```

At $`F_j`$, either all speeds divisible by $`G`$ miss or some speed divisible by $`G`$ but failing $`H_j`$ hits. First consider those speeds which also fail $`H_{j+1}`$. For such a speed there is $`p<Y`$ with $`\nu_p(D_v)>(j+1)\nu_p(W)`$, so the defect at $`H_j`$ has a $`p`$-power factor greater than $`Y^4`$. The probability that a uniform residue modulo $`H_j`$ is divisible by any of these defects is at most $`Y^{-3}`$, by taking the least such power per prime. Apply [the support estimate](../center-frequency/support.md) with exponent $`2/5`$ at modulus $`H_j`$ to the merged count of these speeds. The mean is at most $`1-\delta`$ and projected standard deviation at most $`O(Y^{-3/5})`$. Testing against $`F_j`$, which depends only on $`H_jt`$, gives a joint hit cost at most

```math
(1-\delta) f(H_j)+O(Y^{-3/5}).
```

The remaining speeds lie in $`V_{j+1}\setminus V_j`$. At modulus $`H_{j-1}`$ their defects have the same large prime-power property, because they fail $`H_j`$. Test their projected merged count against $`F_{j-1}\supset F_j`$ at this earlier modulus to get cost at most

```math
m_j f(H_{j-1})+O(Y^{-3/5}).
```

Adding and absorbing gives (9).

Fix $`A=A(\delta)\ge1`$ dominating the implicit constant in (9). Any product of $`k\ge1`$ distinct factors $`A m_j`$ is at most $`(A/k)^k`$ by the arithmetic-geometric mean inequality. Summing these bounds in the iteration gives, for $`J\ge1`$,

```math
f(H_J)\ll_\delta f(G)+Y^{-3/5}+(A/J)^J. \tag{10}
```

Take $`T=\log R`$ large and $`J=\lceil\sqrt{T/\log T}\rceil`$, $`Y=\exp(T/(4J))`$. Choose $`G`$ the part of $`Q`$ on primes $`\ge Y`$. Every speed in $`V_J`$ has $`D_v\mid W^J\mid\mathcal L(R)`$. Using [the rough estimate (3)](projections.md#2-a-rough-modulus-and-its-projected-counts) and (10) proves

```math
p(\{v\in V:D_v\mid\mathcal L(R)\})
  \ll_\delta u(P)+\exp(-c\sqrt{T\log(2+T)}) \tag{11}
```

for an absolute $`c>0`$, allowing the constant to depend on $`\delta`$ for bounded $`T`$.
