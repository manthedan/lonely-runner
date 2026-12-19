# Extracting a rectangle by sampling divisibility tests

[Main results and proof index](README.md)

## 1. The objective

Use the [score convention](README.md#1-the-interval-estimate), requiring the elections, distinct centers, $`0\le S\le1`$ and the fixed completion cap. No energy or other count hypothesis is needed here. Take arbitrary positive integers in the three roles. Write

```math
\mu(x,y,z)=\mathbb E S(x,y,z;t),\qquad
\pi(x,y,z)=8r_x r_y r_z/N^3.
```

A rectangle is the product of three sublists. On restrictions of the scores to arbitrary label triples all pair projections of $`\mu`$ have atoms $`O(1/N^2)`$ by the cap and distinct-center bound.

Let $`G=\gcd(x,y,z)`$, $`D=\max(x,y,z)/G`$ and

```math
u_x=\gcd(y,z)/G
```

with cyclic notation. We claim the following statement.

**Lemma.** Suppose for fixed $`C,\epsilon>0`$ a submeasure $`\nu\le\mu`$ of mass bounded below by a positive constant is supported on triples with $`D\le N^C`$ and $`u_x>N^\epsilon`$. Then there is a rectangle $`R`$ with

```math
\nu(R)\gg1,\qquad \mu(R)\le\pi(R)+o(1). \tag{1}
```

In particular (1) charges the product for the whole rectangle, including every other scored triple it contains. We will use the [disjoint occurrence estimate](projected.md). There will be a choice of $`Q`$ at which the reduced denominators of $`v/Q`$ are pairwise coprime except on a negligible set of pairs. Additional tests will force concentration in the first role while preserving that coprimality.

## 2. A reference speed

We may take $`C\ge1`$. Prune labels of current incident $`\nu`$-mass below $`c/N`$, iterating until stable. For sufficiently small fixed $`c`$ the discarded mass is less than half the original mass since there are $`O(N)`$ labels. As in the [anchoring argument](anchored.md#1-a-common-denominator-on-a-full-exponent-family), choose a surviving label $`T`$ in the first role. It has $`\gg N`$ neighbors in the second, by the pair bound. Keep all triples through these neighbors, still with mass $`\gg1`$. Restrict the three lists to their participating labels. Each label $`v`$ now has

```math
v/T=A_v/B_v,\qquad (A_v,B_v)=1,\quad
A_v,B_v\le N^{2C},
```

since ratios at graph distance one have reduced height at most $`N^C`$ and every participating label is within distance two. Use $`\nu`$ restricted to the kept triples in what follows. The measure $`\mu`$ will still count **all** scored triples in any rectangle found inside these lists.

Call a prime exceptional if it divides $`A_v B_v`$ at least $`N/(\log N)^2`$ times across the lists, counting labels. Write $`\mathcal P`$ for these primes. We have $`|\mathcal P|=O((\log N)^3)`$. Outside $`\mathcal P`$ there are only $`o(N^2)`$ pairs from any two roles sharing any prime of their products $`A_vB_v`$. Indeed each first label has $`O(\log N)`$ primes and they allow at most $`N/(\log N)^2`$ partners each. These pairs cost $`o(1)`$ of $`\mu`$ in total.

Put $`\sigma_v(p)=\nu_p(v)-\nu_p(T)`$, where $`\nu_p`$ denotes the prime exponent, and for exceptional primes put

```math
k_p=\max_v \nu_p(B_v),\qquad
Q_0=T/\prod_{p\in\mathcal P}p^{k_p}.
```

This is a positive integer since $`B_v\mid T`$. Let $`a_v/b_v`$ be $`v/Q_0`$ in lowest terms.
 The denominator $`b_v`$ is the part of $`B_v`$ outside $`\mathcal P`$, and $`\log a_v=O((\log N)^4)`$. Consequently we can always discard the triples with noncoprime denominator pairs on these lists at total cost $`o(1)`$. This persists for $`Q`$ obtained from $`Q_0`$ by increasing any exceptional prime exponents, provided the **second and third** sublists in our rectangle satisfy all the extra divisibility tests at these primes. Only first-role denominators can then acquire exceptional prime factors.

## 3. Three types of private powers

Each $`u_x`$ has log weight at $`p`$ equal to

```math
\big(\min(\sigma_y(p),\sigma_z(p))-\sigma_x(p)\big)_+
  \log p.
```

At any prime we can count this one digit at a time, a digit being an integer $`j`$ with

```math
\sigma_x(p)<j\le\min(\sigma_y(p),\sigma_z(p)). \tag{2}
```

Its weight is $`\log p`$. Off the exceptional primes, after discarding the negligible pairs, all this weight comes from $`B_x`$ and totals $`\log b_x`$. If this exceeds $`(\epsilon/3)\log N`$ on mass bounded below, use the rectangle given by these large $`b_x`$ in the first role and both other lists unchanged. Use $`Q_0`$ and apply [the concentration criterion (2)](projected.md#2-two-sufficient-conditions-for-concentration) to get (1). Here and below any discarded exceptional pairs are restored at cost $`o(1)`$ in $`\mu`$.

It remains to handle two kinds of digits at exceptional primes. Either the positive digits $`j\ge1`$ or the nonpositive digits $`j\le0`$ in (2) have total weight at least $`(\epsilon/3)\log N`$ on mass bounded below. We may choose the cases separately at each $`N`$, by taking the largest of the three masses.

## 4. Frequent digits

Fix $`\kappa>0`$ small compared with the mass and width constants. A positive digit $`j`$ at $`p`$ is frequent if $`p^j`$ divides at least $`\kappa N`$ of the $`A_v`$. A nonpositive digit $`j=1-i`$ with $`i\ge1`$ is frequent if $`p^i`$ divides at least $`\kappa N`$ of the $`B_v`$. The total weight of all frequent digits is $`O_{C}(\kappa^{-1}\log N)`$, allowing also dependence on the fixed list-size bound. Call the remaining digits rare. For any two roles the expected log weight of the rare powers shared by their numerators $`A_v`$, integrated in $`\mu`$, is $`O(\kappa\log N)`$, and likewise for their denominators $`B_v`$. Indeed, sum at each first label, using the weight bound $`2C\log N`$ there and fewer than $`\kappa N`$ partners for each such power. Apply the pair atom bound. Thus we can require all these shared weights to be at most $`(\epsilon/100)\log N`$, losing arbitrarily little mass by making $`\kappa`$ small. In particular the positive case of §3 must give at least $`(\epsilon/4)\log N`$ weight from frequent digits, since positive private digits correspond to powers shared by $`A_y,A_z`$.

Whenever the frequent digits of (2) carry at least $`(\epsilon/10)\log N`$ on a mass bounded below, we obtain (1) using a single such digit. First keep only those with $`p^{j-\sigma_x(p)}>\sqrt{\log N}`$. This loses $`o(\log N)`$ weight per triple, since there are at most $`\sqrt{\log N}`$ relevant primes for this loss and at most $`\frac12\log\log N`$ log weight lost at each. By averaging with the digit weights, a particular exceptional $`p`$ and $`j`$ have these conditions on a mass bounded below. Use (2) with this extra condition as the rectangle.
 Raise the $`p`$-exponent of $`Q_0`$ to $`\nu_p(T)+j`$. This is an increase since $`j>\sigma_x(p)\ge-k_p`$. Only first-role labels can acquire the extra denominator factor, and their new denominators all contain a common power of $`p`$ above $`\sqrt{\log N}`$. The [first concentration criterion](projected.md#2-two-sufficient-conditions-for-concentration) gives (1).

## 5. Rare negative valuations

We are left with mass bounded below on which the rare nonpositive digits in (2) have weight at least $`(\epsilon/5)\log N`$. At each exceptional prime let $`f_p`$ be the largest $`i\ge1`$ with the digit $`1-i`$ frequent, using zero if there is none. Use

```math
l_v(p)=(\nu_p(B_v)-f_p)_+,\qquad w(p)=\max(l_y(p),l_z(p)).
```

Thus the private weight of interest is

```math
\sum_{p\in\mathcal P}(l_x(p)-w(p))_+\log p.
```

The contribution where $`l_x(p)\le2w(p)`$ is at most the sum of the two rare shared weights at $`x,y`$ and $`x,z`$, hence at most $`(\epsilon/50)\log N`$. It follows that

```math
\sum_{p\in\mathcal P:\ l_x(p)>2w(p)} l_x(p)\log p
  \ge (\epsilon/6)\log N. \tag{3}
```

Independently select each test $`(p,i)`$ with $`p\in\mathcal P`$ and $`1\le i\le k_p-f_p`$ with probability $`1-p^{-1/\log N}`$. For every selection form a rectangle by the following rule.

* Each label $`v`$ in the second and third roles must have $`l_v(p)<i`$ for every selected test.
* The first role must have $`l_x(p)-i+1\ge i/3`$ for at least one selected test.

For a fixed triple satisfying (3), the probability that both other labels qualify is

```math
\prod_{p\in\mathcal P}p^{-w(p)/\log N}\ge e^{-4C}.
```

Independently, $`x`$ can qualify through tests with $`w(p)<i\le 3l_x(p)/4+3/4`$ at primes in (3). There are at least $`l_x(p)/4`$ such integer values at each of those primes, all at most $`l_x(p)`$ and hence available. The probability of at least one such selection is at least $`1-e^{-\epsilon/24}`$. Thus the expected rectangle mass is bounded below.

At every prime with a selected test use the strongest of them, raising the exponent of $`Q_0`$ to the maximum selected value of $`\nu_p(T)+1-f_p-i`$. This is an increase by the range of $`i`$, and $`y,z`$ meet every new condition. For $`x`$ to qualify at $`(p,i)`$ its new denominator must be divisible by $`p^{\lceil i/3\rceil}`$. The probability that a uniform residue is divisible by any of these denominators is therefore bounded by

```math
\sum_{(p,i)\ {\mathrm{selected}}}p^{-\lceil i/3\rceil}.
```

Its expectation over selections is at most

```math
\frac{3}{\log N}\sum_{p\in\mathcal P}\frac{\log p}{p-1}=o(1).
```

Indeed sum first through $`(\log N)^6`$ by the elementary prime sum bound, then use $`|\mathcal P|=O((\log N)^3)`$. The rectangle mass is bounded above, so we can realize a choice with mass bounded below and the displayed divisibility bound tending to zero. Apply the [first concentration criterion](projected.md#2-two-sufficient-conditions-for-concentration) again to obtain (1). This completes the proof.
