# Prime projections on a marked incidence

[Main statement](README.md)

## 1. The representation

Write $`\mathbb A_f`$ for the finite adeles, with additive Haar measure giving $`\widehat{\mathbb Z}`$ volume one. Fix $`v\in\widehat{\mathbb Z}`$. We use

```math
\mathcal L=L^2(dy\,da\,dz\,dl\,d\omega;\mathcal V),\qquad
(y,a,z,l)\in\mathbb R\times\mathbb A_f\times\mathbb R\times\mathbb A_f.
```

Here $`\mathcal V`$ is arbitrary separable multiplicity and $`\omega`$ ranges over the probability space of auxiliary ordinary and polynomial observations, as in [the application](application.md). Let $`\mathcal D`$ be the subspace independent of $`\omega`$. For positive rational $`q`$ and $`b\in\mathbb A_f`$ use the pullbacks of

```math
(y,a,z,l,\omega)\longmapsto
(q y,q a+b,q z,q l+v b,\Lambda_{q,b}\omega). \tag{1}
```

The action $`\Lambda`$ is the change of time by dilation $`q`$ and finite shift $`b`$. Its real part acts by the diagonal matrix with vertical entry $`q`$. In each factor the finite vertical numerator changes by

```math
n\longmapsto qn+b(s_i u+h_i^\top k), \tag{2}
```

with unchanged horizontal index $`u`$ and layer $`k`$, where $`s_i,h_i`$ are the limiting profinite coefficients. The sign uses the convention of errors $`N(wt-n)`$. The rational integral-module change and the substitutions in the coefficient groups use [Marked fiber, extension §§1–3](../marked-fiber/extended.md). These maps preserve probability and depend strongly continuously on $`b`$. Indeed at $`q=1`$ a finite shift sufficiently divisible at a fixed level and integral elsewhere has no effect on tests at that level. Rational shifts suffice by density, with the module maps depending on only fixed precision for each fixed $`q,b`$ and test level.

**Separation lemma.** If a bounded operator $`C`$ commutes with (1) and multiplication by bounded functions of $`l`$, then $`\mathcal D`$ reduces $`C`$. It is enough that (1) hold for shifts supported away from some fixed finite set of primes and for $`q`$ a unit there. There is no condition on the prime factors of $`v`$, even when $`v=0`$.

## 2. Removing the good vertical coordinates

Call primes **good** where $`v`$ is a unit and **bad** elsewhere, omitting the fixed finite set. Let $`\tau(l)`$ be $`l_p/v_p`$ at good primes, zero elsewhere. Use the unitary

```math
(S F)(y,a,z,l,\omega)=F(y,a+\tau(l),z,l,\Lambda_{1,\tau(l)}\omega).
```

It preserves $`\mathcal D`$ and its orthogonal complement. It commutes with all dilations and conjugates shifts supported on good primes to translations of the good part of $`l`$ alone, since $`\tau(l+vb)=\tau(l)+b`$ for such $`b`$. Thus $`S C S^{-1}`$ acts independently of those coordinates. Commutation with bounded multiplications first gives a measurable operator field in those coordinates, and translation invariance makes each scalar matrix entry constant almost everywhere. One may check this by smoothing with compactly supported functions and using a countable dense set of matrix entries.

Omit the good part of $`l`$ entirely, and write $`C`$ for the resulting operator. Denote by $`U_q`$ the normalized pullback of (1) with $`b=0`$ on this smaller space. The scalar for unitarity is $`\sqrt{q_g}`$ where $`q_g=\prod_{p\ \mathrm{good}}p^{\nu_p(q)}`$. The operators $`U_q`$ still commute with $`C`$. In particular this holds if we later restrict $`q`$ to primes larger than a new fixed cutoff.

At a bad prime $`p`$ denote by $`T_b`$ the pullback of (1) at $`q=1`$ with shift supported there. Use the mutually commuting orthogonal projections

```math
E_{p,0}=\int_{\mathbb Z_p}T_b\,db,\qquad
E_p=\int_{p^{-1}\mathbb Z_p} T_b\,d_{\mathrm{prob}} b,\qquad
M_p=1_{\{l_p\in\mathbb Z_p\}}.
```

Both averages are normalized. The multiplication $`M_p`$ commutes with the two averages since $`v_p\in p\mathbb Z_p`$.

## 3. Three outcomes per bad prime

Work on $`E_{p,0}M_p`$. Write $`E=E_p`$, $`B=1_{\{l_p\in p\mathbb Z_p\}}`$ and define

```math
A_p=E,\qquad
L_p=
\begin{cases}
  (1-E)B(1-E)/(1-1/p),&\nu_p(v)=1,\\
  (1-E)B,&\nu_p(v)\ge2,
\end{cases}
\qquad N_p=1-A_p-L_p. \tag{3}
```

Extend by zero on the complementary subspace. The three projections are pairwise orthogonal and commute with $`C`$. In the second case $`B`$ commutes with $`E`$. In the first case

```math
B E B=B/p,\qquad E B E=E/p
```

on this subspace. Indeed among the $`p`$ residue shifts only the identity preserves the selected vertical class, and exactly one takes each vertical class there. These identities prove the projection formula. Distinct primes commute. Multiplication by a rational $`q`$ that is a unit at $`p`$ normalizes both averaging groups and preserves both vertical tests, hence $`U_q`$ commutes with all three projections.

Fix a large cutoff $`R`$ above all initial exceptions. For $`x>R`$ write $`\mathcal B,\mathcal G`$ for the bad and good primes in $`[R,x]`$. A pattern consists of $`T\subset\mathcal B`$ and $`A\subset T`$. Put

```math
\begin{aligned}
  P_{T,A}&=\prod_{p\in A} A_p\prod_{p\in T\setminus A}L_p
    \prod_{p\in\mathcal B\setminus T}N_p,\\
  q_A&=\prod_{p\in A}p^{-1},\qquad
    (W_T F)_A=U_{q_A}P_{T,A} F,\qquad W=(W_T)_T.
\end{aligned} \tag{4}
```

The map $`W`$ is a contraction into the direct sum of copies of the original space. It intertwines $`C,C^*`$ with their componentwise actions, and intertwines every $`U_q`$ for $`q`$ generated by $`\mathcal G`$ with its componentwise action.

## 4. The vectors independent of the auxiliary observations

Use additive Fourier transform in $`a`$, with self-dual Haar measure and character of conductor $`\widehat{\mathbb Z}`$, writing $`\xi`$ for the dual variable. At almost all primes a dense family of vectors of $`\mathcal D`$ has local factor $`1_{\mathbb Z_p}(\xi_p)`$ and, when present, $`1_{\mathbb Z_p}(l_p)`$. Fix such a vector and take $`R`$ past the exceptions. At a bad prime the reference vector on this square is denoted by $`f_0`$. The three components of $`f_0`$ in (3) can be replaced by

```math
\begin{array}{ll}
  A:&1_{\{\xi_p\in p\mathbb Z_p\}} f_0,\\
  L:&1_{\{l_p\in p\mathbb Z_p\}} f_0,\\
  N:&1_{\{\xi_p,l_p\in\mathbb Z_p^\times\}} f_0.
\end{array} \tag{5}
```

The total squared error at that prime is $`O(p^{-2})`$. In fact the translation character average gives the first component exactly, and $`\|EB f_0\|=\|BE f_0\|=1/p`$. For $`EB`$ this follows from one available residue shift if $`\nu_p(v)=1`$, and direct multiplication of indicators otherwise. Formula (3) now gives the second approximation, and inclusion-exclusion gives the third. The ideal three components have total squared norm $`1+1/p^2`$. Their inner product with the exact three components, summed over the components, is real by conjugation under $`\xi_p\mapsto-\xi_p`$, hence $`1+O(p^{-2})`$. Multiplying norms and inner products shows that in (4) the total norm error is

```math
O\left((\sum_{p\ge R}p^{-2})^{1/2}\right)\|F\|. \tag{6}
```

Pass to logarithmic coordinates for $`|y|,|z|`$ with unitary factors $`\sqrt{|y z|}`$ and then Fourier transform both logs with negative signs. Write $`\tau`$ for the sum of the real frequencies. Resolve the finite coordinates below $`R`$ into characters of multiplication by units, denoting the resulting Dirichlet character by $`\chi`$. It suffices to use finitely many characters at a time. After these changes, $`U_{q_A}`$ on (5) replaces **every** component $`A`$ by $`L`$ at its primes. Indeed at $`p\in A`$ it substitutes $`(p\xi_p,l_p/p)`$ up to units, and the finite Fourier and real normalization factors cancel. All entries with a given $`T`$ are now the same vector times the phases

```math
\chi(q_A) e^{i\tau\log q_A},\qquad A\subset T. \tag{7}
```

The common local square norm for that vector on $`\mathcal B`$ is

```math
\kappa_T=\prod_{p\in T}p^{-1}
\prod_{p\in\mathcal B\setminus T}(1-1/p)^2.
```

For the good generators $`U_p`$ the spectral variables on this vector, at given $`\chi,\tau`$, are

```math
\chi(p) e^{i\tau\log p} Z_p,\qquad
\mathbb E Z_p^k=p^{-|k|/2}\quad(k\in\mathbb Z), \tag{8}
```

with independent $`Z_p`$. This follows by the same unitary normalization, since the local overlap of $`1_{\mathbb Z_p}(\xi_p)`$ with its normalized dilation by $`p^k`$ is $`p^{-|k|/2}`$. All other new finite primes carry unit-invariant factors. Factoring every Fourier coefficient proves (8), including the joint matrix law with (7).

We next bound the matrix spectral densities on [the orthogonal complement](decay.md), then combine these estimates in [the separation argument](separation.md).
