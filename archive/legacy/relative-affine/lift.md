# Prime averaging for the shifted pair

[Theorems](README.md) · [Two counts](counts.md) · [Short vectors](cusp.md)

## 1. Common divisibility

Use $`\mathcal J_N(t,\Delta)`$ and $`Y_s`$ from [the product identity](counts.md#3-conditional-bounds-and-the-product-identity). We prove that identity by induction on the number of linear systems plus the total number of offset slots. Allow all systems obtained by dropping factors and, after fixed unimodular changes of layers, omitting some slots and restricting the coefficients. Thus a constant extra slot may remain after the corresponding original slot has been dropped. Joint Haar convergence, (3) and the conditional bounds (4) of the counts chapter are inherited. Each remaining linear system is still based at one of the original times. With no system the identity is immediate.

Fix a centered continuous test $`F`$ of norm at most one at level $`m`$. Work on a subsequence with all needed limits. Use primes $`p\equiv1\bmod m`$ off the finite set from [the shift construction](shifts.md#2-choosing-the-shift). In each factor take the integral speed row of the time flow, including zero entries for the vertical coordinate and constant extra slots. Let $`e(p)`$ be the least valuation at $`p`$ over these rows, with $`\nu_p(0)=\infty`$. Put

```math
J_p=\{(v,w):p^{e(p)+1}\mid v,w\}.
```

We write $`Y_s(\mathcal R)`$ for restriction to a set of label pairs. In tests below $`F`$ without an argument means its value on the actual joint observation. We claim that for Boolean combinations $`\mathcal R`$ of any fixed bounded number of rectangles,

```math
\lim_{p\to\infty}\limsup_N\sup_{\mathcal R}
|\mathbb E Y_1(J_p\cap\mathcal R)F|=0. \tag{1}
```

Here is the pair estimate for this step and the next. We can omit the pairs of small height by [the deletion argument](counts.md#4-pairs-of-small-reduced-height). For a remaining pair put $`g=\gcd(v,w)`$, $`L=vw/g`$, $`R=H(v,w)/N`$. Fix any real displacement $`\Delta`$. At hit numerators $`n,l`$ in the two positions, compare

```math
D=(v l-w n)/g\quad\text{with}\quad L\Delta.
```

At scaled radius $`K`$ the signed integers $`D`$ lie in an interval of length $`O_K(R)`$. Each costs at most $`2K/(N^2 R)`$ in probability, by the $`g`$ lifts of the pair. For two fixed scaled radii $`\alpha,\beta`$ the unmasked pair probability is at most

```math
4\alpha\beta/N^2+O_{\alpha,\beta}(1/(N^2 R)),
\tag{2}
```

uniformly in the displacement. Sum the translated trapezoid on the mesh of spacing $`1/L`$ with error bounded by the variation times $`g`$. This also works at $`v/p,w`$ for fixed $`p\mid v`$ since the reduced pair height falls by at most $`p`$.

On $`J_p`$ relax both masks by ignoring the $`p`$ part of the numerator gcd. Changes require a numerator divisible by $`p`$. Divide that label and numerator by $`p`$ and use (2) with one radius divided by $`p`$. Hence the cost is $`O_K(1/p)`$ in upper limit, taking $`N`$ first. The relaxed product is invariant under shifting both times by $`m u/p^{e(p)+1}`$ for integral $`u`$. Other prime parts of each numerator gcd do not change. Average the test over $`0\le u<p`$ and restore the masks.

For fixed $`p`$ take subsequences so the rows divided by $`p^{e(p)}`$ are fixed modulo $`p`$. This shift acts exactly by the rational shears of [the shift lemma](../marked-pairs/shifts.md#2-statement), including on augmented factors since their extra offsets are constant. At least one row is nonzero modulo $`p`$. Along further subsequences of the primes the averaged test approaches, in the finer-level Haar $`L^2`$ norms, the projection onto a strictly smaller system. The product form of that lemma permits the same shift index in all factors. The fixed smaller system is of the type in the induction. The projection remains centered. To transfer the approximation first truncate $`Y_1`$ at a fixed bound, using uniform integrability to remove it afterwards. On each rectangle the induction hypothesis now applies, and bounded disjoint refinement gives (1).

Fix a tolerance $`\delta>0`$. Remove $`J_p`$ from the remaining label pairs whenever its remaining limiting size divided by $`N^2`$ exceeds $`\delta`$, using primes above a sufficiently high fixed threshold. Take simultaneous subsequences for all these sizes. There are at most $`1/\delta`$ steps. By (1) the total change in the tested integral for $`F`$ can be made at most $`\delta`$ in upper limit. Denote the surviving set by $`\mathcal R`$. This is a fixed finite Boolean combination of rectangles and

```math
\lim_N |J_p\cap\mathcal R|/N^2\le\delta
\tag{3}
```

at every prime still in use. Write $`D_s=Y_s(\mathcal R)`$. The small-height deletion may be applied or undone at each fixed radius at negligible cost.

## 2. The lift

Take finite blocks of the allowed primes and write $`H_*=\sum 1/p`$ over a block. Use brackets for the average with weights $`1/(pH_*)`$. Take $`N\to\infty`$ first, then let the minimum prime and $`H_*`$ tend to infinity. Such blocks exist by the prime reciprocal theorem for arithmetic progressions. For **any** one-bounded test $`f`$ of this system at level $`m`$ we have

```math
\mathbb E D_1 f(\mathcal J_N(t,\Delta))=
  \left\langle p^2\mathbb E D_p f(\mathcal J_N(pt,p\Delta))\right\rangle
  +O_K(\delta)+o(1).
\tag{4}
```

The restriction is the one chosen for $`F`$. We do not need it to approximate the full pair count against other tests.

Take time modulo $`m`$. At a target displacement $`\Delta'`$ use a canonical discrete representative as in [the shift construction](shifts.md#2-choosing-the-shift), with the real perturbation included. At a target pair use the integer $`D`$ from §1 at that displacement. Insert the weight

```math
H_*^{-1}\sum_{p:\,b\le e(p)}1_{\{p\mid D\}},
  \qquad b=\nu_p(g).
```

The error is $`O_K(\delta)+o(1)`$ against any bounded test. For the centered prime sum, the mean square on an integer interval of length comparable to $`R`$ is at most $`H_*+o(1)`$, uniformly in translation, by CRT at each fixed block as $`R\to\infty`$. This holds for any subset of the block fixed by the labels. Use the displacement probability bound of §1 and Cauchy–Schwarz. The omitted $`1/p`$ weights cost $`O_K(\delta)`$ by (2),(3).

For a fixed prime in this sum, we may generate $`\Delta'`$ from $`p\Delta`$ at negligible cost. Indeed use the canonical discrete index and the actual multiplied real part. The laws differ by $`o(1)`$ in total variation and the unweighted product has bounded expectation in time uniformly in the shift by Cauchy–Schwarz. Now we may replace the canonical representative by $`p\Delta`$ itself. The difference is $`m_N`$ times an integer. The second numerator changes by the corresponding multiple of $`w`$. Thus $`D`$ changes by a multiple of $`Lm_N`$, divisible by $`p`$ eventually. The retained marks and level observations are unchanged as well. This is why the **same** integer displacement could be used across all primes in the preceding square estimate.

At target time $`t'`$ with displacement now written $`p\Delta`$, take

```math
t=\frac{t'+mu/p^b+mj}{p},
  \qquad 0\le u<p^b,\quad 0\le j<p.
```

Average over $`u`$ and sum over $`j`$. The target numerators after the shifts must be divisible by $`p`$. If $`b=0`$, the two congruences specify one common $`j`$ exactly when $`p\mid D`$. For $`b>0`$ they specify $`u`$ modulo $`p`$ with that same compatibility condition, allowing all $`j`$. Thus the multiplicity is $`1_{\{p\mid D\}}`$. Source errors are divided by $`p`$. The test at $`(pt,p\Delta)`$ agrees with the target one since $`b\le e(p)`$.

For $`b=0`$ a retained target hit remains retained at the source. This uses divisibility monotonicity of the masks. For $`b>0`$ relax the masks at $`p`$ as in §1 for an upper bound. The other prime parts agree at the two ends of the lift. Changed source terms cost $`O_K(p^{-3})`$ in upper limit before restoring the Jacobian, by (2) with radii $`K/p^2,K/p`$ after dividing the affected speed by $`p`$. For each pair of labels, fixing $`u`$, summing over $`j`$ and integrating in $`t'`$ gives the Jacobian factor $`p`$. Thus for nonnegative tests the left side of (4) is bounded above by the right side, with the stated errors, extending the source sum to all of $`\mathcal R`$. The masses in (4) agree up to $`o(1)`$ by [the product of means (3)](counts.md#2-projection-of-one-count). Testing the complement and then taking linear combinations proves (4).

## 3. Conditional prime averages

Let $`T_p`$ be the [conditional prime operation](../nil-marks/prime.md#2-changing-time-by-a-prime). It uses a uniform line modulo $`p`$ on each linear lattice and the prescribed finer coefficient lifts. For fixed bounded continuous $`f`$ we can replace $`f(\mathcal J_N(pt,p\Delta))`$ in (4) by $`(T_p f)(\mathcal J_N(t,\Delta))`$ at cost $`o(1)`$ in the average.

Indeed the simultaneous multiplication gives exactly that operation on the actual finer data. In particular constant added slots are multiplied vertically by $`p`$ and the physical horizontal polynomials are unchanged. The same is true after the restrictions in §1. For each fixed finite collection of primes the remainders converge to bounded, conditionally independent centered variables given the old observation by [joint Haar convergence](shifts.md#3-a-common-base-and-extra-offsets) and CRT. Their largest absolute initial sum on $`[q,2q)`$ has sixth norm $`O_f(\sqrt q)`$ in upper limit by the conditional moment expansion and the martingale maximal inequality.

Discard products at which either enclosing count at radius $`K/p`$ in scaled error exceeds one. The cost before the factor $`p^2`$ is $`O_K(p^{-3})`$ in upper limit. In fact by [projection (2)](counts.md#2-projection-of-one-count), the expectation of

```math
A_{1,p}(t)1_{\{A_{1,p}(t)>1\}}A_{2,p}(t+\Delta)
```

factors up to $`o(1)`$ at fixed $`p`$. The first two factors together have expectation at most the second factorial moment $`O_K(p^{-2})`$, and we may interchange the roles.

On the remaining terms each count has at most one candidate after the first prime satisfying both cutoffs. Candidates can only disappear as the enclosing intervals shrink. For fixed numerators the actual interval tests hold on an interval of primes, and the label-pair restriction stays fixed. Thus summation by parts bounds the absolute sum of $`pD_p`$ times the remainders on the block by a constant times

```math
q\,1_{\{A_{1,q}(t) A_{2,q}(t+\Delta)>0\}}
\max_{q\le l<2q}\left|\sum_{q\le p\le l}
\big(f(\mathcal J_N(pt,p\Delta))-(T_p f)(\mathcal J_N(t,\Delta))\big)
\right|.
```

The indicator has $`L^{6/5}`$ norm $`O_K(q^{-5/3})`$ in upper limit by (3) of the counts chapter. The resulting $`O_{K,f}(q^{-1/6})`$ bound is summable over dyadic blocks. This proves the replacement and leaves the [prime means](cusp.md).
