# Averaging at the first site

[Results](README.md) · [The operator lemma](displacements.md)

Work in $`\mathcal H=L^2`$ of the full sample. Denote the group action on it by $`U`$, using pullback by the inverse transformation. The operator $`I`$ of (1) intertwines that action with the action on $`L^2(G)`$. Use one fixed positive threshold in defining the carrier $`C`$ and scale the two centered tests to have absolute value at most one.

## 1. Uniformly bounded averages

For any $`u\in\mathcal H`$ put

```math
D_{ab}(u)=\mathbb E[u\overline{V_{ab}}\mid B].
```

For each fixed $`a`$, pairwise independence of the marks given $`B`$ gives

```math
\sum_{b\ne a}|D_{ab}(u)|^2
  \le\mathbb E[|u\overline{H_1(a)}|^2\mid B]
  \le\mathbb E[|u|^2\mid B]. \tag{4}
```

Indeed apply Bessel's inequality to the orthogonal family $`H_2(b)`$ of conditional norms at most one.

The normalized counts of $`C`$ in finite-volume sets tend in $`L^2`$ to a bounded random variable $`c_C`$ when volume tends to infinity. Here and below the sets are deterministic. The factorial density is constant by translation and rational dilation invariance and symmetry, so for any two probability densities the expected square of the difference of their counts is the intensity times their squared $`L^2(G)`$ distance. This proves the convergence, including for averages against any probability densities with $`L^2`$ norm tending to zero. Boundedness of $`c_C`$ follows from the positive atom threshold and the full rate, as in [the carrier calculation](../prime-weyl/visible.md#2-a-conditional-count-measure). Equivalently the carrier counts times the threshold are bounded by the Kronecker predictions of the full counts. The latter counts against the same probability densities tend to the deterministic full rate by the factorial product law.

Take bounded compactly supported probability densities $`\varphi_n`$ on $`G`$ with $`\|\varphi_n\|_2\to0`$, asymptotically unchanged in $`L^1`$ by every fixed translation and positive rational dilation. For instance average uniform probabilities on $`qF_n`$ as $`q`$ ranges over the products of the first $`n`$ primes with individual integer exponents in $`[-n,n]`$. Write $`R_n`$ for the product of their $`n`$th powers. Take

```math
F_n=[-R_n^2,R_n^2]\times (n! R_n)^{-1}K.
```

The real half-length after scaling is at least $`R_n`$ and the compact open finite part contains $`(n!)^{-1}K`$. This proves translation invariance in the limit. Multiplying $`q`$ by a fixed positive rational changes a vanishing proportion of the averaging set. The $`L^2`$ estimate follows from the growing volume, unchanged by each dilation.

For bounded $`u,v`$ define, first for compactly supported continuous $`f`$ of the displacement,

```math
S_n(f;u,v)=
  \mathbb E\sum_{a\ne b}\varphi_n(a) f(b-a)
D_{ab}(u)\overline{D_{ab}(v)}. \tag{5}
```

The factorial bound gives

```math
|S_n(f;u,v)|\le C_0\|u\|_\infty\|v\|_\infty\|f\|_1. \tag{6}
```

For $`0\le f\le1`$, (4) gives

```math
0\le S_n(f;u,u)\le
  \mathbb E[C(\varphi_n)|u|^2]
  \longrightarrow \mathbb E[c_C|u|^2] \tag{7}
```

where the arrow concerns the upper bound. Cauchy–Schwarz gives the corresponding mixed bound for any $`|f|\le1`$.

## 2. The operator measure

Pass to one subsequence giving limits for a countable dense set of continuous tests and a countable dense set of bounded sample functions. Here we may take uniform approximation on increasing compact supports for the tests and $`L^2`$ approximation for the sample functions. By (7) on differences, the limits then exist for all the indicated tests and bounded sample functions. Denote the limits by $`\langle A(f)u,v\rangle`$ using the inner product linear in the first variable. The operators extend by continuity with $`\|A(f)\|\le \|c_C\|_\infty\|f\|_\infty`$. Positivity for nonnegative tests and representation of positive linear functionals on continuous functions vanishing at infinity give a positive bounded operator measure $`A(L)`$ as in Lemma 1. Explicitly, represent each diagonal form by its positive measure and polarize. The bound on the total mass gives bounded operators on every set. By (6) the measures for bounded functions vanish on Haar null sets, and density gives this for all vectors.

These operators commute with multiplication by every bounded function of $`B`$, by (5). They commute with translations and transform as

```math
U_q A(L)U_q^{-1}=A(qL).
```

Indeed transport both sites in (5), using the transformation of conditional expectations under the background action. The displacement is unchanged by a translation and multiplied by $`q`$ under dilation. Replacing $`\varphi_n`$ by a transformed density costs $`o(1)`$ by the bound (6) with the extra factor given by the $`L^1`$ difference. This proves the assertions on the continuous tests and hence for the measures. By Lemma 1,

```math
A(G)I(f)=0 \qquad(f\in L^2(G)). \tag{8}
```

## 3. A trace identity

Let $`\mathcal M`$ be any finite translation-invariant module over $`B`$ with projection $`P`$ and conditional orthonormal sections $`u_i`$ as in §1 of the [statement](README.md). They need only be square integrable. For a nonnegative compactly supported continuous test $`f`$ we claim

```math
\sum_{i=1}^r\langle A(f)u_i,u_i\rangle
  =\mathbb E\sum_{\substack{a\in C\cap D\\ b\in C,\ b\ne a}}
f(b-a)\,\mathbb E[|P V_{ab}|^2\mid B]. \tag{9}
```

In fact the sum of the squared coefficients at $`a,b`$ equals the displayed conditional squared norm by the formula for projection in a conditional orthonormal basis. The norm is intrinsic and transforms with the sites under translations since $`P`$ commutes with them. Thus the expected sum with the first site restricted to any region scales as its Haar volume by stationarity. The measure is locally finite by (4). Replacing $`1_D(a)`$ by $`\varphi_n(a)`$ therefore preserves the right side, giving exactly the sum of (5) for the sections. To pass to the limit for an unbounded section, truncate it at absolute value $`M`$. The conditional squared norm of its error is bounded by one and tends to zero in mean. The bound (7) and $`L^2`$ convergence of $`C(\varphi_n)`$ show that the error in the diagonal form tends to zero as $`M\to\infty`$ after the upper limit in $`n`$. Use Cauchy–Schwarz for the cross term. This proves (9).
In particular if $`\mathcal M\subset\mathcal N=\ker A(G)`$, then $`P V_{ab}=0`$ for all distinct pairs almost surely. Indeed (9) vanishes by positivity. Exhaust displacements and translate $`D`$ by a countable collection covering $`G`$.

## 4. The compact projection

The projection $`P_{\mathcal N}`$ commutes with translations and with multiplication by bounded functions of $`B`$ by §2. It maps any finite translation-invariant module into another such module contained in $`\mathcal N`$. To see this take the closed span over $`B`$ of the images of its finitely many conditional orthonormal sections. Conditional Gram–Schmidt, setting a normalized vector to zero when its norm vanishes, gives at most the original number of sections. Division by a nonzero conditional norm can be approximated by bounded multipliers in this construction, by truncation. Translation invariance follows from the commutations. Thus $`P_{\mathcal N}`$ preserves $`\mathcal H_c`$ and, being self-adjoint, commutes with $`P_c`$. Also $`\mathcal H_c\cap\mathcal N`$ is spanned after closure by its finite translation-invariant modules, by applying $`P_{\mathcal N}`$ to the spanning modules for $`\mathcal H_c`$.

By §3 every $`V`$ in (2) is orthogonal to this intersection. Since $`P_c I(f)`$ lies in it by (8), this proves the unconditioned equality in (3). The same holds with $`V`$ multiplied by any bounded function of $`B`$, and $`P_c`$ commutes with those multiplications. This gives (3) itself and extends it by $`L^2`$ continuity.

Finally, for one centered test $`H_i(a)`$, the sum over $`a`$ of the conditional squared norms of its projections onto any finite translation-invariant module of rank at most $`r`$ is at most $`r`$, by Bessel's inequality applied to its sections. The expected weighted count on $`G`$ is translation invariant and finite, hence zero. This proves the one-site assertion, completing the proof.
