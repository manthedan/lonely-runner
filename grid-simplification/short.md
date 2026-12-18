# A uniform cutoff on the relevant multiples

[Main results and proof index](README.md)

Work with speeds $`H\subseteq [1,CN]\cap\mathbb Z`$, after dividing out a common grid step. Write $`p_N(H)`$ for the probability of no hit with $`t`$ uniform modulo one. A hit is a pair $`(v,n)`$ with $`v\in H`$, $`n\in\mathbb Z`$ and $`|vt-n|\le1/N`$. Its multiplicity along its primitive direction is $`\gcd(v,n)`$.

Put $`T=\lfloor 2C\rfloor`$ for fixed $`C\ge1`$. For any $`0<\epsilon<1`$, the probability of no hit of multiplicity at most $`T`$ is

```math
O_{C,\epsilon}\big(p_N(H)^{1-\epsilon}\big). \tag{1}
```

In particular the restriction to this fixed set of multiplicities preserves almost coverage. The short-vector test below is related to [the small-denominator rule in Branching](../bounded-height/branching.md). We use the test directly on the list, without assuming any limiting density is binary.

## 1. A forced multiple

Call a positive integer $`j\le N/2`$ bad if $`m j\notin H`$ for all $`1\le m\le T`$. Choose fixed $`a,b`$ with

```math
\frac1{T+1}<a<b<\frac1{2C}.
```

For each bad $`j`$ and each integer $`0\le n<j`$ coprime to $`j`$, take the times with $`a<N(jt-n)<b`$. No hit $`(v,l)`$ is possible at these times. Indeed

```math
|v n-j l|\le Cb+\tfrac12<1,
```

so $`(v,l)=m(j,n)`$ for some positive integer $`m`$. The error condition forces $`m\le T`$, contradicting badness.

These intervals for distinct primitive pairs are disjoint by the same determinant bound. Thus

```math
\frac{b-a}{N}
\sum_{j\ \mathrm{bad}}\frac{\varphi(j)}{j}
  \le p_N(H).
```

For every fixed $`u>0`$ we have

```math
\frac1N\sum_{j\le N}(j/\varphi(j))^u
  \le\prod_{p\ \mathrm{prime}}
  \left(1+\frac{(1-1/p)^{-u}-1}{p}\right)<\infty
```

by expanding the positive factors and counting multiples. Hölder with $`u=(1-\epsilon)/\epsilon`$ gives $`O_{C,\epsilon}(N p_N(H)^{1-\epsilon})`$ bad integers.

## 2. Cutting the multiplicity

If there is a hit $`(v,l)=m(j,n)`$ with $`(j,n)`$ primitive and $`m>T`$, then

```math
j\le CN/(T+1)<N/2.
```

If $`j`$ is good, some $`m'j\in H`$ with $`1\le m'\le T`$ gives a hit of multiplicity $`m'`$ at the same center. If $`j`$ is bad, then $`\|jt\|\le1/N`$. The union bound on the latter events proves (1), recalling that we must also allow times with no hit at all.
