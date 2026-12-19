# Uniform frequency of short neighboring gaps

[Main results and proof index](README.md)

## 1. Many scales

Keep the normalized process of [the common speed case](process.md#4-a-common-limiting-speed). For $`0<h\le1`$ put $`r_h=\int_0^h f(s)\,ds`$. We give explicit uniform lower bounds on $`r_h`$. This step prevents a pair count at small distance from being carried entirely by very rare windows with very high counts.

Use an integer $`D\ge1`$ to be chosen, $`T=2hD`$, and $`J=2T`$. Let $`X`$ count the points of $`P`$ in $`[0,T]`$. Its mean and variance both equal $`T`$. Thus

```math
\mathbb E\left[\binom X2\mathbf1_{\{X>J\}}\right]\le2T. \tag{10}
```

Indeed $`X^2\le4(X-T)^2`$ there.

For $`1\le d\le D`$ take one of the copies of $`dP`$ inside $`P`$ in [§2 of the process argument](process.md#2-smaller-processes-inside-the-selected-one). Count forward pairs in this copy, both in the window and at lag in $`(dh/2,dh]`$. The expected count is

```math
\frac1{d^2}\int_{dh/2}^{dh}(T-s)\,ds
  \ge\frac{Th}{4d}. \tag{11}
```

On $`X\le J`$, each such pair begins at a point with next point of that copy at distance at most $`dh`$, and at most $`J`$ pairs can begin there. Thus the expected count restricted to $`X\le J`$ is at most $`JT r_h/d`$, by the adjacent intensity of that copy.

If $`\beta=1/2`$, take $`k=\lceil16/h\rceil`$ and $`D=2^{k-1}`$. At each $`d=1,2,4,\ldots,D`$ take all $`d`$ residue classes. The counted pairs do not repeat, since the classes partition and the lag ranges are disjoint across scales. By (10) and (11)

```math
k(h/4-Jr_h)\le2,\qquad
r_h\ge h/(8J)=1/(32D). \tag{12}
```

This estimate needs only the one-prime marked model of two residue classes and all its iterates.

## 2. Without a valuation condition

Use each prime $`p\le D`$ and the one copy $`pU`$. Let $`\mu`$ denote the normalized intensity of cluster marks, so $`\mu(U)=1`$ and $`\mu(dU)=1/d`$. Select one witnessing root on $`U`$ with finite coordinate $`a(C)\in\widehat{\mathbb Z}`$, in a fixed measurable order. Under $`\mu|_U`$ this coordinate has law dominated by $`M=2C`$ times Haar probability. Indeed the unnormalized raw intensity in the ordinary gate is at most $`C`$ times Haar since $`v/A\to1`$ uniformly, and $`\lambda=m/2\ge1/2`$.

Put $`A_p=\{C\in U:a(C)\in p\widehat{\mathbb Z}\}`$ and $`B=\sum_{p\le D}1/p`$. As in [the selected-root argument](../cluster-rigidity/README.md#3-select-one-root),

```math
A_p\subseteq pU,\qquad
A_p\cap A_q\subseteq pqU\quad(p\ne q),\qquad
\sum_{p\le D}\mu(pU\setminus A_p)\le\sqrt{M B}.
```

Indeed the same root witnesses both divisibilities. The sum of the missing masses is the integral of $`B-\sum_{p\le D}\mathbf1_{A_p}`$ on $`U`$, bounded by Cauchy–Schwarz using the Haar variance at most $`B`$.

In (11) restrict to pairs with both marks in $`A_p`$. By the pair formula this loses at most $`Th\,\mu(pU\setminus A_p)`$ in expectation, since the lag range has length $`ph/2`$ and $`\mu(pU)=1/p`$. Repetition in the counts for $`p<q`$ costs at most $`Th/(2p q^2)`$ in expectation, using $`A_p\cap A_q\subseteq pqU`$ and the shorter lag range. Over all primes the sum of the latter bounds is at most $`2Th`$, even summing over all integers by $`\sum_{q\ge2}(1+\log q)/q^2\le2`$.

As in §1, on $`X\le J`$ the total expected count is at most $`JT r_h B`$. On $`X>J`$ it is at most (10) plus all the repetition costs, since an object counted $`n`$ times contributes at most $`1+\binom n2`$ when $`n\ge1`$. Consequently

```math
(h/4-J r_h)B\le2+h\sqrt{M B}+2h.
```

Choose finite $`D`$ sufficiently large that $`B\ge256\max(M,1/h)`$. This is possible by divergence of the sum of prime reciprocals. The right side divided by $`B`$ is at most $`h/8`$, giving (12) again.

## 3. A strict margin

Take $`h=1/32`$ and $`c=c_\beta`$. For $`0<s\le h`$ the two terms $`K(s/m)`$ and $`K(2s/m)`$ vanish by [the active intervals](dual.md#2-exact-optimization), since $`m\ge1`$. At these $`s`$ the integrand factor used for (8) therefore exceeds $`s-cm`$ by at least $`c-h`$. We obtain

```math
cm+C_\beta(c)m^2\ \ge\ 1+\frac{c-h}{32D}.
```

The left side is continuous and strictly increasing for $`m>0`$ and equals one at $`m_\beta`$. This gives a uniform positive margin depending only on $`C`$ in the first case, and absolute in the unit-tag case. Use the smaller of the two margins in [Theorem 1](README.md#1-a-finite-conclusion).
