# Exact recovery on compatible vector equations

[Main results and proof index](README.md)

This is a variant of [paths with unequal gcds](../freeze/README.md). The additional hypothesis concerns the existence of a simultaneous vector solution. The path estimate in §§1–2 requires no lower bound on pair heights. The application to hit scores in §3 uses a lower bound only in the small-coefficient estimates.

## 1. Lemma

Take all hypotheses of the [freeze theorem](../freeze/README.md#1-the-setting) **except** its lower bound on reduced pair heights. Thus in each of three positions use at most $`N`$ distinct positive integers of size at most $`N^C`$ for some fixed $`C`$. For each participating ordered triple choose one primitive relation of height $`h`$ with all three coefficients nonzero. Assume

```math
(\log N)^\epsilon\le\log h=o(\log N),\qquad  w\le1/h
```

for fixed $`0<\epsilon<1`$, the same two constant pair bounds, and the three normalized opposite divisor bounds of that theorem.

Assign each label a vector $`b_v`$ in a common rational vector space, separately by role if desired. Assume

```math
a_x b_x+a_y b_y+a_z b_z=0
```

on every participating triple, and that every pair of vectors in use is linearly independent. There is no bound on the dimension or sizes of the vector coordinates. Then the total weight is $`o(N^2)`$.

In fact, it suffices to have the following local property for every ordered choice of roles. For fixed anchor $`x`$, assign a nonzero rational value $`t_v`$ to each neighboring label in the other two roles, consistently throughout that anchor graph. On each edge require

```math
a_y t_y+a_z t_z=0. \tag{1}
```

Indeed the vector assumption implies this by applying a rational linear functional vanishing on $`b_x`$ but nonzero on the finitely many neighboring vectors. A finite union of proper subspaces does not cover the rational dual of their span modulo the anchor.

## 2. Proof

Under failure of the lemma use [preparation](../freeze/preparation.md) without change. It does not use the height lower bound. In a chosen band $`T/2\le\log h\le T`$ the normalized coefficients $`a_x'=a_x/u_x`$, and analogously in the other two roles, have the smooth-part and gcd hypotheses of [recovery](../freeze/recovery.md). Here $`u_x=\gcd(y,z)/G`$ with $`G=\gcd(x,y,z)`$. We prove the recovery lemma for all six orders with (1) in place of the lower pair heights.

In recovery Sections 1–2 omit the freezing step. All degree, copy and residual arguments still apply. In particular if the proposed own-coefficient conclusion fails, a fixed anchor and starting copy support paths of the prescribed even length

```math
m=(1+\xi+o(1))\frac{\log N}{E T}
```

for $`0<\xi<1/10`$, where $`E>0`$ is the limiting mean exponent of the two residual sizes. The sum of products of edge weights over the allowed paths is $`N^{-o(1)}`$ or larger. The path restrictions and admissible divisor counts of recovery Section 3 are unchanged. They use only $`\xi<1/10`$.

At this anchor define

```math
n_v=\frac{t_v}{\gcd(x,v)}.
```

Since $`\gcd(x,y)=G u_z`$ and $`\gcd(x,z)=G u_y`$, we have exactly

```math
a_y' n_y+a_z' n_z
  =\frac{a_y t_y+a_z t_z}{G u_y u_z}=0.
```

For an edge with endpoint copies of fixed factors $`F_y,F_z`$ and signed residuals $`r_y=a_y'/F_y`$, $`r_z=a_z'/F_z`$, this says

```math
r_y F_y n_y=-r_z F_z n_z.
```

Let $`S,R`$ be the products of the departing and arriving residuals along a path. All factors and assigned $`n_v`$ are nonzero. Telescoping the equalities gives

```math
\frac{S}{R}=\frac{F_m n_{v_m}}{F_0 n_{v_0}}
```

because $`m`$ is even. Thus the ratio is fixed exactly by the start and end copies, by exact cancellation in the rationals.

Recovery Section 4 now applies verbatim. The constructed paths have $`\gcd(S,R)=N^{o(1)}`$, every arrival residual is admissible, and the integer $`R`$ has magnitude $`N^{1+\xi+o(1)}`$. The fixed ratio leaves $`N^{o(1)}`$ possible $`R`$ and hence $`N^{o(1)}`$ arrival lists per endpoint. Opposite divisor bounds give at most $`N^{-1-\xi+o(1)}`$ total product weight per list even when all intermediate vertices vary, contradicting the lower bound over $`N^{1+o(1)}`$ possible endpoints.

Finally apply [the count at pairs](../freeze/counting.md) without change. Its inputs are preparation, the six recoveries, two bounded pair positions and the polynomial size of the scalar labels. It uses no lower bound on pair heights. This proves the lemma.

## 3. Bounded equations in hit scores

Take a list $`V`$ of at most $`N`$ distinct positive speeds bounded by $`N^C`$ for a fixed $`C`$. Use the [retained and mixed hit scores](../dense-equations/proof.md#1-retention-and-the-raw-surplus) at radius $`1/N`$, with each participating label retained on at least a fixed positive fraction of its numerators. Suppress mixed hits with discarded numerator gcd above $`K_*=\lceil\exp((\log\log N)^3)\rceil`$.

Allow arbitrary measurable restrictions of these scores to hits satisfying

```math
\sum_i a_i v_i=\sum_i a_i m_i=0,\qquad
0\ne a_1a_2a_3,\qquad h=\|a\|_\infty=N^{o(1)},
```

where $`m_i`$ denotes the integer nearest to $`tv_i`$ and there is one chosen primitive relation per ordered triple. Assume the local property (1) for every anchor role. Suppose also that for a fixed $`0<\delta<1`$ each participating pair satisfies

```math
H(v_i,v_j)=\max(v_i,v_j)/\gcd(v_i,v_j)\ge N Q,\qquad
Q=\exp((\log N)^\delta). \tag{2}
```

**Consequence.** If the total integrated score is bounded below by a positive constant, then along a subsequence one fixed primitive equation has $`\gg N^2`$ distinct ordered solutions among the participating triples. In fact for every $`b_N\to\infty`$ the integrated score on $`h>b_N`$ tends to zero.

Split the scores by the four retention patterns. By the [pair load argument](../dense-equations/proof.md#2-the-scores-left-after-removing-large-coefficients) every pointwise pair load is $`O(K_*)`$, with absolute bounds at two pairs in each pattern. For one discarded hit the sum, over possible discarded centers, of the maximum score at that center is bounded absolutely at the pair of retained hits. A restriction of scores preserves each of these bounds.

Normalize by a sufficiently small fixed factor and let $`w`$ be $`N^2`$ times the integrated normalized score. The section estimate in §4 gives $`w\le1/h`$ since the area of a central section of the cube is bounded. The constant pointwise bounds give constant integrated pair bounds in this normalization by the distinct-center probability estimate $`4/N^2`$. For the opposite divisor conditions, write $`n=(v_i)_i/\gcd(v_1,v_2,v_3)`$. The cross product $`n\times m`$ is a nonzero integral multiple of $`a`$ by the two equations and the distinct centers. Thus at $`x,y`$ the displacement

```math
(x m_y-y m_x)/\gcd(x,y)
```

is a nonzero multiple of $`a_z'=a_z/u_z`$. At this pair put $`R=H(x,y)/N`$. Each signed displacement has probability at most $`2/(N^2 R)`$, by counting the $`\gcd(x,y)`$ lifts and using the interval length. At most $`4R/b`$ signed nonzero multiples of $`b`$ are possible since the displacement has magnitude at most $`2R`$. With the pair load this gives the required $`O(K_*/b)`$ bound for each opposite divisor $`b`$.

Apply §1 in the range $`\log h\ge(\log Q)^{1/2000}`$, taking $`\epsilon=\delta/2000`$. For $`\log h\le(\log Q)^{1/2000}`$ and $`h>b_N`$ apply the [three retained](../rescaled-triples/README.md#1-statement) and [one discarded](../mixed-triples/README.md#1-result) estimates with the following scale adjustment. We detail it because those statements use a fixed power saving in (2).

* In both arguments use $`H_*=\exp((\log Q)^{1/2000})`$. The [class selection](../rescaled-triples/classes.md) and its [mixed version](../mixed-triples/classes.md) use $`h\le H_*`$ for the group moves and the count of slopes. The resulting scale $`T\le20\log H_*`$ still satisfies $`N\ge\exp(T^{1000})`$ for large $`T`$. Keep $`N`$ unchanged in the label counts and weight normalization.
* In [pair congruences](../rescaled-triples/congruences.md#1-residues-of-the-numerators) the total variation error is $`O(q/Q)`$ for moduli $`q\le Q^{1/2}`$. The fixed-slope and vector tests use moduli through $`H_*`$. The window estimate has both the modulus and the number of terms bounded by $`\exp(O((\log H_*)^2))=Q^{o(1)}`$ after the indicated prime power truncation. In [the count at one center](../mixed-triples/centers.md#3-reaching-a-retained-numerator-by-removing-primes) the competitor cutoff called $`Q`$ there is at most $`H_*^3`$. The moduli and number of terms are at most $`\exp(O((\log H_*)^3))=Q^{o(1)}`$. All summed residue errors are thus $`Q^{-1+o(1)}`$, negligible for the indicated tests.
* In [the prime support count](../rescaled-triples/factors.md#1-prime-supports) and [its mixed version](../mixed-triples/factors.md#1-initial-estimates-with-two-pairs), proportional represented vectors would give a pair of height at most $`N\exp(O(T^{30}))`$. Indeed their first coordinates are at most $`(N/m)\exp(T^{30})`$ and the other factors in each term of the ratio are bounded by $`m\exp(7T^{1.1}+T^{14})`$. This contradicts (2). The coordinate, entropy and regrouping bounds use the same size inequalities as before. These are the only uses of the fixed power in the height hypothesis.

This proves negligibility in both ranges. If each fixed cutoff contributed $`o(1)`$ score, a sufficiently slowly growing cutoff would do so too, a contradiction. Pass to a subsequence and one fixed equation carrying a positive share of the score. Since $`w\le1`$ it has the asserted number of solutions.

## 4. Section estimate

For an arbitrary positive integer speed triple $`v`$ and a primitive relation $`a`$ with nonzero entries, put

```math
T=\frac{\max_i v_i}{N\gcd(v_1,v_2,v_3)},\qquad
J(a)=\frac{\operatorname{area}([-1,1]^3\cap a^\perp)}{|a|}.
```

Here $`|\cdot|`$ denotes Euclidean length. At radius $`\mu/N`$, $`0<\mu\le1`$, let $`P`$ be the probability of three hits at distinct centers with $`a\cdot m=0`$. Then

```math
\mu^2 J(a)-4\mu/T\le N^2 P\le \mu^2 J(a). \tag{3}
```

Write $`u=v/\max_i v_i`$ and $`n=v/\gcd(v_1,v_2,v_3)`$. The possible determinants $`n\times m`$ at these hits are nonzero integral multiples $`k a`$. Each determines a class of $`m`$ modulo $`n`$, since $`n`$ is primitive and $`m=(k a)\times z`$ works for any integer $`z`$ with $`n\cdot z=1`$. This gives $`\gcd(v_1,v_2,v_3)`$ classes modulo $`v`$. For each class, summing the corresponding interval lengths on one period amounts to integrating along the whole real line. The error $`N(tv-m)`$ moves along the line below at parameter speed $`N\max_i v_i`$. Hence

```math
N^2P=T^{-1}\sum_{k\ne0}F(k/T),\qquad
F(t)=\int_{\mathbb R}\mathbf1_{[-\mu,\mu]^3}
  \left(t\,\frac{u\times a}{|u|^2}+s u\right)\,ds.
```

Distinct centers are automatic at $`k\ne0`$ since no entry of $`a`$ is zero. The slice length $`F`$ is even and nonincreasing for $`t\ge0`$ by convexity and symmetry. Its maximum is $`2\mu`$. Comparing rectangles on each half-line bounds the sum with mesh $`1/T`$ between $`\int F-4\mu/T`$ and $`\int F`$. The area Jacobian in the plane $`a^\perp`$ is $`|a|`$, so $`\int F=\mu^2 J(a)`$. This proves (3).
