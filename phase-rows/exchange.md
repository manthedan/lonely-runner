# Testing a row chosen at the target

[Theorem](README.md#2-two-measures-on-rows) · [Applications](tests.md)

## 1. The estimate to prove

Use the notation of Theorem 1. Fix $`R,B\ge1`$. On any part of $`|s|\le R`$ take a measurable nonzero row $`w(z)\in\Gamma^*(X)`$ of length at most $`B`$. Let $`\lambda`$ be the measure of this choice on data and rows, using $`\nu`$ restricted to that part. For any $`\epsilon>0`$ we prove an estimate for **all** the generating functions of $`\mathscr I`$ with one constant:

```math
\int f\,d\lambda
\ \le\ \epsilon+C_{\epsilon,B,R}
\int_{\{|s|\le 2R,\ |v_\infty|\le 3B\}} f\,d\mathsf V. \tag{4}
```

This suffices. The generators include constants and are closed under continuous combinations with values in $`[0,1]`$, taking the union of their exceptional lists. With respect to the sum of the two finite measures in (4), every indicator in $`\mathscr I`$ is thus an $`L^1`$ limit of generators. Indeed one may approximate level tests first, then take finite Boolean combinations and apply the monotone class theorem. For the indicator of an event of zero volume (4) gives $`\lambda`$-mass at most $`\epsilon`$. Take $`\epsilon`$ arbitrarily small and exhaust the rows in measurable bases and the two bounds to obtain (3).

## 2. Exchange

Use [the exchange of regular agreements](../phase-sequences/profiles.md#2-which-primes-can-be-moved) on source window $`|s|\le 2R`$ with target window $`|s'|\le R`$. We detail the estimates we need from that proof.

Take integers $`H\to\infty`$ and $`m\to\infty`$ with $`m=o(H)`$. Independently choose $`h`$ uniformly among integers in $`[H/2,H]`$. Write $`Y=\exp(e^m)`$ and $`T=\exp(e^h)`$. The eligible list $`\mathcal J`$ uses primes $`Y<p\le T`$. Put $`d`$ equal to the product of all the eligible agreements, $`X_0=D_{1/d}(X-j_d)`$ with $`0\le j_d<d`$. The set $`\mathcal D`$ consists of all squarefree products of eligible primes in the same dyadic interval as $`d`$. Take $`q`$ uniform in $`\mathcal D`$, then $`b`$ uniform in $`\{0,\ldots,q-1\}`$, and apply (1).

Initially restrict only as in the cited exchange, requiring all agreements in the full prime range to be in the invariant array and of valuation one. This costs vanishing measure. The restriction, $`\mathcal J`$ and $`\mathcal D`$ are preserved exactly. On the target window the target measure before any other restriction equals the same restricted data measure times the independent law of $`h`$. In fact reversing (1) exchanges $`q,b`$ with $`d,j_d`$ and the time factor $`q/d`$ converts branch probability $`1/(q|\mathcal D|)`$ to $`1/(d|\mathcal D|)`$. Every reverse branch is available by the doubled source window.

Use the [estimates for a random endpoint](../phase-sequences/regular.md#3-the-resulting-cuts), with bound $`B`$ for the target rows. Impose the arrays and cuts there at both ends, and upper and lower fixed bounds on the source Euclidean covolume $`\Delta(X)`$. All constants can be fixed so that total losses in mass, counting also the initial restriction, are less than $`\epsilon/3`$ for all sufficiently large $`H`$. In particular

```math
\mathcal M=d\Gamma(X_0)\subseteq\Gamma(X),\quad
D=\operatorname{covol}(\mathcal M)=d\Delta(X),\quad
\lambda_1(\mathcal M)\ge T^{a_0} \tag{5}
```

in source Euclidean coordinates for a fixed $`a_0>0`$. At every prime $`\ell\le Y`$ the local closure of $`\mathcal M`$ is $`K_\ell(X)`$ by [the local quotient comparison](../phase-sequences/pullback.md#1-comparing-a-source-and-a-target).

Keep only branches on which the target choice is defined and put

```math
v=(q/d)w(z')\in\mathcal M^*,\qquad |v|\le2B.
```

The inclusion and norm bound are [comparison (24)](../phase-sequences/pullback.md#1-comparing-a-source-and-a-target). For each fixed source and $`h`$ let $`g(v)`$ be the sum of the original branch probabilities giving this row, without renormalization. For a given generator $`f`$ we may further discard sources whose exceptional list meets the primes above $`Y`$, at a cost tending to zero. Then the target test is precisely $`f(z,[v])`$ by (2).

## 3. Multiplicity and volume

Use the [multiplicity bound](../phase-sequences/pullback.md#3-multiplicity). It applies to **any** chosen nonzero bounded integral row at the target. Its derivation uses only the cuts there and the surjections $`\pi_p:\mathcal M^*\to\mathbb F_p`$ in (24) there. The near-constant character condition used to choose a row in that application is unnecessary for this bound.

Explicitly there are fixed $`0<\kappa<a_0/20`$ and $`0<\delta<\kappa/10`$. Use the indicated sublist $`\mathcal P=\mathcal J\cap(Y,\exp L]`$ with $`(\delta/e)\log T\le L\le\delta\log T`$, and put

```math
R(v)=\{p\in\mathcal P:\pi_p(v)=0\},\quad
P_A=\prod_{p\in A}p,\qquad
Z=\prod_{p\in\mathcal P}(1+1/p).
```

Then $`P_{R(v)}\le T^\kappa`$ on the support. By [the first bound in (9)](../phase-sequences/sieve.md#1-a-finite-measure-on-a-dual-lattice) we may drop a further arbitrarily small fixed amount of mass from each $`g`$, corresponding to large values of the subproduct concentration. Thus, with integrated losses at most $`\epsilon/3`$ in this step,

```math
g(v)\le C\frac{2^{|R(v)|}}{D Z}. \tag{6}
```

No constants in (5)–(6) depend on $`f`$.

Expand $`2^{|R(v)|}`$ as a sum over divisors $`n\mid P_{R(v)}`$, all at most $`T^\kappa`$. For each squarefree $`n\mid P_{\mathcal P}`$ in that range, at the fixed datum $`z`$,

```math
\sum_{\substack{v\in\mathcal M^*,\ |v|\le 2B\\
\pi_p(v)=0\ (p\mid n)}} f(z,[v])
\ \le\ \frac Dn
  \left(\int_{|v_\infty|\le3B} f(z,v)\,d\mathsf V_z(v)+o(1)\right).
\tag{7}
```

Here $`\mathsf V_z`$ is the row volume over $`z`$. The error tends to zero uniformly over the allowed arrays and moduli at this datum, with $`f`$ fixed.

Indeed on the compact product of the ball and the local integral modules at the fixed finite places of $`f`$, majorize the test on $`|v_\infty|\le2B`$ by smooth real functions with support in $`|v_\infty|\le3B`$, one for each of finitely many residue classes. Their total integral can be made arbitrarily close from above to the right-hand volume bound, by uniform continuity, using a real cutoff equal to one on the smaller ball. The modulus $`n_0`$ for these residues is fixed at the datum and its primes are eventually below $`Y`$. Thus the local modules used really are the local closures of $`\mathcal M^*`$ by (5) and duality.

Apply [the single-row lattice count (10)](../phase-sequences/sieve.md#2-lattice-counts) modulo $`n n_0\le T^{3\kappa}`$. The conditions from the primes of $`n`$ impose fraction $`1/n`$ independently of the fixed residues, by surjectivity and the Chinese remainder theorem. The estimate is uniform because the shortest nonzero length on the Fourier side is at least $`T^{a_0}/(n n_0)`$. Taking the upper limit before removing the approximation proves (7).

Finally $`\sum_{n\mid P_{\mathcal P}}1/n=Z`$. Combining (6) and (7) gives

```math
\limsup_{H\to\infty}
\mathbb E_h\sum_v g(v) f(z,[v])
  \le C\int_{|v_\infty|\le3B} f(z,v)\,d\mathsf V_z(v)
```

at almost every datum on the source window, taking $`g=0`$ on discarded sources. The prelimit integrand on the left is bounded by one. Integrating, using the target identity and adding back the losses proves (4).
