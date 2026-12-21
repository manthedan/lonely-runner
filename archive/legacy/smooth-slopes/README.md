# A large prime in unweighted modular slopes

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We count congruences $`b y\equiv c z\pmod{x/d}`$ at comparable speeds of exponent $`\mu>5/2`$. Given a power saving in additive energy and the height assumptions below, reaching the critical number of distinct records forces a large prime factor in one of $`b,c`$. There are no multiplicity assumptions on the coefficients. We also count ordinary Fourier relations with both endpoint frequencies smooth, allowing arbitrary common factors of the three coefficients.

## 1. Fourier relations

Use distinct positive integers from a list $`V`$ of at most $`N`$ elements. Write $`[v]`$ for a uniform limit of $`\log_N|v|`$ and call a bound $`N^{o(1)}`$ subpower. Suppose

```math
[v]=\mu,\qquad 5/2<\mu\le3,
```

and every pair of distinct elements has subpower gcd. One common factor can first be divided out from the whole list. Assume for fixed $`\kappa>0`$ that

```math
E(V)=\#\{(v_1,v_2,v_3,v_4)\in V^4:v_1+v_2=v_3+v_4\}
  \le N^{3-\kappa}.
```

Set $`A=(\mu-1)/2`$ and $`P^+(m)`$ equal to the largest prime factor of $`|m|`$ for $`|m|>1`$, with $`P^+(\pm1)=1`$.

**Theorem 1.** Fix

```math
0<\pi<A=\frac{\mu-1}{2}.
```

Then for some $`\delta>0`$ along the sequence, there are at most $`N^{3-\delta}`$ ordered tuples $`x,y,z,k,l,r`$ with distinct speeds $`x,y,z\in V`$ and nonzero integer coefficients satisfying

```math
k y-l z=r x,\qquad [k]=[l]=1,\qquad
P^+(k),P^+(l)\le N^\pi. \tag{1}
```

Here $`[k]=[l]=1`$ means any prescribed ranges $`N^{1-o(1)}\le |k|,|l|\le N^{1+o(1)}`$. The coefficient $`r`$ need not be smooth. If the same ranges are used in all three slots and all three coefficients are smooth, the conclusion applies directly.

As an example, take the nonzero harmonics of the indicator of $`\|v t\|\le1/N`$ with $`N/\log N\le |k|\le N\log N`$ and $`P^+(k)\le N^\pi`$. In the integral of the product of three such sums over three distinct owners, summed over all ordered choices of these owners, the contribution is $`O(N^{-\delta})`$. Indeed each Fourier coefficient has magnitude at most $`2/N`$ and changing a sign in a frequency preserves the conditions above. In the third sum one may use all nonzero frequencies without a smoothness or size cutoff, since for the first two frequencies the third is forced.

[The harmonic degree bounds from almost coverage](../harmonic-caps/README.md) use all frequencies in a short range. The smoothness restriction in (1) is substantive. We do not deduce a general bound for the miss probability.

## 2. Modular slopes

For this theorem take two lists $`V_0,V_1`$ of at most $`N`$ distinct positive integers each, of uniform exponent $`\mu`$ as above. They may overlap. Assume

```math
E(V_i)\le N^{3-\kappa},\qquad
\min_{u\ne v\in V_i}\frac{\max(u,v)}{\gcd(u,v)}
  \ge N^{1-o(1)}\qquad(i=0,1).
```

The minimum is over distinct elements of that list, with the requirement empty if there are fewer than two. In particular these assumptions hold with $`V_0=V_1=V`$ above.

We count distinct records $`x,d,y,z`$ with $`x\in V_0`$, distinct $`y,z\in V_1`$, a positive divisor $`d\mid x`$ and a choice of nonzero integers $`b,c`$. Write $`Q=x/d`$. Use the following conditions, with parentheses denoting gcds,

```math
\begin{gathered}
[d]=D,\quad [b]=[c]=h,\quad D,h\ge0,\quad h+D\le1,\\
b y\equiv c z\pmod Q,\qquad
(Q,yz),(Q,bc),(b,c)\le N^{o(1)}.
\end{gathered} \tag{2}
```

There is no requirement on $`(y,z)`$ or on the quotient $`(b y-c z)/Q`$. For instance $`b y=c z`$ is permitted.

**Theorem 2.** Suppose $`h+D>0`$ and the count of records is at least $`N^{2+h+D-o(1)}`$. Then $`h\ge A`$. Furthermore, for any fixed $`\pi`$ in the following range, the count of records admitting witnesses with $`P^+(b),P^+(c)\le N^{\pi+o(1)}`$ is at most $`N^{2+h+D-\delta}`$ for some $`\delta>0`$,

```math
0<\pi<A. \tag{3}
```

The same power savings on smooth records hold without a lower bound on the original count. A failure along a sequence would give a subsequence attaining the critical exponent by smooth records alone. These are asymptotic statements for any fixed list of size and gcd cutoffs obeying the indicated limits.

## 3. Deduction of Theorem 1

Suppose (1) occurs at least $`N^{3-o(1)}`$ times. Take

```math
m=\gcd(k,l),\qquad b=k/m,\quad c=l/m,\quad
d=\gcd(m,x),\qquad Q=x/d.
```

Use dyadic restriction to take $`[b]=[c]=h`$, $`[m]=1-h`$ and $`[d]=D`$, so $`D+h\le1`$. This costs only subpowers along a subsequence. Since $`(m/d,Q)=1`$ we have (2), including the subpower gcd of $`bc`$ with $`Q`$ by coprimality of $`b,c`$ and the pair gcd hypothesis.

At a fixed record all possible pairs $`b,c`$ agree up to sign. Indeed cross determinants are divisible by $`Q`$ up to subpowers, and $`2h<\mu-D`$. Use coprimality. There are at most $`N^{1-h-D+o(1)}`$ multiples $`m`$ of $`d`$ in use, and $`r`$ is forced. Thus there are at least $`N^{2+h+D-o(1)}`$ distinct records. For $`h+D>0`$ this contradicts (3). Otherwise $`b,c,d`$ and the nonzero quotient $`(by-cz)/Q`$ are all subpower, so some one equation with three nonzero coefficients holds for $`N^{2-o(1)}`$ speed triples. Its solution count is at most $`\sqrt{N E(V)}`$ by [Cauchy–Schwarz on differences](../slope-energy/shrinking.md#3-additive-energy), another contradiction.

## 4. Proof map

1. [Short products](short.md) rules out the critical count below $`A`$. The loss of a factor $`d`$ in the modulus is offset by the additional factor $`N^D`$ in the count. An estimate on repeated residues deals with equality.
2. [Representations of one residue](keys.md) bounds the second moment for modular fractions of small height. This controls the cost of reconstructing one label and two divisors of the coefficients.
3. [Pairing at chosen divisors](pairing.md) transfers many equations at one exponent to many equations at another. A deficit in the number of distinct divisor assignments gives a strict gain.
4. [Finding the prime](primes.md) uses this gain to settle the case $`D>0`$. It also gives a direct proof for $`D=0`$ with the smaller cutoff $`\pi<(3\mu-7)/4`$.
5. [Maximizing the gap](gap.md) for $`D=0`$ and $`\pi<\mu-2`$ forces the factors left after pairing to have a single possible intermediate divisor exponent.
6. [Three successive congruences](walk.md) bounds this exponent below, using the spacing of the ratios obtained from a walk through the congruences.
7. [The remaining prime factors](profiles.md) rules out the last four possibilities for the distribution of prime sizes. The equal-size case would yield a partition of the edges of the complete graph on six vertices into triangles.
8. [Extending the bound](extension.md) uses the result at $`\pi=1/2`$ to permit a larger assignment of divisors. Pairing twice rules out the remaining cases up to $`\pi<A`$.

## 5. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_keys.py
python3 -IB check_profiles.py
python3 -IB check_walk.py
```

The checks include 276,764 pairs of representations of modular keys, 719,466 tests of divisor intervals on integer partitions, and 41,638 three-incidence walks with nonunit denominators allowed. They also check all triangle packings on six vertices. The limiting arguments require independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
