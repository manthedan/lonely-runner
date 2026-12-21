# THM_RETAINED_PAIRS

[THM_RETAINED_PAIRS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_RETAINED_DISCREPANCY].** Let $`N\to\infty`$. Use any two finite sets of positive integer labels with weights $`\alpha_v,\beta_w\in[0,1]`$ whose totals are $`O(N)`$. Put

```math
g=(v,w),\quad a=v/g,\quad b=w/g,\quad H=\max(a,b),\quad R=H/N.
```

Call the lists separated in weight if

```math
\sum_{H\le LN}\alpha_v\beta_w=o_L(N^2)\qquad(L>0\text{ fixed}). \tag{1}
```

For each label use a Boolean mask on its numerator, depending only on the gcd with the label and nonincreasing under divisibility of this gcd, of mean $`\alpha_v`$ or $`\beta_w`$. For $`D\ne0`$ let $`P(D)`$ be the fraction of solutions of $`a m-b n=D`$ modulo $`(n,m)\mapsto(n+v,m+w)`$ passing both masks, on $`n,m`$ respectively.

2. **Step 2 [uses 1]. Theorem.** Under (1), writing

```math
E_{vw}=\sup_{R\le T_0\le gab}\ \sup_{0\le T\le T_0}
T_0^{-1}\left|\sum_{1\le D\le T}P(D)-T\alpha_v\beta_w\right|,
```

we have $`\sum_{v,w} E_{vw}=o(N^2)`$. In particular [Scale Mass (6)](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) holds unchanged for these masks with distinct-center restriction, even with unbounded cardinality relative to $`N`$. Here (6) means its displayed product test, not the extension to arbitrary joint functions.

   Suppose the first list has at most one retained label per center and is sparse in weight on each fixed linear grid:

```math
\sup_{d\ge1}\sum_{v\in d[CN]}\alpha_v=o_C(N)
  \qquad(C>0\text{ fixed}). \tag{2}
```

Then (1) holds with itself. To compare instead with the full grid $`G[CN]`$, weights one, it suffices that for every fixed $`A>0`$,

```math
\sum_{\substack{v/G=r/s\ {\mathrm{reduced}}\\r\le AN,\ s\le A}}\alpha_v=o_A(N).
\tag{3}
```

Steps 3–6 proving these two arithmetic assertions need no monotonicity.

3. **Step 3 [uses 1]. Weighted graph input.** In [Scale Mass §1](../../archive/legacy/scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) replace every vertex count with total vertex weight and every edge count with total product weight. In its (3)–(5) these replacements are valid directly. Indeed the maximizing-prime argument uses only vertex and edge proportions, with the edge law normalized from the product weight. The exceptional-prime and edge deletion losses are measured in this same law. The count of vertices of bounded rational height remains an upper bound for their weight since each has weight at most one. Thus the two lower height cuts still leave the indicated weighted edge mass. The dense case allows total weights $`O(N)`$ by changing fixed constants. Finally dyadic summation uses only the sum of relative masses. This proves, for $`y=0`$ or $`y\ge20`$, $`W_y(k)=\exp(y\sum_{p>y,\ p\mid k}1/p)`$,

```math
\sum_{\substack{H\le LN\\W_y(ab)\ge Z}}\alpha_v\beta_w
  \ll N^2 (L^2/Z)^{2/5},\qquad Z\ge1. \tag{4}
```

4. **Step 4 [uses 2,3].** If (1) failed for the first list with itself, the same dyadic refinement and dense case give labels of total weight $`\gg N`$ of form $`v=z r/s`$, $`s\mid z`$, $`s\asymp D_0,\ r\ll N/D_0`$, with $`z`$ integral. Bounded $`D_0`$ contradicts (2) by fixing $`s`$. For $`D_0\to\infty`$, the retained mass argument of [Scale Mass §2](../../archive/legacy/scale-mass/README.md#2-reduction-to-large-reduced-ratios) bounds their weight divided by $`N`$ by a constant times the natural density of integers with a divisor comparable to $`D_0`$, tending to zero. That argument only needs the indicated labels and uniqueness at each center, as the charged lengths $`2/(Nv)`$ sum to twice their normalized weight.

5. **Step 5 [uses 1,2].** For (3) write $`w=Gk`$, $`v/G=r/s`$ as there. If $`H\le LN`$, then $`d=(k,r)`$ satisfies $`\max(r,sk)\le LN d`$. Ignore $`k<\delta N`$, costing $`O(\delta N^2)`$ in weight. For $`\delta N\le k\le CN`$ this forces

```math
d\ge c_{\delta,L}\max(r/N,s)=c_{\delta,L} B.
```

For fixed $`v`$ this permits at most $`O_{\delta,L,C}(N T(r)/\sqrt B)`$ such $`k`$, summing $`CN/d`$ over eligible divisors, where $`T(r)=\sum_{d\mid r}d^{-1/2}`$.

6. **Step 6 [uses 5].** We have $`\sum_{r\le X}T(r)^8\ll X`$, by expanding the divisor sum and summing reciprocal lcm factors. The local series off its constant term is $`O(p^{-3/2})`$ since every nonzero exponent tuple costs at least $`1/p`$ times the product of the eight inverse square-root weights. Thus in $`B\in[A,2A)`$ only $`O_\epsilon(NA^{-2})`$ labels have $`T(r)\ge\epsilon\sqrt B`$, allowing $`2A`$ choices for $`s`$. Sum over dyadic $`A`$ and use (3) for bounded $`B`$. The other labels cost $`O_{\delta,L,C}(\epsilon N^2)`$. Taking $`\epsilon,\delta`$ to zero successively proves the claim.

7. **Step 7 [uses 1]. Relative local bounds.** Put $`J(k)=\prod_{p\mid k}(1-1/p)^{-2}`$ and $`J_y=\prod_{p\le y}(1-1/p)^{-2}`$. As in [Scale Mass §3](../../archive/legacy/scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers), at fixed $`D`$ the local pairs of valuations in the $`g`$ representatives are independent across primes and depend only on the valuations of $`D`$. Mixing one pair over a geometric input with $`\Pr(v_p(D)\ge e)=p^{-e}`$ gives independent Haar valuations, capped at the respective label exponents.

   With other primes fixed, divide the local mask-product expectation by its expectation on independent Haar valuations. A zero denominator implies both expectations zero by nonnegativity. Otherwise the ratio is at most $`(1-1/p)^{-2}`$ by monotonicity, using both valuations zero in the denominator. At $`p\nmid abD`$ the ratio is at most one by [Uniform Turnover §1](../../archive/legacy/uniform-turnover/product.md#1-a-product-bound-at-a-fixed-displacement): the two valuations cannot be simultaneously positive and each has its own correct marginal.

8. **Step 8 [uses 7].** Replacing local laws by independent inputs one prime at a time gives

```math
P(D)\le\alpha_v\beta_w J(ab)J(D).
```

This holds also for a mixture with any subset of the primes already replaced. At one prime the deviation of the ratio from one is bounded by four times the total variation distance, by the same maximum argument. For $`p\nmid ab`$ this distance is $`O(1_{p\mid D}/p+1/p^2)`$ by the marginal calculation in Scale Mass §3 (compare the event of two positive valuations). For $`p\mid ab`$ it is $`O(1_{p\mid D}+1/p)`$ since one valuation has the correct marginal and the other is zero if $`p\nmid D`$.

9. **Step 9 [uses 7,8].** For any fixed $`r>0`$, $`\sum_{n\le X}J(n)^r\ll_r X`$ by expanding into nonnegative squarefree divisor coefficients, giving factors $`1+O_r(p^{-2})`$. Also $`\sum_{n\le X,p\mid n} J(n)\ll X/p`$ by submultiplicativity. Thus replacing all primes above $`y`$ before summing on the prefix costs at most

```math
O\left(T_0\alpha_v\beta_w J(ab)
  \left(\sum_{p>y}p^{-2}+\sum_{p>y,\ p\mid ab}1/p\right)\right). \tag{5}
```

Indeed telescope, applying the relative deviation estimate for one prime times the bound with that prime already replaced. We also have $`E_{vw}\ll\alpha_v\beta_w J(ab)`$ directly.

10. **Step 10 [uses 7].** For $`2^j\le R<2^{j+1}`$ with $`j`$ large put $`y=j^2`$. After replacing the large primes, the mask-product expectation as a function of the small-prime valuations is at most $`\alpha_v\beta_w J_y`$. We have $`J_y\ll(\log y)^6`$, for instance by taking logarithms, using $`1/p\le 3p^{-1-1/\log y}`$ up to $`y`$ and the Euler product with $`\zeta(1+1/\log y)\le 1+\log y`$. The total absolute prefix discrepancy of these valuations from geometric inputs is

```math
O\left(T_0(\log j)^2/j\right).
```

Indeed the small-prime proof in Scale Mass §3 uses Markov for the part with $`\prod_{p\le y}p^{v_p(D)}>R^{1/4}`$, at cost $`O(T_0(\log y)^2/\log R)`$. On the rest, summing its two sieve errors gives $`R^{1/4+o(1)}+O(T_0\log R\,B_J)`$, with $`J=\lfloor\sqrt{\log R}\rfloor`$, $`B_J=\sum_{l\ge J}(\sum_{p\le y}1/p)^l/l!`$. Here $`B_J`$ decays faster than any negative power of $`j`$ since $`\sum_{p\le y}1/p=O(\log j)`$. Thus replacing the small-prime inputs too costs $`o(T_0\alpha_v\beta_w)`$ uniformly, and the resulting expectation is exactly $`\alpha_v\beta_w`$.

11. **Step 11 [uses 3,9,10].** For $`y\ge20`$,

```math
J(ab)\le J_y W_y(ab)^{4/y}.
```

On the same dyadic block, if $`W_y(ab)\le\exp(j^{3/2})`$, (5) is $`o(T_0\alpha_v\beta_w)`$ by the bound on $`J_y`$. On the exceptional pairs, use Step 9 and sum (4) over dyadic values above $`\exp(j^{3/2})`$. The total $`E_{vw}/N^2`$ there is

```math
O\left(J_y 2^{4j/5}\exp(-(2/5-4/y)j^{3/2})\right),
```

summably small. For $`R`$ bounded use fixed $`y=40`$, first removing the arbitrarily small tail at large $`W_y`$ by the same argument, then using (1) for bounded $`W_y`$. This proves $`\sum E_{vw}=o(N^2)`$ by fixing and then increasing the bound on $`R`$.

12. **Step 12 [uses 2,11].** The signs of $`D`$ are symmetric by the masks. In (6) of Scale Mass use $`T_0=\max(1,2K)R`$ in our notation for tests supported in $`[0,K]`$. Partial summation costs $`O_K(E_{vw}/N^2)`$ per pair since the shorter length times $`gR`$ equals $`2/N^2`$. The same bound works for the larger shifts in [Grid Bessel §2](../../archive/legacy/grid-bessel/packing.md#2-counts-at-a-sequence-of-displacements), with a constant depending on its fixed smoothing and index bounds: there $`T_0=C h gab`$ and the bound on variation is $`O(1/(hN^2vw))`$. Both use only nonzero differences.
