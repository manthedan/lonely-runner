# Preparing the systems

[Main results and proof index](README.md)

## 1. Fixed exponents before the final limit

Suppose [Theorem 1](README.md#1-main-result) fails, taking one sequence for each of a succession of positive $`\eta`$ tending to zero. Use outer limits of exponents along those sequences. At the outset $`\limsup\beta\le1/3`$, $`\limsup k\le3`$ and $`t\to0`$. If infinitely many sequences have positive $`t`$, apply [Covers §3](covers.md#3-absorbing-a-small-positive-exponent) on each of these and take one diagonal sequence, with convergent exponents, $`t=0`$ and the fixed power assignment bound. Indeed take instances sufficiently late in each sequence to retain that bound and all subpower constants in the graph data, and now choose all pairs. This diagonal sequence, repeated, itself supplies counterexamples at arbitrarily small $`\eta`$.

We can therefore assume each sequence has $`t=0`$. For now work **within one sequence**, with its own fixed power assignment bound. Allow the harmless cuts $`\beta\le .34`$, $`k\le3.1`$, $`k+a\beta\le3+.34a`$ for $`a\ge1`$, as in [Path Repetitions §2](../path-repetitions/README.md#2-the-graph). Use all ordered pairs of distinct labels.

Delete rows as in [Lemma 3](energy.md#1-a-majorant-by-images). Prune also to retain $`\gtrsim K P`$ edges with all degrees on the two sides $`\asymp_*P`$. This is possible by the original count and degree upper bounds. Every bin retained satisfies the degree requirement of Lemma 3. We use a common enlargement $`B`$ as in [Rectangles](products.md) sufficient to include all the images of the chosen bin centers within the subpower slack specified below.

Use the [paired systems](../active-lifts/systems.md#1-the-vertices) with primes $`(r,p)`$ and edge labels $`q`$. We have a lifted row $`u`$ made from two original rows $`x,x_r`$, with

```math
p u=x+O(P^{o(1)}/X),\qquad
r u=x_r+O(P^{o(1)}/X) \tag{10}
```

on the circle. Their edges at $`r,p`$ lead to a common bin. At a label $`q`$ selected on both rows put the edge to the corresponding right vertex $`v`$, so that

```math
q u=v+O(P^{o(1)}/X)\bmod1,\qquad
p v,r v\in B.
```

An interval of length $`\lesssim1/T`$ contains subpower many left vertices per system. Use the same local bound on the right at resolution $`X`$. The initial supply of edges is $`\gtrsim KP^3`$, as in [Active Lifts, Dense §1](../active-lifts/dense.md#1-paired-edges-at-full-count).

## 2. Bounds on the fibers

For a right vertex $`v`$ put $`D(v)=\#\{l:l v\in B\}`$ with primes in the label range. We can require

```math
D(v),\quad N_p(pr v),\quad N_r(pr v)\ \lesssim P^\beta \tag{11}
```

at all retained right vertices, keeping $`\gtrsim KP^3`$ edges. We impose the same bounds throughout neighborhoods of radius $`P^{o(1)}/X`$ of a prescribed subpower enlargement.

For the first bound use [Path Sections, Right §§2–3](../path-sections/right.md#2-cells-with-many-labels). For all three bounds first take threshold $`P^{\beta+\epsilon}`$ with any fixed $`\epsilon>0`$. Recall that $`\lesssim KP^2`$ exceptional right vertices over all systems cannot carry $`\gtrsim KP^3`$ edges. Otherwise regularization there gives right degree exponent at least one and hence a strict first rank margin, contradicting the assignment bound. Thus it suffices to show this exceptional vertex estimate for the two fiber tests as well.

Use a larger neighborhood $`B^+`$ to bound the counts throughout each neighborhood being tested. Indeed when $`pr v`$ moves by $`\lesssim pr/X`$ the $`p`$ preimages move by $`\lesssim r/X\lesssim1/Y`$. Let $`f^+`$ be a sum of smooth bumps at this scale majorizing $`1_{B^+}`$, and write $`n_p(x)=\sum_{p w=x} f^+(w)`$. Thus $`\int n_p\lesssim P^\beta`$. By truncation and the divisor bound

```math
\sum_p\int |n_p-\textstyle\int n_p|^2
  =\sum_p p^2\sum_{j\ne0}|\widehat f^+(p j)|^2
  \lesssim P^2 K/Y.
```

For one exceptional vertex, intervals of length $`1/X`$ about it supply points $`v'`$ with $`p v',r v'\in B^+`$ and $`\max(n_p,n_r)(pr v')>P^{\beta+\epsilon}`$. In this comparison take $`B^+`$ large enough to allow the shift to any such $`v'`$ from the point of failure. At $`x=pr v'`$ the number of such preimages is at most $`n_p(x)n_r(x)`$ by coprimality. Under the large-value condition this product is at most four times the sum of the two squared deviations above. Integrating, summing and using the local bound at scale $`X`$, the total number of exceptional vertices is

```math
\lesssim X P^{-2}\, P\, P^2 K/Y=K P^2.
```

This proves the required deletion, taking $`\epsilon`$ to zero slowly within the sequence.

All subsequent uses of the neighborhoods come from fixing the original row and its digit modulo $`p`$ in (10). This determines $`u`$ within $`\lesssim1/T`$ and hence the right vertex at any given label within $`\lesssim1/X`$. Thus all slack needed here can be fixed from the original data, including the bin width and label ranges, before the deletions. No degree thresholds affect it.

## 3. A set of paths

Regularize the retained systems as in [Path Repetitions, Alternative §§1–2](../path-repetitions/alternative.md#1-parameters). Use common left count and right degree exponents $`s_0,\rho`$ in each retained system. At $`t=0`$ the left degree exponent $`j`$ equals one by (A1) and the fixed-label bound. The number of systems has exponent two, $`s_0=k`$, and

```math
J=1+\rho,\qquad \rho\ge1-\beta.
```

Indeed the total edge exponent is $`k+3`$ while each left count is $`\lesssim K`$. The lower bound for $`\rho`$ uses the total right count upper bound of (A1).

Use the four-step paths there with distinct labels. Each outer endpoint pair is ordered. Write $`G=2J-k`$, $`g=3+\beta-k`$.
After removing pairs with at least one thousandth of their distinct records on a single real linear plane there are still $`\asymp_*P^{2+k+2J}`$ paths, by the cited exclusion. At each remaining pair the records span, giving $`\lesssim P^g`$ records and paths by triangulation and record multiplicity. Thus $`G\le g`$, in particular $`\beta\ge1/3`$.

Use [the equivalence relation of Path Repetitions](../path-repetitions/README.md#2-the-graph), including the prime $`p`$, projected path and three digits. In each class call a possible $`r`$ a **tag**. The multiplicity per tag is subpower. Choose a dyadic band of class sizes $`\asymp_*P^d`$, where $`d`$ denotes the exponent of the number of tags, preserving the total path exponent. We can keep one path per tag there.

In the outer limit,

```math
\beta=1/3,\qquad J=5/3,\qquad G=g=10/3-k,\qquad
d>0. \tag{12}
```

Pass to convergent subsequences here and below. The numerical limits follow from the preceding comparisons. For the last assertion recall [the final projection in Path Repetitions](../path-repetitions/alternative.md#4-a-reduced-family-of-planes). On a diagonal sequence the chosen paths still number $`\gtrsim P^{2+2k+g}`$. We can restrict to pairs with $`\lesssim P^{4-k}`$ original paths at their projected endpoints. Indeed there are $`\lesssim KP^4`$ original paths by degrees, each endpoint pair has $`\lesssim P^2`$ indexed lifts and each lift has $`\lesssim P^g`$ paths. A sufficiently large subpower multiplier on $`P^{4-k}`$ thus suffices.

At some fixed original pair with this bound there are $`\gtrsim P^{2+g}`$ chosen paths. Each indexed lift used here gives a prime-index sublattice, with all its original records from before the choice of the band. If necessary first cut away the indexed pairs with too few records to have $`\gtrsim P^g`$ of them, by the upper bound on the number of pairs on the diagonal sequence. Thus every sublattice used at our fixed pair has the distinguished set required in [Path Repetitions, Theorem 1](../path-repetitions/README.md#1-a-lattice-consequence), with common list size $`\lesssim P^{4-k}`$ and common volume bound $`\lesssim P^{1+g}`$. There cannot be $`\gtrsim P^2`$ distinct sublattices. But within each sublattice there are $`\lesssim P^g`$ possible equivalence classes, by the argument at the end of the cited theorem's application. The endpoint digits are fixed and two coprime labels determine the middle lift. Hence $`d=0`$ in the limit is impossible. This proves (12) for the band selected **within** the sequences.
