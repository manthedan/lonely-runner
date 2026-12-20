# Replacing a prime at a common level

[Main results and proof index](README.md)

Take the notation of [Theorem 1](README.md#1-the-relative-gcd) and write $`\ell=\log L`$. Work on a list in which

```math
v/v_0=A_v/B_v,\qquad (A_v,B_v)=1,\qquad A_v,B_v\le N^{2A} \tag{3}
```

for a reference label $`v_0`$. For $`1\le Q\le L^2`$ write $`R_Q,Z_Q`$ for the numbers of individual hits and distinct centers respectively at the narrower radius $`T/(QN)`$.

**Lemma.** Prescribe any family of ordered label triples. Suppose on a subsequence there is probability bounded below of a triple in the family hit at distinct centers with $`d\ge L^{f_N}`$. On this subsequence, at each such choice of $`Q`$, the event of some triple in the family hit at three distinct centers at radius $`T/(Q N)`$ with $`R_Q\le\ell^{40}`$ has probability

```math
\gg 1/(Q^2\ell^{27}). \tag{4}
```

## 1. Choices

Every pair in this list has height $`\max(x,y)/(x,y)\le N^{4A}`$. The [pair bounds (2)–(3)](../gcd-primes/narrow.md#1-probabilities-at-one-pair) therefore hold. In particular the narrow probability per pair of distinct-center hits with $`m\mid D_{xy}`$ is $`O(1/(N^2 Q^2 m))`$ for every positive integer $`m`$, and

```math
\mathbb E\sum_{x,y}\omega(|D_{xy}|)^2\ll\ell^2/Q^2,
```

where the sum is over such pairs without the condition on $`m`$, and $`\omega`$ counts distinct prime factors.

At the original radius discard triples with $`d\ge L^{f_N}`$ lacking a prime factor $`r>L^{12}`$. As in [the smooth deletion](../gcd-primes/narrow.md#2-a-transfer-for-label-conditions), the expected sum over pairs of the logarithms of the parts of $`|D_{xy}|`$ on primes at most $`L^{12}`$ is $`O(\ell)`$ by the pair bound and Mertens' estimate, whereas such a triple contributes at least $`f_N\ell`$. Also discard any pair sharing a prime $`r>L^{12}`$ between $`D_{xy}`$ and $`A_x B_x A_y B_y`$, at cost $`O(L^{-11})`$ by (3) and the pair bound. Thus at any selected $`r\mid d`$ the three labels have common valuation $`e=\nu_r(v_0)`$.

If $`e>0`$ all three numerators are units at $`r`$ except on a negligible event. Indeed divisibility of one implies divisibility of all by the displacement congruences, since the labels divided by $`r^e`$ are units. A pair of distinct-center hits with labels and numerators all divisible by $`r`$ costs $`O(1/(N^2 r^2))`$ by applying the pair bound to the divided labels and radius. Sum over pairs and $`r>L^{12}`$.

For each dyadic $`M\ge L^{10}/4`$ count primes $`s\in[M,2M)`$ dividing both a label and its numerator at some hit. The expected number is $`O(1)`$, since the numerator modulo that label is uniform conditional on a hit and $`\sum_{M\le s<2M}1/s=O(1)`$. By Markov and a geometric sum we may suppose every one of these counts is at most $`\sqrt M`$ at a cost $`o(1)`$.

Discard times with more than $`K`$ original hits for sufficiently large fixed $`K`$, at cost $`O(1/K)`$. On a set of probability bounded below choose one witnessing ordered triple and $`r`$ measurably. Use all primes

```math
r/(2Q)<s<r/Q
```

which divide none of the six integers $`A_v,B_v`$ of the three labels and which avoid the primes just counted at the hits. There are $`\gg r/(Q\log(r/Q))`$ choices by the prime number theorem, as $`r/Q>L^{10}`$ and only $`O(L+\sqrt{r/Q})`$ exclusions are needed. Write $`f=\nu_s(v_0)`$, the common valuation at $`s`$. If $`f>0`$ then the three numerators are units at $`s`$.

## 2. The two translations

Take $`s`$ uniformly among these choices. Take $`k\bmod r^{e+1}`$ uniformly subject to

```math
r\mid n_v+k v/r^e\qquad(v=x,y,z).
```

This imposes one common residue modulo $`r`$ by the displacement congruences, leaving $`r^e`$ choices. Independently sample $`l\bmod s^f`$ uniformly. Use least nonnegative representatives and the lift $`0\le t<1`$. Set

```math
t'=\frac sr(t+k/r^e)+l/s^f,\qquad
n'_v=\frac sr(n_v+k v/r^e)+l v/s^f.
```

These are narrow hits with distinct centers and $`D'_{ij}=(s/r)D_{ij}`$ among the three labels. In particular $`s\mid D'_{xy}`$. We reduce time modulo one using the corresponding numerator shifts.

Impose unit output numerators at $`r`$ when $`e>0`$ and at $`s`$ when $`f>0`$. This loses at most $`3/r+3/s`$ of the conditional probability. For the first test vary $`k`$ by multiples of $`r`$ modulo $`r^2`$, and for the second vary $`l`$ modulo $`s`$. The equality

```math
(v,n'_v)=(v,n_v)
```

now holds at these two primes. At every other prime dividing $`v`$ it holds automatically, since translation adds zero modulo the corresponding prime power of $`v`$, and $`s/r`$ is a unit there. Thus the reduced denominator of each center is unchanged. In particular each chosen label still has rank at most $`K`$ among the list of multiples of its reduced denominator ordered by speed. At the original radius each lower rank would also have hit there.

## 3. Counting inverse branches

At an output representative $`t'\in[0,1)`$ with its associated numerator $`n'_x`$, prescribe the first pair $`x,y`$ and both primes. The integers $`e,f`$ are fixed by (3). If the unreduced time was $`t'+b`$, the input is determined modulo one by

```math
t\equiv\frac rs(t'+b-l/s^f)-k/r^e\pmod1.
```

It suffices here to prescribe $`k\bmod r^e`$, $`b\bmod s`$ and $`l\bmod s^f`$. The condition

```math
s\mid n'_x+b x-l x/s^f
```

determines $`b\bmod s`$ if $`f=0`$, and $`l\bmod s`$ otherwise. This leaves at most $`r^e s^f`$ possibilities. Each yields at most one branch. Indeed the input fixes the triple and the old numerators, $`l`$ is fixed, and distinct lifts of the specified $`k`$ modulo $`r^{e+1}`$ give distinct outputs modulo one since the difference is $`js/r`$ with $`0<|j|<r`$.

Thus the branch count cancels the randomization factor $`1/(r^e s^f)`$. The remaining density per pair and primes is

```math
\ll \frac rs\frac{Q\log(r/Q)}r,
```

including the Jacobian. This change of variables can be made on the finitely many pieces with fixed integer data, restricting the affine maps to their measurable selection sets. Sum first over primes $`Qs<r<2Qs`$, of which there are $`O(Qs/\log(Qs))`$, then over $`s\mid D'_{xy}`$, obtaining $`O(Q^2\omega(|D'_{xy}|))`$ per ordered pair.

By the second moment in §1 we lose $`o(1)`$ of the pushed mass by removing outputs from pairs with $`\omega(|D'_{xy}|)>\ell^3`$. Rank preservation bounds the remaining density by $`O_K(Q^2\ell^3 Z_Q^2)`$. Exactly as in [the distinct-center tail argument](../gcd-primes/narrow.md#4-discarding-large-counts), removing $`Z_Q>\ell^{12}`$ loses $`o(1)`$ since

```math
\mathbb E Z_Q^2 1_{\{Z_Q>\ell^{12}\}}
  \ll (1+\log Q)Q^{-2}\ell^{-6}.
```

So the density is $`O_K(Q^2\ell^{27})`$. The event $`Z_Q\ge 2,\ R_Q>\ell^{40}`$ costs $`O(Q^{-2}\ell^{-40})`$ in original uniform measure by the pair bound at the narrow radius, hence $`o(1)`$ in pushed mass. This proves (4).
