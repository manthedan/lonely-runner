# Finite entropy of return processes and the remote past

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The marked return process of an integer speed list has a dilation symmetry involving both real time and congruences at finite primes. We show that a finite entropy assumption, together with the translation symmetry at **one** finite prime, forces an exact description of the remote past.

In particular the result applies to lists tight in bounded-rank progressions of volume $`O(N)`$, with arbitrary deterministic selections of speeds in the progressions. There is no regularity hypothesis on the way indices are selected. The conditional law of their returns, given the remote past, consists of independent marked Bernoulli choices at countably many possible times. Thus in this setting certain hits can be known from the past before any prescribed cutoff.

## 1. The process

Use the cluster model of [Return history §2](../return-history/README.md#2-two-inputs). Each point of $`X`$ has a real time $`s`$ and a cluster mark $`C`$, a nonempty multiset of roots $`(\ell,a)`$ with label $`\ell`$ and finite coordinate

```math
a\in\mathbb A_f=\bigcup_{d\ge1}d^{-1}\widehat{\mathbb Z},\qquad
\widehat{\mathbb Z}=\prod_{r\ \mathrm{prime}}\mathbb Z_r.
```

There is at most one point per real time. The label space is standard Borel with an increasing exhaustion $`L_n`$ of finite measure for a label measure $`\sigma`$. Root marks are locally finite in the sense of finite counts on $`L_n\times d^{-1}\widehat{\mathbb Z}`$. Denote by $`U_{n,d}`$ the set of clusters with at least one root in this window. Use Haar measure $`da`$ on $`\mathbb A_f`$ normalized by $`|\widehat{\mathbb Z}|=1`$.

Assume that the process is stationary under real shifts $`\theta_h`$ subtracting $`h`$ from point times, and invariant in law under positive rational dilations $`D_q`$ multiplying both real times and finite coordinates by $`q`$, leaving the labels fixed. Assume also

* the raw intensity, counting all roots with multiplicity, is bounded by $`ds\,\sigma(d\ell)\,da`$,
* the cluster intensity is $`\eta=ds\,\tau(dC)`$ and the ordered pair intensity at distinct times is exactly $`\eta^{\otimes2}`$.

The pair law is supplied in the arithmetic setting by [Cluster pairs, Theorem 2](../cluster-pairs/README.md#1-the-theorems).

Fix a prime $`p`$. Assume that the label includes $`u=u(\ell)\in\mathbb Z_p\setminus\{0\}`$ with the following properties.

1. All roots at the same time give the same value $`\lambda(C)=a_p/u\in\mathbb Q_p`$.
2. For every $`b\in\mathbb Q_p`$ the simultaneous change $`a_p\mapsto a_p+b u`$ on all roots preserves the law, with all other coordinates and the real times fixed.

In the arithmetic model the label $`u`$ is obtained by dividing speeds by a common power of $`p`$ before taking their $`p`$-adic limits.

## 2. The entropy theorem

Use Kolmogorov–Sinai entropy for the time-one shift. Only the following factor must have **finite** entropy for each $`n`$. Observe the point process restricted to roots with

```math
\ell\in L_n,\qquad \lambda(C)\in\mathbb Z_p,\qquad
a_r\in\mathbb Z_r\quad(r\ne p).
```

Keep full labels, finite coordinates, real times and multiplicities there, grouping by equal times and dropping empty clusters. In particular finiteness for the full ordinary projection $`a\in\widehat{\mathbb Z}`$ at each $`L_n`$ suffices. Neither a uniform bound in $`n`$ nor finite entropy of the entire process is required.

**Theorem A.** Under these assumptions the following three completed sigma fields agree modulo null sets.

* The remote real past is the intersection over $`n`$ of the histories at times below $`-n`$, with all marks.
* The spatial tail is the intersection of the observations outside increasing windows $`[-n,n]\times U_{n,n!}`$.
* The Pinsker factor is the largest time-one invariant sigma field of zero entropy.

Conditional on this field, the cluster process consists of independent marked Bernoulli choices at countably many times. Its conditional intensity $`\Theta`$ determines the law, is supported on these times and equals the natural predictable compensator. At time $`s`$ with mass $`b_s=\Theta(\{s\}\times\mathcal C)>0`$, place one point with probability $`b_s`$ and use mark distribution $`\Theta(\{s\},dC)/b_s`$.

In particular if an event in this field requires a hit in a deterministic window $`B`$ of finite intensity, there is on that event a time $`s`$ with

```math
\Theta(\{s\}\times B_s)=1.
```

Such a time can be selected from the observations before any prescribed real cutoff. This is an assertion about the limiting process.

## 3. The progression case

Let $`V_N`$ be sets of at most $`N`$ distinct positive integers and suppose

```math
\#\{(v,w)\in V_N^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \quad\text{for every fixed }J>0. \tag{A}
```

Use the limiting processes of [Return history §3](../return-history/README.md#3-a-limit-with-all-the-simultaneous-returns) at any scales $`B_N\ge1`$, with speed label $`x=v/B_N`$. Say the lists are tight in progressions if for every $`\epsilon>0`$ all but $`\epsilon N`$ speeds lie in a bounded union of bounded-rank generalized arithmetic progressions of volume $`O_\epsilon(N)`$, with all bounds independent of $`N`$.

**Theorem B.** If the lists are tight in progressions and satisfy (A), every such limiting process has all the conclusions of Theorem A. The same holds when including any fixed finite collection of finite-valued deterministic tags on the speeds.

The labels may have widely separated valuations at every prime. The proof analyzes individual progression layers, then combines the classes with separated valuations by an orthogonality argument. It does not assume finite entropy of the ordinary projection for a countable union.

These theorems identify a case where the spatial-tail law of [Disclosure](../forecast/disclosure.md) is determined by the remote real past and contains no diffuse Poisson component. They do not prove the corresponding conclusion for every low-energy remainder or rule out every almost cover.

## 4. Proof guide

* [Entropy and independence](independence.md) proves the consequence of equality in entropy subadditivity used here.
* [Finite-prime cells](cells.md) uses the two arithmetic symmetries to compute entropy exactly on $`p`$-adic balls. The additivity gives conditional independence for disjoint balls.
* [The covariance](defect.md) excludes alternative real times at the same value of the finite coordinate ratio. This yields independence in real time.
* [The two tails](tail.md) proves their equality with the zero entropy factor and excludes diffuse time components.
* [Progression layers](layers.md) checks the finite entropy hypothesis by coding arbitrary selections as binary choices over a lattice.
* [Separated valuations](separation.md) handles finitely many layers with differing normalizations, then passes to the countable family.

## 5. Checks

Run the following exact checks with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

These are checks of finite identities.
