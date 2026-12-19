# Averaging over two nearby primes

[Overview](README.md) · [Alignment](alignment.md) · [Finite markings](level.md)

It remains to identify the conditional lattice distribution. Work at a fixed level $`m`$ and write $`L_m`$ for the real lattice with marking reduced modulo $`m`$. Let $`F`$ be a bounded continuous test on this marked lattice space $`X_m`$. Write $`J_F(L,h)`$ for the proposed conditional mean of $`F`$ in [the theorem](README.md#3-the-joint-law). This is the Haar integral in the absence of alignment. In the aligned case it is the integral under $`\mathcal H^{(m)}_{u,z}`$, where $`u`$ is the aligned primitive vector of $`D`$ and $`z=\theta(u)\bmod m`$. These latter data are determined by $`(h,W)`$ by (4) there.

## 1. Sampling the new lines

Fix $`\epsilon=1/k`$ with integer $`k\ge2`$. Write $`Q_j`$ for the primes congruent to one modulo $`m`$ in $`[2^j,(1+\epsilon)2^j]`$. For distinct $`p,q\in Q_j`$ the level-$`m`$ lattice of $`T_{q/p}L`$ is an index-$`q`$ extension of

```math
H_p R_{q/p}.
```

Its line is $`U_q`$ under the natural identification $`H_p/qH_p\cong D/qD`$ and the real linear change. Indeed, to add a vector from outside this sublattice one takes $`v R_{q/p}/q`$, where $`v\in H_p`$ and $`\rho(v)`$ is divisible by $`q`$. The conditions in (1) of [the definition](README.md#1-lattice-data) give exactly these possibilities. On $`H_p R_{q/p}`$ the marking is inherited from $`H_p`$ since $`q/p\equiv1\bmod m`$. This marking has determinant one modulo $`m`$ since $`p\equiv1\bmod m`$, and its extension is unique.

Write $`J_{p,q}`$ for the expectation of $`F`$ with the line replaced by a uniform line and the same inherited marking. For $`q=p`$ set $`J_{p,p}=F(L_m)`$. Almost surely for our measure,

```math
\max_{p\in Q_j}\left|
  \frac1{|Q_j|}\sum_{q\in Q_j}
(F((T_{q/p}L)_m)-J_{p,q})
\right|\longrightarrow0. \tag{5}
```

To see this, first take Haar lattice and flag data. Use **all** possible initial markings modulo $`m`$ in a measurable basis of $`D`$, one at a time. For fixed $`p`$, given $`D,H_p`$, the lines $`U_q`$ for the other primes of the block are independent and uniform. The summands for each of these fixed markings are bounded, conditionally independent and centered. Thus the probability of exceeding any positive fixed threshold in (5) is at most

```math
C_m |Q_j|\exp(-c |Q_j|),
```

where $`c>0`$ depends on the threshold and $`F`$. This follows by the exponential Markov inequality and a union bound over $`p`$ and the finitely many markings. It is summable since $`|Q_j|\gg_{m,\epsilon}2^j/j`$ for all large $`j`$ by the prime number theorem in progressions. Borel–Cantelli and then absolute continuity on flags prove (5). Testing all markings avoids any independence assumption on the actual marking given those flags.

## 2. Individual samples

Fix a sample satisfying (5) and the [alignment conclusions](alignment.md#3-propagation-and-normalization), simultaneously for the indicated countable choices of $`\epsilon`$. In the absence of alignment the shortest vector of $`H_p`$ tends to infinity in length as $`p\to\infty`$ through $`p\mid a`$. Indeed each fixed nonzero vector of $`D`$ belongs to only finitely many such $`H_p`$, by considering its primitive direction. Thus for these $`p`$ with $`p\in Q_j`$ and $`q\ne p`$ in the same block, [Lemma 3](level.md#1-no-surviving-vector) gives

```math
J_{p,q}=J_F(L,h)+o(1).
```

The real changes $`R_{q/p}`$ and their inverses are uniformly bounded, so the conclusion holds along every sequence of these choices.

With alignment, for every sufficiently large $`p\mid a`$ the primitive vector $`u`$ belongs to $`H_p`$, and the shortest vector of $`H_p`$ off its line tends to infinity in length. The transformed sublattice has the vector $`u R_{q/p}`$ with the marking $`z`$. For any subsequence with $`q/p\to t`$ and $`q\ne p`$, [Lemma 4](level.md#2-a-marked-vector) gives convergence of $`J_{p,q}`$ to the integral of $`F`$ under $`\mathcal H^{(m)}_{u R_t,z}`$. This is continuous in $`t`$, so the difference from $`J_F(L,h)`$ has limiting upper bound tending to zero as $`\epsilon\to0`$.

## 3. Averaging the identity

Let $`f(s)`$ be a continuous test of compact support in $`(0,\infty)`$, take $`c\bmod m`$, and let $`g(b,W)`$ be any bounded measurable test. Define

```math
B_J=\sum_{j\le J}\sum_{p\in Q_j}\frac1p,\qquad
C_J(a)=\frac1{B_J}\sum_{j\le J}\sum_{p\in Q_j}1_{p\mid a},
```

starting at a fixed sufficiently large $`j`$. Then $`B_J\to\infty`$ by the same prime number theorem, and $`C_J\to1`$ in $`L^2`$ of Haar probability by independence and variance at most $`1/B_J`$. This convergence also holds almost surely, by first choosing $`J`$ at the crossings of successive squares by $`B_J`$ and then using monotonicity of the unnormalized sums. The increments of $`B_J`$ are bounded.

In the integral

```math
\int f(s)1_{a\equiv c\bmod m}\,g(b,W)F(L_m)\,d\mu
```

insert $`C_J(a)`$ at a cost tending to zero. For each target prime $`q`$ average over the source primes $`p`$ in its block. Applying (2) of [the hypotheses](README.md#2-hypotheses), the integral with this factor equals

```math
\frac1{B_J}\sum_{j\le J}\frac1{|Q_j|}
\sum_{p,q\in Q_j}\int_{p\mid a}
f(sq/p)1_{a\equiv c\bmod m}\,g(b,W)
F((T_{q/p}L)_m)\,d\mu.
```

Here $`W`$ is invariant, and the residue class of $`a`$ is unchanged. Replacing $`f(sq/p)`$ by $`f(s)`$ costs a quantity tending uniformly to zero as $`\epsilon\to0`$ since their supports lie in a common compact interval and $`\int_K C_J(a)\,da=1`$.

With this replacement the factor involving $`F`$ in the integral becomes

```math
A_J=\frac1{B_J}\sum_{j\le J}\sum_{p\in Q_j}
1_{p\mid a}\frac1{|Q_j|}\sum_{q\in Q_j}F((T_{q/p}L)_m).
```

Almost surely,

```math
\lim_{\epsilon\to0}\limsup_{J\to\infty}
|A_J/C_J-J_F(L,h)|=0,
```

taking zero as the quotient when $`C_J=0`$. Indeed (5) controls the replacement by the line means for every sufficiently late block. Section 2 controls those means, the single diagonal term per average has vanishing relative weight, and each fixed initial segment has vanishing normalized weight. The quotient is bounded by $`\|F\|_\infty`$. Since $`C_J\to1`$ in $`L^1`$ on the support of $`f`$, bounded upper Fatou followed by dominated convergence gives the same conclusion in integrated absolute error there, with $`A_J`$ itself.

Thus the original integral is unchanged on replacing $`F`$ by $`J_F`$. One may test the displacement residues and the lattice marking at a common multiple of their moduli. A countable determining family of tests on the finite levels and passage to their inverse limit now prove the claimed conditional law.
