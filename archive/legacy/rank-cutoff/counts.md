# Group counts and triples

[Main results and proof index](README.md)

Use the [classes of the main proof](README.md#2-reduction-and-progression-classes). At uniform time $`\theta`$ let $`T`$ count the winning intervals of the selected classes. Let $`X`$ count those of all other classes together with the sparse winners from $`W`$. Elections remain separate in each class and in $`W`$. Use the same letters for counts in a joint limiting law. Write $`t,m=M-t`$ for the means of $`T,X`$. Write $`X_0`$ for the sparse count.

## 1. Two times

Use the shifts in the [two-displacement argument](../coupled-mass/shift.md#2-two-shifts). For each required $`0<s<1`$ choose $`0<h_s\le2/N`$ such that

```math
\sum_{v\in V} \alpha_v \min(vh_s,2/N)=s,
```

where $`\alpha_v`$ is the fraction of centers won at speed $`v`$ inside its own list. Such a shift exists for all sufficiently large $`N`$ since $`M\ge3/2`$. For each $`s`$ the quantities $`Nvh_s`$ are tight for the empirical measures giving mass $`1/N`$ per label. Indeed the cited proof only needs the minimality of the prefix, the pair bound and the fact that every global winner wins in its own list. A fast tail beyond a large gap would have global winning mass at most $`s<1`$ and the averaging lemma there would make the slow prefix almost covering.

Count the same winning intervals at $`\theta`$ and $`\theta+h_s`$, recording those that cover both points, just the first and just the second. Call these numbers $`A,B,C`$ for the group of $`X`$, and $`D,E,F`$ for the group of $`T`$. The two endpoint pairs

```math
(A+B,D+E),\qquad (A+C,D+F)
```

have the same law as $`(X,T)`$. In the limit both endpoint totals are positive almost surely, by almost coverage and the elections.

**Claim.** Passing to a joint limit, the six means are

```math
(m-p,p,p,t-u,u,u),\qquad p=s-u,\qquad
0\le u\le\min(s,t).
```

For every product of falling factorials of the six counts of total degree at most two, its expectation is the corresponding product of powers of their means. This holds also in degree three when both groups occur.

## 2. Moment proof

First work with a fixed cutoff $`Nvh_s\le R`$ and a fixed finite collection of structural parts. Elect afresh after restriction. Use the presentations in the main proof, dropping layers of limiting density zero. Use uniform time modulo $`N!`$ for lattice observations, which does not change the count laws. In each list the three tests are the intersection and the two differences of the intervals

```math
[-1,1],\qquad [-1,1]-Nvh_s
```

for $`N(v\theta-n)`$. These tests are disjoint and uniformly bounded. A given label cannot supply two distinct hits in this bounded window for large $`N`$.

The moment statement holds in the limiting law of these restricted counts, with their own means. In degree three it holds whenever at least two lists occur, where each class and the sparse list are regarded as separate lists.

* For the structural lists, an extended column in a presentation is $`(Bj,N(v\theta-n),k)`$. Distinct winners in one class give independent pairs of columns. Indeed proportionality gives proportional original indices including the numerator, hence the same rational center. This exclusion passes to the limiting law since the indices in a local frame are discrete. A triple meeting more than one class uses at most two positions in each. It is therefore independent within each class. The [product intensity for marked triples](../three-marks/moments.md#3-arbitrary-index-tests) applies. With $`b'`$ positions and layer rank $`s'`$ in a class it requires $`b'-s'\le d`$, automatic here since in dimension one all layers used are nonzero.
  The [election argument](../three-marks/moments.md#4-elections) works with each class's own election. With bounded denominators the exclusions are just index and residue tests. On exhausting compact charts the ratio bound can be removed in each class, using the integrable unmarked independent triple intensity.
* The [sparse selection theorems](../level-pairs/README.md#1-statements) apply with one or two sparse factors. For two structural factors subtract a diagonal if the same count occurs twice, using the corresponding single-count identity. To use a single structural election in these formulas, note that any coincidence between different classes in the bounding error window has vanishing probability. On compact charts the finitely many possible pairs are in different ordinary factors, with continuous product position intensity. Equality of centers would require the two real errors to be in the ratio of the corresponding speeds. Normalizing both affine speed functions by a common maximum of their coefficients makes this a null condition, as in the [distinct-center calculation](../pair-incidence/positions.md#1-uniform-integrability) for independent positions. Thus for the restricted counts the limiting law is unchanged by joining the structural elections.
* The second factorial moments, including cross terms, follow as in [the six-count calculation](../coupled-mass/shift.md#3-the-six-counts). The high pairs have summable mesh error tending to zero. The exceptional pairs at distinct centers cost $`O_R(N^{-2})`$ each. The centered limiting identities in [the two-list theorem](../level-pairs/README.md#2-the-centered-counts-and-growing-unions) give uniform integrability of the squares at both endpoints, using the same finite pair calculation for centered counts. For this second moment calculation use the joined structural election throughout, which gives the same limiting law of counts by the preceding bullet. Each category is bounded by the sum of the two endpoint counts.

For the passage to the full lists choose increasing fixed cutoffs and finite parts so that the upper limiting proportion omitted is summable over these approximations. Take a joint extraction with all count laws and first moments. Before taking limits, the centered count in any one list with the separate election has bounded second moment by the elementary distinct-center bound. Its first moments therefore pass to the limiting law. For sums over all classes the same passage for first moments follows by the tail bound on means. The shift equation and stationarity give the displayed means in §1.

At either endpoint the approximating count in each group is bounded by the full count there. Indeed each center's longest interval can only grow under addition of labels. A change of any category requires a hit of an omitted label at one of the endpoints, with probability at most four times the omitted proportion. These facts pass to the joint laws on integer counts. Thus the approximations agree eventually almost surely with the full counts. The means converge as well by the same endpoint domination.

To justify the mixed moments put $`H=A+B+C`$, $`J=D+E+F`$ and use the corresponding sums in the approximations. Their second moments and the expectations of $`H^2J+HJ^2`$ are uniformly bounded by the identities just proved. Fatou gives finiteness in the full law. Since each approximating sum is bounded by twice its full counterpart by endpoint domination, dominated convergence proves the claim in §1.

## 3. A capped cubic

For an integer $`c\ge1`$ put

```math
B_c(n)=(n)_2\min(c,(n-2)_+),\qquad (n)_2=n(n-1).
```

Write $`u_0=m-m_0`$ for the remaining structural mean in $`X`$. Let $`r_L,r_H`$ be twice the sums of the $`\sigma_i`$ in the unselected classes with $`d_i\le127`$ and $`d_i\ge128`$, respectively. Then

```math
u_0\le r=r_L+r_H\le1-t,\qquad w_0\le 2-t-r.
```

Write $`z`$ for the largest remaining $`t_i`$ at $`d_i\le127`$, as in [the main proof](README.md#3-forcing-successive-shapes). We claim that

```math
\begin{aligned}
  \mathbb E B_c(X)&\le U-3(2-M)(1-t)r
    + c z r_L + e r_H^2,\\
  U&=(2-t)^3-6(m-1)(2-M),\qquad e=607/100000.
\end{aligned} \tag{3}
```

First use only a finite approximation of the unselected classes, **at one endpoint** with no speed cutoff. Keep the entire sparse list. The formulas in §2 for fixed parts apply to these centered counts. For this calculation use the actual limiting means of the approximation in each class, with fresh elections, writing them as $`t_i'`$ and the total mean including $`W`$ as $`m'`$. Write $`\sigma_i'`$ for the corresponding sizes divided by $`N`$ in the limit.

On an outcome with $`n\ge3`$ hits give each ordered triple of distinct hits weight $`\min(1,c/(n-2))`$. This counts the capped cubic exactly. We estimate the contributions in the limiting law.

* All triples within $`W`$ cost at most

```math
w_0^3-6(m_0-1)(w_0-m_0)
```

by [the sparse cubic bound](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound), letting the cap there increase to infinity as in [the structural mass estimate](../structured-mass/README.md#2-the-mass-bound).
* For the triples meeting distinct lists use the product values from §2 without their caps. In one class call a triple **exceptional** if the extended columns are dependent or if the layer rank is less than $`3-d_i`$. For the other triples in that class the independent intensity in [the election formula](../three-marks/moments.md#4-elections) sums to at most $`(t_i')^3`$. Indeed we include only the layer triples for which the dimension condition holds, and take the product on each such triple. All terms in this bullet together cost at most $`(m')^3-m_0^3`$ by the multinomial expansion.
* For the exceptional triples in a remaining class of rank at most 127, each ordered pair has total completion weight at most $`c`$. Thus the expectation costs at most $`c(t_i')^2`$ by the second factorial moment. For rank $`d\ge128`$ all exceptional triples are dependent, and all their pairs are independent. Use the [dependent triple bound for positive representations](../adelic-triples/dependent.md#1-statement). The expectation costs at most

```math
12 C_d(\sigma_i')^2,\qquad
C_d=200\,000(\sqrt3/2)^d\exp(26\cdot 2^{-d/4}),\qquad
3C_d<e.
```

The last comparison follows already at $`d=128`$ using $`\exp(x)\le1/(1-x)`$ for $`0\le x<1`$.

Now let the fixed parts exhaust the classes along approximations of summable omitted proportions. We have $`t_i'\le t_i\le2\sigma_i`$ by endpoint domination, $`m'\to m`$. Apply Fatou to the capped counts as in §2. The two exceptional sums are at most $`czr_L`$ and $`e r_H^2`$. This argument uses the rank tests only within fixed mergers. It needs no consistency of frame indices from one approximation to another.

It remains to bound the nonexceptional terms. Write $`a=w_0-m_0`$, $`b=2-M`$, so $`b-a\ge r-u_0\ge0`$. Put

```math
g(x,y)=(x+y)^3-x^3-6(x-1)y
  =y(3+3(x-1)^2+3xy+y^2).
```

Then the gap between $`U`$ and the sum of the first two bounds in the limit is

```math
\begin{aligned}
  g(m,b)-g(m_0,a)
  &\ge 3(b-a)+3b u_0(m+m_0-2+b)\\
  &\ge 3(r-u_0)+3b u_0(1-t)\ \ge\ 3b(1-t)r.
\end{aligned}
```

Here $`m_0>1`$, $`m+b=2-t`$ and $`b(1-t)\le1`$. This proves (3). The same proof permits replacing $`c z r_L`$ in (3) by the lower limit of the actual expected capped weight of the low-rank exceptional triples in the finite approximations, by taking a subsequence realizing that lower limit.
