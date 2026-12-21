# Prime dilations and narrow windows in Lonely Runner almost covers

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals at radius $`1/N`$ almost cover the circle and the speeds have a fixed power saving in additive energy. We study which pairs of hits remain when we divide the radius by $`Q`$. When many such pairs still have a third center, we obtain weighted triples with a large second minimum in their lattice of relations. Otherwise, at many scales there are times with exactly two winning speeds for which multiplication of time by nearby primes produces an excess of additional winners.

[Prime windows](prime-windows.md) · [Transport of triple weights](transport.md) · [Narrow triples and the second minimum](bridge.md)

## 1. Counts and assumptions

Let $`N\to\infty`$ and take sets $`V=V_N`$ of at most $`N`$ distinct positive integer speeds. Write $`\|u\|`$ for distance to the nearest integer and take time $`s`$ uniform on $`\mathbb R/\mathbb Z`$. Assume

```math
\begin{aligned}
  p_N(V)&=\Pr(\|vs\|>1/N\text{ for every }v\in V)\longrightarrow0,\\
  E(V)&=\#\{(x,y,z,w)\in V^4:x+y=z+w\}\le N^{3-\kappa}
\end{aligned}
```

for fixed $`0<\kappa<1`$. We work with $`V\subset[1,N^C]`$ for fixed $`C`$. If the original speeds have no size bound, first take the sublist given by the [fixed-height theorem](../fixed-height/README.md) and divide it by its gcd. This preserves the hypotheses with the original $`N`$. All counts and winners below refer to the resulting list.

A hit at radius $`1/(QN)`$ means $`|vs-m|\le1/(QN)`$ for an integer $`m`$, with center $`m/v`$ modulo one. At any given center the least speed having that center is its **winner**. Its interval contains all the others there. Let $`X_Q(s)`$ count the winners hitting at this radius, and set

```math
M=\mathbb E X_1,\qquad
A(Q)=Q^2\,\mathbb E\big[(X_Q)_2\mathbf1_{X_Q\ge3}\big],
  \qquad (m)_2=m(m-1).
```

The [pair bound](prime-windows.md#1-the-original-pair-surplus) gives $`0\le A(Q)\le4`$ for all $`Q\ge1`$. This statistic counts ordered pairs when a third winner is present. For example, a time with $`m\ge3`$ winners contributes $`m(m-1)`$ to the count inside the expectation.

## 2. Two conclusions

**Persistent triples.** Suppose on some subsequence there are constants $`c,\lambda>0`$ such that

```math
A(Q)\ge c\qquad(1\le Q\le N^\lambda)
```

simultaneously for every real $`Q`$ in the range. On this subsequence there is a family of weighted ordered triples of the type in [Triple heights, Theorem 2](../triple-heights/README.md) with the following additional properties.

For each triple $`\mathbf v=(x,y,z)`$ write $`h,h_2`$ for the least sup norm bounds containing respectively one nonzero and two linearly independent integer vectors perpendicular to $`\mathbf v`$. There is a unique shortest relation $`\mathbf a`$ up to sign, and for some fixed $`\sigma>0`$,

```math
h_2\ge N^{1+\sigma}.
```

The weights satisfy

```math
\sum_{x,y,z}w(x,y,z)\gg N^2,\qquad
0\le w(x,y,z)\le1/h,\qquad
\sum_z w(x,y,z),\ \sum_y w(x,y,z),\ \sum_x w(x,y,z)\le1
```

at the respective fixed pairs. The same weights can be realized for every $`1\le Q\le N^\sigma`$ by scoring triples of winners at radius $`1/(QN)`$ and multiplying each score integral by $`(QN)^2`$. Every scored hit is central, meaning that its vector $`\mathbf n`$ of hit numerators satisfies $`\mathbf a\cdot\mathbf n=0`$. By [Proposition 1](bridge.md), it already suffices to have $`A(Q)`$ bounded below by a positive constant on a positive fraction of the scales $`Q=N^\alpha b^j`$ in $`[N^\alpha,N^\beta]`$ for fixed $`b>1`$ and $`0<\alpha<\beta<1`$.

**Additional winners at prime dilates.** Suppose there is no such subsequence of persistent triples. Fix $`0<\alpha<\beta<\kappa`$ with $`\log(\beta/\alpha)`$ sufficiently large. Set $`b=1+10^{-4}`$ and consider intervals $`[Q,bQ)\subset[N^\alpha,N^\beta]`$ with $`Q=N^\alpha b^j`$ for integers $`j\ge0`$. For at least $`c\log N`$ of these intervals, the set $`\mathcal P_Q`$ of primes in the interval has size at least $`cQ/\log N`$, and the following holds. Here $`c>0`$ can depend on $`\alpha,\beta`$.

Let $`Z_p(s)`$ count winners at time $`ps`$ and radius $`1/N`$ whose hit numerator $`m`$ in $`|vps-m|\le1/N`$ is not divisible by $`p`$. With probability at least $`1/(250Q^2)`$,

```math
X_Q(s)=X_{bQ}(s)=2,\qquad
  \frac1{|\mathcal P_Q|}\sum_{p\in\mathcal P_Q}\min(13/2,Z_p(s))
  \ge M+\frac1{100}.
```

The prime average has unconditional mean at most $`M`$. The two original winners persist at all but $`O_{C,\alpha}(1)`$ of these primes. Each additional speed counted in the sum is different from both of them and occurs for only one prime.

These results leave open whether either behavior can occur in an almost cover satisfying the energy hypothesis. They do not settle the Lonely Runner conjecture.

## 3. How the proofs fit together

1. [Prime windows](prime-windows.md) starts from the [surplus in the capped triple count](../short-relations/moments.md). A prime dividing the displacement of two hit centers determines a common lift of the pair to radius $`1/(pN)`$ when both speeds are units modulo $`p`$. Averaging gives many intervals in which either $`A(Q)\ge1/65`$ or the excess at prime dilates holds.
2. [Transport](transport.md) takes scores on hits at three distinct centers. It starts from a positive total score integral, two bounded pointwise pair sums and a polynomially large gcd of the three pair displacements. After a single deletion, switching a common prime factor to a prime in a prescribed interval preserves each surviving triple's score integral after multiplication by $`Q^2`$, uniformly over the narrower radii in a polynomial range. The proof also applies to the [mixed scores in the raw surplus](../triple-heights/central.md), where the resulting pair statistic counts raw hits.
3. [Narrow triples and the second minimum](bridge.md) uses residue classes of winners to turn many scales with large $`A(Q)`$ into scores satisfying the transport hypotheses. The equivalence of the scale conditions uses neither coverage nor energy. With the energy bound, [short relations](../short-relations/README.md#2-the-contribution-of-a-triple) and the estimates from [triple heights](../triple-heights/README.md) give the stated family of central triples. The remaining case yields the excess at prime dilates.

## 4. Finite checks

Run in this directory with standard Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_windows.py
python3 -IB check_transport.py
```

* [check_windows.py](check_windows.py) uses 66,855 time cells to test 1,257 pair bounds, 2,367 individual displacement bounds and 30 integral identities for prime lifts. It includes 356 cells with exactly two winners at both test radii.
* [check_transport.py](check_transport.py) checks 49,038 gcd identities, 147,114 pair divisibility statements and 53,655 cases involving a prime dividing a speed. It also checks 1,016 branches of the transport, 3,048 inverses and 115 triple mass identities, including cases with unequal pair gcds and time wrapping around the circle.

These checks address finite identities and normalizations. The limiting estimates require the arguments in the proofs.
