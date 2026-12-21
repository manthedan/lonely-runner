# Simultaneous cancellation across the pair records

[Statement](README.md) · [The groups and deletions](choices.md)

## 1. A test on the colors alone

Fix $`B`$ from [the multiplicity bounds](choices.md#3-bounding-the-column-multiplicities). Let $`\delta>0`$ be fixed. For each possible $`S,c`$ and good group $`\mathcal D_{M,j}(S)`$, write $`K=K_{M,j}(S)`$ and form the following random variable for real numbers $`u,v`$:

```math
V=\sum_{n\in\mathcal D_{M,j}(S)}
(M/n)^2\,1_{\{u\in nI_1,\ v\in nI_2\}}
\sum_{i\in D_n(S,c)}\xi_i. \tag{12}
```

To estimate (12) we hold $`S,c,u,v`$ fixed as *test parameters*. We do not condition on a sparse pair having these data.

Given $`\mathcal Z`$, group the terms by their rational lines. By [the full layer result](../prime-colors/README.md#1-setting-and-theorem), these line sums are independent centered variables for each test. The sum on a line having $`b_i`$ occurrences has absolute value at most $`b_i`$, and

```math
\sum b_i^2\le 2B\sum b_i\le 2B^2 K.
```

Therefore

```math
\Pr(|V|>\delta K\mid\mathcal Z)
  \le 2\exp(-\delta^2 K/(4B^2)). \tag{13}
```

Indeed each centered variable bounded by $`b_i`$ has moment generating function at most $`\cosh(t b_i)\le\exp(t^2 b_i^2/2)`$ by convexity.

The number of tests has logarithm $`O_w(H e^H)`$. To verify this, there are at most $`2(1+w)H`$ primes in $`S`$, each of logarithm at most $`e^H`$, and one digit per prime costing at most the same logarithm. The choices of $`M,j`$ number $`O_w(H^2 e^H)`$. For each such choice, varying either real parameter changes the vector of interval indicators only at at most $`2K`$ endpoints and between successive endpoints. There are at most $`(4K+1)^2`$ combinations for the two, where $`K\le 2^{|S|}`$.

All the good groups have $`K\ge e^{2H}`$. It follows that except on an event $`E`$ of probability at most $`\exp(-e^{1.8 H})`$ for all sufficiently large $`H`$, we have $`|V|\le\delta K`$ simultaneously. In particular this holds at the actual records and errors of every sparse pair outside $`E`$.


## 2. Applying the estimates

In (8), after the deletions, the inner contribution from the good group $`\mathcal D_{M,j}(S)`$ equals $`c_H w^j V/M^2`$ for the pair data in question. Off $`E`$ its absolute value is bounded by

```math
\frac{c_H w^j}{M^2}\delta K\,1_{\{|X_1|,|X_2|\le CM\}}
\ \le\
4\delta\sum_{n\in\mathcal D_{M,j}(S)}
  \frac{c_H w^{\omega(n)}}{n^2}1_{\{|X_1|,|X_2|\le CM\}}.
```

After this bound we can drop the event restriction and use (9) with the enlarged windows and the constant test. Thus the total cost off $`E`$ is $`O(\delta)`$.

On $`E`$ the matrix of possible pair records can be arbitrary. Let $`X(n)`$ count *all* distinct centers in the original sparse list meeting the target window of scaled errors $`[-Cn,Cn]`$. Every tested pair at $`n`$ is counted by $`X(n)^2`$. We use

```math
\|X(n)\|_{5/2}\ll_C n.
```

Indeed at finite lists [the unequal radius bound](../ratio-root/unequal.md#1-statement) has raw mean $`\le2Cn`$. Above a sufficiently large constant times $`n`$, take the exponent parameter $`1/4`$ there and sum the second moment tails with an extra weight $`K^{1/2}`$ at dyadic $`K`$. This gives a $`5/2`$ moment $`O_C(n^{5/2})`$, also valid after taking limits. One can equivalently use the elected count in the enclosing window, dominated by this count.

Each retained column sum has modulus at most $`B`$, and $`n\le\exp(2(1+w)H e^H)`$ on the good groups. Thus the cost on $`E`$ is at most

```math
\sum_{n\le\exp(2(1+w)H e^H)}
  \frac{\pi_n}{n} B\,\mathbb E[1_E X(n)^2]
  \ll_C B\exp(2(1+w)H e^H)\Pr(E)^{1/5}=o(1).
```

Here $`\pi_n=0`$ outside the products in (4). Let $`H\to\infty`$, then $`B\to\infty`$ and $`\delta\downarrow0`$. This proves $`\Delta=0`$, a contradiction.

## 3. Completing the proof

For uniformly bounded horizontal weights use linearity and approximation by simple functions. For the three interval families split the labels by endpoints on a fixed mesh. The tested counts lie between the inner and outer approximations for nonnegative weights. The total difference in their single means is $`O(\text{mesh size})`$ by the raw bounds. All approximated products have (1) by the result just proved and summation over the fixed partitions. The limiting inequalities follow by joint extraction and passage to the limit in the counts with the original elections. This gives (1) by shrinking the mesh.

For the structural election on finitely many layers use [the passage to line winners](../step-separation/moments.md#3-structural-winners). For finitely many rational multiples, deciding a smaller available competitor with multiplier $`a/b`$ in lowest terms uses the horizontal selection and divisibility by $`b`$ of the candidate numerator. Inclusion-exclusion uses the permitted fixed divisibility. Independent structural columns do not coincide in center in the limiting law. The exhaustion is dominated by the ordinary unmarked enclosing windows times the distinct-center sparse pair, integrable by the conditional pair identity. Small sparse deletions are allowed by [the two-election estimate](../marked-annuli/README.md#2-proof), using [the height-free inputs](../prime-moving/height.md). In detail, a change of winner requires a deleted winner in an enclosing window, with conditional second moment $`O(\epsilon)`$ given the ordinary data for $`\epsilon N`$ deletions. Conditional Cauchy–Schwarz gives an $`O(\sqrt\epsilon)`$ change in the product of the two sparse counts there, and the common-center correction changes by at most the two enclosing changed counts. Multiply by the ordinary unmarked structural bounds and integrate.
