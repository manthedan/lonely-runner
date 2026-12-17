# A sequence with Poisson pair correlations and limsup gap 19/12

[Main results](README.md)

This construction addresses the upper bound in [Aistleitner, Blomer and Radziwiłł, Theorem 4 and §7.2](https://ems.press/content/serial-article-files/42560#page=5) and the question in [Altman and Chase, p. 2](https://arxiv.org/pdf/2210.17466#page=2). We follow the former authors in adding sparse clusters to a random base sequence. We choose binary words linked by shared labels and a cluster profile tailored to their pair deficit.

## Certificate lemma

Let $`q`$ be even, $`q/2\le a<q`$, $`B\ge 2q`$, all integers. Partition the
nonnegative half-line into sites $`[i/q,(i+1)/q)`$, and group them into
successive blocks of $`B`$ sites. Let

```math
P=\{a-q/2,\ldots,a-1\},\qquad
Q=\{q-1-i:0\le i<q,\ i\notin P\}.
```

Words $`w\in\{0,1\}^B`$ have coordinates numbered $`0,\ldots,B-1`$. Require
exactly one 1 in each of the first and last groups of $`q`$ coordinates,
and require successive 1s to have index difference less than $`q+a`$.
If those two endpoint 1s have positions $`i,j`$ within their respective
groups, with positions numbered from 0, set
$`L(w)=\mathbf1_{i\in P}`$ and $`R(w)=\mathbf1_{j\in Q}`$.

Let $`h`$ be a nonzero vector of $`B`$ nonnegative integers, extended by
zeros, and put $`A_k=\sum_{i=0}^{B-1}h_i h_{i+k}`$ for $`k\ge0`$. For
$`0\le k<B`$ put

```math
V_k=k+\sum_{\substack{0\le i,j<q\\q+j-i=k}}
  \left(2\mathbf1_{\mathbf1_{i\in Q}=\mathbf1_{j\in P}}-1\right).
```

Suppose a finite family of words has nonnegative weights $`x(w)`$
satisfying the following equations.

* For each $`(s,t)\in\{0,1\}^2`$, the total weight of words with
   $`L=s,\ R=t`$ is $`q^2/4`$.
* For each fixed left label $`s`$, the weighted sum of each coordinate
   outside the first group of $`q`$ is $`q/2`$. Within that group the sum
   at position $`i`$ is $`q\mathbf1_{\mathbf1_{i\in P}=s}`$.
   For each fixed right label $`t`$, the weighted sum of each coordinate
   outside the last group of $`q`$ is $`q/2`$. Within that group the sum
   at position $`j`$ is $`q\mathbf1_{\mathbf1_{j\in Q}=t}`$.
* For $`1\le k<B`$,

```math
U_k:=\sum_w x(w)\sum_{i=0}^{B-1-k}w_i w_{i+k}
  =B-V_k-B A_k/A_0.
```

Setting $`U_0=0`$ makes this identity valid also at zero.

**Conclusion.** There is a strictly increasing positive sequence
$`(\lambda_n)`$ with $`\lambda_n/n\to1`$, with

```math
\lim_{N\to\infty}\frac1N
\#\{1\le i\ne j\le N:\lambda_j-\lambda_i\in I\}=|I|
```

for every bounded interval $`I`$, and with
$`\limsup_n(\lambda_{n+1}-\lambda_n)=(q+a)/q`$.

## Proof

Take independent fair bits $`S_0,S_1,\ldots`$. Conditional on all these
bits, choose words independently over blocks. Block $`m`$ uses the words
with labels $`(S_m,S_{m+1})`$, assigning probability $`4x(w)/q^2`$ to each
eligible word. Each word has unconditional probability $`x(w)/q^2`$.
Insert one independent uniform point in every site marked 1. All jitters
are independent of all words.

For the last mark of one block and the first mark of the next, write
$`i,j`$ for their positions in the two facing groups of $`q`$. If their
shared label is 1 then $`i\in Q,\ j\in P`$, so $`j-i\le a-1`$. If it is
0 then $`i\notin Q`$, so $`i\ge q-a`$, giving $`j-i\le a-1`$ again.
The offset $`q+j-i`$ is at most $`q+a-1`$. Together with the within-word
gap bound this makes every consecutive point gap less than $`(q+a)/q`$.

Each site is occupied with probability $`1/q`$. Adjacent blocks are
independent given their shared bit. The coordinate equations imply that
outside the facing endpoint groups the conditional occupation probabilities
remain $`1/q`$. Within each facing group the $`q/2`$ eligible positions
have probability $`2/q`$ each. Hence joint occupation across the boundary
has probability $`1/q^2`$ except for pairs within the two facing groups.
There it has probability $`2/q^2`$ if
$`\mathbf1_{i\in Q}=\mathbf1_{j\in P}`$, and zero otherwise. Nonadjacent
blocks are independent.

For $`1\le k<B`$, the expected number of occupied pairs at offset $`k`$
from a given block into the next is $`V_k/q^2`$. Indeed there are $`k`$
possible pairs, and the sum in $`V_k`$ adjusts the contribution of the
facing groups. The expected number within a block is $`U_k/q^2`$. Dividing
by the physical block length $`B/q`$, the expected number of distinct
base pairs per unit length at offset $`k`$ is

```math
c_k=\frac{U_k+V_k}{qB}=\frac1q-\frac{A_k}{q A_0}.
```

At zero this also gives the correct value $`c_0=0`$. For $`k\ge B`$ each
choice of first site has joint occupation probability $`1/q^2`$ with
its translate, giving $`c_k=1/q`$, still as in the formula. Set
$`c_{-k}=c_k`$.

The expected block count is $`B/q`$. Separately on even and odd blocks the
counts are independent and identically distributed. The strong law gives
$`X+o(X)`$ base points in $`[0,X]`$ almost surely. Put
$`\phi(y)=q(1-q|y|)_+`$, the density of the difference of two independent
uniforms in $`(0,1/q)`$. The limiting ordered-pair count per unit length
for a bounded interval $`I`$ with rational endpoints is almost surely

```math
\sum_{k\in\mathbb Z}c_k\int_I\phi(y-k/q)\,dy.
```

Only finitely many site offsets enter. The counts anchored in each block
are bounded, identically distributed away from the left endpoint, and
depend on disjoint randomness once separated by sufficiently many
blocks. Applying the independent strong law in sufficiently widely spaced
residue classes gives the limit. Boundary errors are $`O_I(1)`$.
Intersect these events over the countably many rational-endpoint intervals.

For each positive integer $`m`$ put

```math
L_m=\left\lfloor\sqrt{2m/(qA_0)}\right\rfloor.
```

In each site $`m^2+[i/q,(i+1)/q)`$, $`0\le i<B`$, add $`h_i L_m`$
points at the midpoints of that many equal subdivisions, skipping zero
counts. Omit finitely many initial clusters if necessary to ensure
disjoint supports. Almost surely the points are distinct. The number
inserted up to $`X`$ is $`O(X^{3/4})`$, and the pairs they form with base
points at bounded range contribute only $`O_I(X^{3/4})`$ since there is
at most one base point per site. Pairs between distinct clusters contribute
$`O_I(1)`$ since their separation tends to infinity. A partially included
cluster contributes at most $`O(\sqrt X)`$ internal pairs.

Within cluster $`m`$, the ordered count for $`I`$ divided by $`L_m^2`$
tends to

```math
\sum_{|k|<B} A_{|k|}\int_I\phi(y-k/q)\,dy.
```

On each pair of sites this follows from product Riemann sums for a
difference strip whose boundary has area zero. Removing equal indices
from the same-site sums costs $`O(L_m)`$ pairs. Since

```math
\frac1X\sum_{m\le\sqrt X}L_m^2
  =\frac1X\sum_{m\le\sqrt X}\left(\frac{2m}{qA_0}+O(\sqrt m+1)\right)
  \longrightarrow\frac1{qA_0},
```

the resulting coefficient at every offset $`k`$ is
$`c_k+A_{|k|}/(qA_0)=1/q`$. The translated tents satisfy
$`\sum_{k\in\mathbb Z}\phi(y-k/q)/q=1`$.
Consequently the limiting pair count per length is $`|I|`$, first for
rational endpoints and then for all bounded intervals by squeezing.

The full sequence has density one. Ordering it and taking $`X=\lambda_N`$
gives $`\lambda_N/N\to1`$ and the claimed pair correlation for the first
$`N`$ points as $`N\to\infty`$. Insertion cannot increase any gap. At a
boundary the positions $`i=0,\ j=a-1`$ occur with probability $`2/q^2`$
and give offset $`q+a-1`$. For every $`\epsilon>0`$ the independent jitters
give positive probability that the gap exceeds $`(q+a)/q-\epsilon`$.
The same strong law gives positive frequency, and only $`O(\sqrt X)`$
boundaries up to $`X`$ can be affected by clusters. Taking
$`\epsilon\downarrow0`$ through a countable sequence proves the claimed
limsup.

## Reading and checking a certificate

The companion checker supplies a list of codes. In each code read the
individual digits in order 0 through 9, lowercase a through z for 10 through 35, and uppercase A and B for 36 and 37.
The first digit is the position of the first 1. Each subsequent digit is
the positive increment to the next position. Supply one unknown per
code, assigning the same weight separately to its word and its reversal.
Use the indexed family of pairs (code, orientation), counting both entries even for a palindrome.

The checker verifies all word restrictions and builds the $`5B+3`$
equations in the lemma. It clears denominators, eliminates variables
over the integers, and obtains a rational solution by back substitution.
It checks that all weights are positive and then substitutes them into
every original equation. This last step is enough to verify the witness
independently of how the weights were obtained. No numerical optimizer or
third-party package is required.

## The 19/12 certificate

Use [upper.py](upper.py) with

```math
q=24,\qquad a=14,\qquad B=216,\qquad
h=(3,3,4,4,4,5,5,5,6,6,6,6,6,6,6,6,5,5,5,4,4,4,3,3)
```

padded by zeros. Thus $`P=\{2,\ldots,13\}`$,
$`Q=\{0,\ldots,9,22,23\}`$, $`A_0=570`$, and
$`L_m=\lfloor\sqrt{m/6840}\rfloor`$. Each block has physical length nine.
The 514-code system has 1083 equations, rank 514, and a strictly positive
solution. The lemma gives the asserted limsup $`(24+14)/24=19/12`$.
