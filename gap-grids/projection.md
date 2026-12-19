# A single outside count in the gaps of other grids

[Theorem](README.md) · [Conditional estimates](pairs.md)

## 1. A weight with two ways to separate

Observe finitely many marked linear grids of steps $`a`$ as in [the separation theorem](../grid-independence/separate.md#1-phases-and-observations). Allow arbitrary fixed principal levels and shifts of phase satisfying the separation condition there. Write $`L=L_N`$ for a positive integer, $`B=B_N\ge1`$. Suppose that for every step at least one of

```math
L/\gcd(L,a)\longrightarrow\infty,\qquad Na/B\longrightarrow\infty
\tag{1}
```

holds. Use a further weight $`\Omega_N(t)`$ with period $`1/L`$, bounded by one in absolute value and piecewise constant with $`O(NB)`$ boundaries per unit interval. In limiting laws the observations are independent of this weight. This includes the structured observations with coefficient frames in [the structured argument](../grid-companions/companions.md#2-structured-marks), and we may use a fixed finite vector of such weights including $`\Omega_N(pt)`$ at any fixed primes.

Indeed let $`m`$ be a fixed common integral period of the tests at the levels in use. Average their product over

```math
t\mapsto t+S,\qquad S=mj/L+\epsilon u/(NB),
```

where $`j`$ is uniform modulo $`L`$, $`u`$ independently uniform on $`[0,1]`$, and $`\epsilon\downarrow0`$ so slowly that $`\epsilon Na/B\to\infty`$ in the second case of (1) wherever needed. Every weight changes by $`o(1)`$ in $`L^1`$ by periodicity and the boundary bound. Products of continuous tests on the fixed vector have the same property.

The averaged product of grid tests converges in $`L^2`$ to the product of the individual means, allowing these means to depend on $`N`$. Expand the square using independent $`S,S'`$ as in [the projection proof](../grid-independence/core.md#1-the-projection). For fixed positive integers $`l`$, fixed $`K>0`$ and any phase $`\beta`$, the probability of

```math
N^2\|l a(S-S')+\beta\|\le K
```

is $`o(1)`$. In the first case of (1), condition on the real shifts and use the cyclic bound $`2K/N^2+lm\gcd(L,a)/L`$. In the second, condition on the discrete shifts and use the bounded triangular density of $`u-u'`$. The total length from the periods intersecting its support gives $`O(K/N^2+KB/(l\epsilon Na))`$. These estimates permit every comparison across the two copies, since at each fixed threshold only bounded reduced ratios have to be tested. Within a copy the common time shift cancels from each comparison. Thus the doubled separation condition holds in probability. The deterministic separation theorem and its [structured proof](../grid-independence/separate.md#2-the-structured-case) apply by the diagonal argument of the projection proof. This proves the squared norm assertion, hence the claimed independence.

## 2. An external first moment

Let $`Z`$ count winners in a sparse list of at most $`N`$ speeds, using the least-speed election in that list or any containing list. Test a single interval in $`N(vt-n)`$ per speed, in a fixed bounded range. Endpoints may depend on the speed. Let $`D`$ be a product of finitely many bounded hit or miss tests with horizontal marks and fixed principal levels on linear grids of length $`O(N)`$ with pairwise escaping reduced step ratios. This means $`\max(a,a')/\gcd(a,a')\to\infty`$ for distinct steps in the presentation. At each step one may use several masks and phases. Suppose (1) for these steps. Then

```math
\mathbb E[Z\Omega_N D]=\mathbb E[Z\Omega_N]\,\mathbb E D+o(1).
\tag{2}
```

Use [the external first moment](../grid-companions/external.md) with all linear grids designated and without offsets. Its outside condition holds. For fixed $`C`$ the speeds with $`v\le CNa`$ and $`a/\gcd(a,v)\le C`$ lie on a bounded union of grids of length $`O_C(N)`$, so by sparsity they have size $`o(N)`$.

Here are the details for the change to its weight hypothesis. That proof uses separation from the weight at the following points.

* For the [structured tests](../grid-companions/external.md#2-structured-observations), the unweighted old and finer level data, including coefficient frames, must have their joint law independently of the finite vector of dilated weights. This is §1 since the finer observations give the coarser ones. Thus the centered prime remainders have the same conditional fourth moment estimate. In the exceptional short-vector estimates the weight is discarded in absolute value.
* In [the residual calculation](../grid-companions/external.md#3-arbitrary-horizontal-marks) one integrates out the vector at fixed tuples of primes from the unweighted products of marked tests before using cancellation on an isolated rational line. This uses §1 at the finer levels for arbitrary marks. The remaining forest bounds discard the weights.
* For [shifted tests](../grid-companions/external.md#4-shifts-of-the-designated-grids) keep one representative of each phase class at each step, always including the zero class. The primed tests read the nonzero classes at phases divided by the prime, up to finite-level substitutions. After the finite prime exceptions of that argument the needed separations hold, and §1 applies at these phases as well.

The prime averaging identity itself permits an arbitrary bounded weight. This verifies (2) by the same proof, using only unweighted product laws in §1. In particular (2) makes no assumption that $`Z`$ is independent of $`\Omega_N`$.

## 3. Application to an enlarged grid

Use an enlarged grid of step $`d`$ and speed bound $`B`$ in [the preparation](README.md#2-preparing-the-lists). Take an event $`A`$ of period $`1/d`$ with $`O(NB)`$ boundary points. Take a further event $`F`$ given by a fixed Boolean combination of hits of the short list $`G`$ at finitely many displacements. Let $`Z`$ be as in §2 on a sublist of the sparse speeds outside this enlarged grid. Then

```math
\mathbb E[Z1_A1_F]=\mathbb E Z\,\Pr(A\cap F)+o(1).
\tag{3}
```

By a common translation this also holds if the single intervals defining $`Z`$ are measured at another time. The periods and boundary bounds of translated events are unchanged.

First approximate $`G`$ by finitely many fixed-length masks, in units of $`N`$. The probability error is arbitrarily small by the union bound, and the error with $`Z`$ is small by its bounded second moment. Pass to subsequences and combine any steps of bounded reduced ratio by taking their gcd. The quotients for each fixed merger are bounded. For every resulting step $`a`$, take further subsequences so that each of $`d/\gcd(d,a)`$ and $`Na/B`$ is bounded or tends to infinity.

Include the tests at the steps where both quantities are bounded in the weight $`\Omega_N`$, together with $`1_A`$. Expand Boolean combinations into products before doing this. The weight has period $`1/L`$ with $`L`$ the gcd of $`d`$ and all the included steps. Then $`d/L`$ is bounded. There are $`O(NB)`$ boundary points per unit interval since the included speeds are $`O(B)`$. All remaining steps satisfy (1). Remove their product $`D`$ by (2).

For the weight itself we have $`\mathbb E[Z\Omega_N]=\mathbb E Z\,\mathbb E\Omega_N+o(1)`$. Indeed for the outside speeds failing divisibility by $`d/\gcd(d,D_N^2)`$ we have $`L/\gcd(L,D_N)\nmid v`$ since $`d/L`$ divides $`D_N`$ eventually. Use [projection at this modulus](../projected-hits/cuts.md). The other outside speeds exceed $`B\log N`$. Apply [fast averaging](../overlap-grids/README.md#3-conditioning-in-one-direction) against the weight with its boundary bound. Both arguments allow the inherited masks. Finally $`\mathbb E[\Omega_N D]=\mathbb E\Omega_N\,\mathbb E D+o(1)`$ by §1, after the same reduction of equivalent phases. Restore all terms and let the approximation errors go to zero. This proves (3).
