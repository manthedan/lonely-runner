# A third-moment bound with a sparse input

[Main results and proof index](README.md)

Here and in the next chapters set

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\qquad
\beta=2.71397957871768\ldots
```

with the exact exponent of [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples). Write $`(n)_k=n(n-1)\cdots(n-k+1)`$.

## 1. An upper bound at three different centers

Let the three lists have $`O(N)`$ distinct positive integers in $`[1,N^C]`$ apiece for fixed $`C`$. Assume at least one list $`W`$ is sparse, in the sense that

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

Fix $`L>0`$ and put $`N'=L N`$. Use real $`N'`$ throughout the fast and gcd estimates, whose proofs only use it as a scaling parameter. Hits at a uniform time $`t`$ have $`|vt-n_v|\le1/N'`$ with $`n_v`$ integral. Within each list separately allow only the least label at each rational center $`n_v/v`$ modulo one. Further deletions of the allowed centers are permitted.

Suppose each triple of labels receives a measurable score in $`[0,1]`$ supported on three allowed hits at different centers. Assume at a fixed time the score over all completions of any pair is bounded by a constant. Require also that each positive score is at most

```math
\min(1,K_0/U(t)),
```

where $`U(t)`$ counts all distinct active centers in the union of the three lists before any deletions, and $`K_0`$ is fixed. Require that at least one pair in each positive triple has height at least $`N^{\beta-o(1)}`$, uniformly. There is no covering hypothesis.

**Proposition.** If the three list sizes are $`n_1,n_2,n_3`$, the sum of the expected scores is at most

```math
\frac{8 n_1 n_2 n_3}{(N')^3}+o(1). \tag{1}
```

In an application one may ignore $`o(N^2)`$ exceptional pairs in any two positions. Indeed a fixed pair hits at distinct centers with probability at most $`4/(N')^2`$, and the pointwise completion bound applies.

### Proof

We detail the use of [the reduction to paths](../long-paths/reduction.md). All upper bounds there that use a list size bound by $`N'`$ tolerate a fixed multiple. In pure counting theorems one can enlarge the size parameter by a fixed factor. For results about hit probabilities, if needed first divide lists into a bounded number of pieces of at most $`\lfloor N'\rfloor`$ labels, preserving the original score restrictions. All estimates below use fixed $`L,K_0`$ as $`N\to\infty`$.

As in the reduction, remove the [one-fast products](../triple-heights/fast.md) and then [the triples with different pair gcds](../triple-heights/gcd.md), first at any fixed positive exponent and then by a slowly decreasing choice. These estimates charge at most $`8/(N')^3`$ per removed triple plus an aggregate $`o(1)`$. The following checks explain why their upper scores apply with separate elections.

* The pair load bound is immediate from the assumed pointwise cap and distinct centers. In both projected and whole-cell majorants at most three labels are needed per active center, one least label in each list among the labels being tested there. Every allowed hit in that test is such a candidate since a smaller label in its own list would already have excluded it.
* The number of active centers used in a projected majorant or in the majorant on a whole cell is at most $`U(t)`$ for every corresponding time. Thus the bounds using the score $`\min(1,24/U)`$ there work with the corresponding fixed constant here. The second moment of $`U`$ is bounded by summing the raw first moments and the distinct-center pair bound. In the endpoint deletion of the one-fast argument an endpoint-neighborhood hit therefore contributes at most a constant times $`U(t)`$ after summing the other two labels, just as needed.
* The variance calculations for raw counts are unchanged. If the full lists differ by role, the slower or projected pair can be restricted to the prescribed roles inside its majorant. The raw remaining list is the list in the third role. All partitions and divisor counts still have the same exponents.

For the rest take a shortest relation per ordered triple, as in [the central score](../long-paths/reduction.md#2-the-central-score). With any fixed positive error tolerance the [Fourier upper bound](../short-relations/README.md#2-the-contribution-of-a-triple) above a sufficiently large fixed multiple of $`N'`$ charges at most $`8`$ plus that tolerance, in units of $`(N')^{-3}`$. For shorter relations the [slice estimate](../triple-heights/central.md#1-a-slice-estimate) charges all noncentral hits at most $`8/(N')^3`$ per triple with aggregate error $`o(1)`$. After the two initial deletions all three pair heights are at least $`N^{\beta-o(1)}`$. Indeed the triple height dominates the largest pair height, and its ratio to each pair height is subpolynomial by [the comparison (5)](../long-paths/reduction.md#2-the-central-score). Thus the shortest relations here are primitive with three nonzero coefficients.

It remains to show the central contribution is $`o(1)`$. Were it bounded below along a subsequence, [the weight and displacement bounds](../long-paths/reduction.md#3-weights-and-displacements) and [the polynomial coefficient deletion](../long-paths/reduction.md#4-removing-fixed-positive-powers-of-n) apply. Indeed all pair completion caps are absolute. The lower displacement cutoff may use the same $`K`$ as there with the absolute cap throughout. The weighted hypotheses of Compatible branches and the interval-divisor argument use only these caps, polynomial height and the stated pair condition. No division into patterns of retained and discarded hits is needed. We get weights of total $`\gg N^2`$ with $`h=N^{o(1)}`$, satisfying the opposite divisibility bounds for the normalized coefficients and the individual bound $`1/h`$ after rescaling by a fixed constant. Here $`h`$ denotes the height of the chosen relation.

Put $`M=\lfloor N'\rfloor`$ and, if necessary, split each list into boundedly many pieces of size at most $`M`$, leaving the weights unchanged. Above $`\log h=(\log M)^{1/2000}`$ the [path and counting theorem](../freeze/README.md) rules out such weight. In the smaller range the [three-pair estimate](../rescaled-triples/README.md) rules it out whenever the minimum height tends to infinity. Here we may enlarge the intervals to radius $`1/M`$ while preserving the scores, since this last step requires no cap in terms of $`U`$. Indeed the central scores are periodic, have all three pointwise caps and satisfy the individual bound in that theorem after multiplication of the scores by a fixed constant. For any fixed nonzero coefficients there are only $`o(N^2)`$ triples. To see this, the energy of the sum of two scaled lists, one of them sparse, is at most the geometric mean of their additive energies by counting differences. Another Cauchy inequality against the third list gives the claim. Thus bounded $`h`$ contribute negligibly as well, and the minimum in the remaining range can be made to diverge by a diagonal choice. This excludes a positive central contribution. The fixed Fourier error tolerance can now tend to zero. This proves (1).

## 2. Uniform integrability

Let $`W\subset [1,N^C]`$ have at most $`N`$ labels and be sparse. Throughout assume

```math
\#\{(v,w)\in W^2:H(v,w)< N^{\beta-\eta_N}\}=o(N^2)
  \qquad(\eta_N\downarrow0). \tag{2}
```

Write $`A_q`$ for the count of winning hits from $`W`$ at radius $`1/(qN)`$, with the winners elected internally or in a containing list. At each fixed real $`q>0`$ and integer $`k\ge1`$,

```math
\limsup_N \mathbb E (A_q)_2\min((A_q-2)_+,k)\le 8/q^3. \tag{3}
```

For an internal election use §1, with $`L=q`$, on each triple of winning hits with score $`\min(1,k/(A_q-2))`$ when $`A_q\ge3`$. In this case $`A_q`$ equals the number of distinct active centers of $`W`$. An external election can only decrease the left hand side. Thus

```math
\limsup_N \mathbb E\big[(A_q)_2\,1_{\{A_q>k+1\}}\big]
  \le 8/(kq^3). \tag{4}
```

In particular the factorial pairs are uniformly integrable in the limit. The [distinct-center pair calculation](../short-relations/moments.md#1-two-nearby-times) gives

```math
\mathbb E(A_q)_2=\frac{(\mathbb E A_1)^2}{q^2}+o(1).
\tag{5}
```

The same holds after restricting both labels to any sublist and preserving the original winning masks. Indeed the retention tests depend on the numerator gcd, and the narrowed overlaps at distinct centers have the same bounds for the variation and support as the original overlaps. The main term scales by $`q^{-2}`$. Condition (2) suffices for the large pair heights there.

## 3. An additional lattice window

Use a presentation from [Progressions, Bases](../progressions/bases.md#1-presentations). Thus $`B`$ is a $`d`$ by $`d`$ oriented basis matrix with determinant $`1/N`$ and columns tending to zero. Take $`d\ge1`$, a real linear functional $`a`$ with $`aB`$ integral and a fixed number $`r\ge0`$ of integral offsets in a column $`h`$. Let

```math
v_{j,k}=aBj+h^T k,\qquad
j\in\mathbb Z^d,\quad k\in\mathbb Z^r.
```

The least $`|(Bj,k)|`$ among nonzero $`(j,k)`$ with $`v_{j,k}=0`$ tends to infinity. Put

```math
\mathcal P_R=\{|v_{j,k}|: (j,k)\ne0,\ |Bj|,|k|\le R\}.
```

These labels are positive for large $`N`$ and each occurs for just two indices by sign. Require that for every fixed $`R>0`$ they are bounded by a fixed power of $`N`$. No heights of pairs in $`W\times\mathcal P_R`$ are required.

For $`R\ge1`$ fixed, set

```math
\mathcal B_{q,R}=\{\text{some }v\in\mathcal P_R\text{ has }\|vt\|\le R/(qN)\}.
```

We claim

```math
\limsup_N\mathbb E\big[(A_q)_2\,1_{\mathcal B_{q,R}}\big]
  \ll_{d,r,R} q^{-3} \qquad(q\ge R). \tag{6}
```

The [coincidence estimate](../progressions/coincidence.md) applies to $`\mathcal P_R`$, which is covered by boundedly many progressions of total volume $`O_{d,r,R}(N)`$ by the box observation at the end of that proof. Here the equivalence between sparsity and small intersection with bounded progressions follows from [Progressions, §1](../progressions/README.md#1-separating-the-speeds). Thus for fixed $`q,R`$ we can omit coincidences of a winning $`W`$ hit with such a witness at cost $`o(1)`$ in the expectation, by (4).

Enlarge the windows on $`W`$ to the radius $`R/(qN)`$, retaining the original winning masks there. Choose the least active witness in $`\mathcal P_R`$ if one exists. Count the two ordered winning labels in $`W`$ together with this witness when all three centers differ. Impose $`U(t)\le K_0`$ for the union of the two lists at the enlarged radius. This gives all the hypotheses of §1 with $`L=q/R`$. The required high pair comes from $`W`$ after ignoring the exceptions in (2). The witness is a least label at its own center among $`\mathcal P_R`$, and each pair has at most $`K_0`$ contributing completions. The right hand side of (1) is $`O_{d,r,R}(q^{-3})`$ since $`|\mathcal P_R|=O_{d,r,R}(N)`$. The loss from the cutoff tends to zero as $`K_0\to\infty`$ after $`N\to\infty`$, by the bounded mean of $`U`$ and (4) applied to the original count. This proves (6).
