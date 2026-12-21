# Which prime deletions can occur?

[Main results and proof index](README.md)

## 1. Row lists

Use all primes $`p\ge P_N`$ in [Theorem 2](README.md#1-the-results). For powers of two $`P\ge P_N`$ put $`\mathcal P=\mathcal P(P)=\{p\ge P_N:P/2<p\le P\}`$. We work with fixed parameters, allowing $`P^{o(1)}`$ factors, for example from logarithms or from [Weighted Rows](../weighted-rows/README.md) with arbitrarily small fixed exponent losses. All such uses involve only polynomial count or mass scales, irrespective of the sizes of denominators.

Fix a rank bound $`K`$. At an original anchor hit of width $`T`$ let its **row** be $`i=(x,c)`$ where $`c`$ is the reduced denominator. It has mass

```math
\frac{2T\varphi(c)}{Nx}.
```

Assign at each $`P`$ to each row of rank at most $`K`$ a deterministic list $`\mathcal L_i=\mathcal L_i(P)`$ of at most $`P^m`$ primes $`p\in\mathcal P(P)`$ at which $`x\in X_p`$ and $`\nu_p(c)=\nu_p(x)`$. Here $`0<m<1`$ is fixed. Empty lists are permitted. For each $`i,p`$ in these data, enter one record for each of the following **keys**, consisting of a positive denominator and an integer,

```math
(b,l)=\left(V_0 c/p,\ \left\lfloor\log_2(x/p)\right\rfloor\right),
  \qquad V_0=1\quad\text{or a prime}\quad
V_0\mid x/c,\quad V_0\le\exp(\sqrt{\log P}).
```

At each $`P`$ separately, the number of records at a key counts all contributing $`i,p,V_0`$. If each record is given weight $`\varphi(b)/(N2^l)`$ then

```math
\sum_{\mathrm{records}}\frac{\varphi(b)}{N2^l}
  \le P^{m+o(1)}. \tag{8}
```

In fact each weight is at most $`O_T(V_0)`$ times the row mass and all the row masses sum to at most $`2CT`$.

Choose

```math
0<\theta<\min(1,2-2m).
```

Call a key frequent if it receives at least $`P^\theta`$ records. Put $`\mathcal H_i\subseteq\mathcal L_i`$ for the primes whose records use at least one frequent key.

**Lemma 3.** Fix $`\kappa>0`$. With probability tending to one, for every triple at width $`T`$ at distinct centers with $`P^+(d)\ge P_N^\kappa`$ and $`x`$ of rank at most $`K`$, no prime in $`\mathcal L_i(P)\setminus\mathcal H_i(P)`$ divides $`u`$ at any $`P`$, where $`i`$ is the actual row of $`x`$.

## 2. The projection and mask

Suppose otherwise on a subsequence. At each time on an event of probability bounded below choose one witnessing triple. By the first moment we may retain positive mass while requiring

```math
R_T\le K_1,\qquad |x t-n_x|\ge c_0 T/N
```

for some large fixed $`K_1`$ and small fixed $`c_0>0`$. We can also exclude any divisible hit at $`x\in X_p`$ for any $`p\ge P_N`$, at cost $`O(\sum_{p\ge P_N}p^{-1-a})=o(1)`$ by first moments.

Choose $`B`$ in [Activations §1](activations.md#1-the-pair-space) so slowly that all $`Q\in\mathcal P_B`$ are $`P_N^{o(1)}`$ and below $`\exp(\sqrt{\log P_N})`$, and $`16B\le\log\log(P_N^\kappa)`$. Use [Common Factors, Theorem 1](../common-factors/README.md#1-the-estimates) to impose the two $`\omega`$ tests in (4) and to require at least $`B/2`$ primes $`Q\in\mathcal P_B`$ dividing $`d`$. This loses negligible probability.

Exclude two distinct divisible centers or a hit divisible by $`Q^2`$ in both label and numerator at any such $`Q`$. The total cost is $`O(\sum_{Q\in\mathcal P_B} Q^{-2})=o(1)`$ by the divided pair and first moment estimates. For each eligible $`Q`$ separately project the selected measure $`T^{-2}dt`$ by [Narrowing](widths.md#1-narrowing), including its deletion of image divisibility. The new width is $`s=T/Q`$, and the two $`\omega`$ tests are unchanged.

Summed over the choices of $`Q`$ this gives mass $`\gg B`$, dominated at each $`Q`$ and on any pair by $`1/Q`$ times its normalized pair measure. The three ranks are at most $`K_1`$. By the [averaged bound (5) of Common Factors](../common-factors/windows.md#2-averaging-over-the-later-primes),

```math
\sum_{Q\in\mathcal P_B}\frac1Q\,\mathcal E_s R_s^{1/10}
  \ll B.
```

For time events the domination on a pair gives the corresponding center bound with factor $`K_1^2`$. Discard choices of $`Q`$ for which the moment exceeds a sufficiently large fixed constant, and impose $`R_s\le K_2`$ for a sufficiently large fixed $`K_2`$. Retain also one of the two possibilities $`V_0=1,Q`$ for the factor multiplying $`c`$ in the denominator of $`x`$. We may thus choose one $`Q`$ and that factor so that the remaining mass is $`\gg 1/Q`$, since $`\sum_Q Q^{-1}\asymp B`$.

Choose one extension with a certified original preimage at each pair admitting these data. This gives a set of $`\nu`$-mass bounded below as in [Activations](activations.md), with rank and count constant $`K_2`$. At all choices

```math
c'=V_0 c,\qquad c_0 s/N\le |x t'-n'_x|\le s/N,
```

where $`t'`$ and $`c'`$ refer to the new time and reduced denominator.

Use the digit product at this pair on all primes $`p\ge P_N`$ with $`x\in X_p`$. This choice uses the fixed first label alone, and one may take a common finite ambient set up to the largest label. The mask

```math
\mathcal A_0=\bigcup_P(\mathcal L_i(P)\setminus\mathcal H_i(P))
```

can be read before the digits. Indeed fill the denominator of $`x`$ to its full label level at every prime in the product, a formula independent of those digits. Elsewhere the denominator is unchanged by the digit shifts. Divide this filled denominator by the fixed $`V_0`$ to read $`c`$, declaring the mask empty for invalid data. This agrees with the actual preimage row on selections by the original deletion of divisible hits at these primes. Hence $`I_z\ne\varnothing`$ on all selections.

## 3. A large conditional probability

Suppose selections with $`\Pi_p F_p>\lambda`$ for at least one $`p\in I_z`$ have positive mass along a subsequence, with notation as in Activations. Choose one dyadic $`P`$ with such a prime in $`\mathcal P(P)`$ on a selection mass at least $`(\log P)^{-2}`$. This is possible since $`\sum_{P\ge P_N,\ P\ \mathrm{dyadic}}(\log P)^{-2}=o(1)`$. In particular $`Q=P^{o(1)}`$ for this $`P`$. We separate the extensions of level at least two below $`j_p`$. For any $`j\ge1`$ take all the hits of rank at most $`K_2`$ of level at most $`j-2`$, averaged over shifts by multiples of $`1/p^j`$. The mean of this projected count is $`O(s)`$ and the sum of its variances over $`j`$ is $`\ll sP^{-2+o(1)}`$ by the proof of [Prime Coordinates (6)](../gcd-digits/coordinates.md#2-rare-large-conditional-counts), starting the geometric series at a gap of two. These are ordinary time estimates. By Chebyshev the chance of any such count exceeding $`\lambda/2`$ is $`O(P^{-2+o(1)})`$ for one prime, since $`s= T/Q`$ and $`\lambda=Q^{-1/2}`$. The selection mass on this exceptional event is at most this times $`K_2^2 s^{-2}`$, using $`R_s\le K_2`$. Summing over this band gives $`P^{-1+o(1)}`$, negligible compared with the lower bound.

Thus on a mass at least $`P^{-o(1)}`$ we have $`p\in I_z`$ and at least $`\lambda p/2`$ different residues $`i\bmod p`$ such that a shift $`t'+i/p^{j_p}`$, using some integer lift of $`i`$, has a selected extension $`w`$ of exact level $`j_p-1`$. Indeed the lower levels account for at most $`\lambda/2`$ in the average. At

```math
v=p t'
```

these choices give as many different centers at width $`Ps`$. In fact the centers are

```math
p n_w/w-i/p^{j_p-1}.
```

These are valid fractions at label $`w`$ because $`p^{j_p-1}\mid w`$. Equality for two choices would give a difference $`(i-i')/p^{j_p}`$ of fractions with denominators having valuation at most $`j_p-1`$, impossible for different residues.

Let $`E`$ be the time event of at least $`\lambda P/4`$ different centers at width $`Ps`$, using integer translates. For every available reduced denominator choose the least label divisible by it. Only the largest interval at that denominator is needed to count centers. Hence this is a [reduced-row count](../weighted-rows/README.md#1-statement) of mean at most $`2CPs`$, variance at most $`P^{1+o(1)}`$ by [Projection Cuts](../projection-cuts/scales.md). Since $`s=o(\lambda)`$ and $`\lambda=P^{-o(1)}`$,

```math
|E|\le P^{-1+o(1)}. \tag{9}
```

Here $`|\cdot|`$ on time sets denotes Lebesgue measure on the circle.

## 4. Counting the records

At $`v`$ there is also a hit from label $`x/p`$ at the narrower width $`s`$, with numerator $`n'_x`$ on this lift. Its denominator is $`b=V_0 c/p`$ since $`p`$ occurs to full level in $`c'`$. Thus the associated record has key $`(b,l)`$ of multiplicity below $`P^\theta`$, and for its real center $`\xi`$,

```math
\frac{c_0 s}{2N2^l}
  \le |v-\xi|\le\frac{s}{N2^l}. \tag{10}
```

Count at a given $`v\in E`$ the primes $`p`$ in the band for which some record with that prime and an infrequent key admits such a center. We count each prime at most once. The integral of this count over $`E`$ is at least $`s^2P^{-o(1)}`$, since the selected mass was at least $`P^{-o(1)}`$, at most $`K_2^2`$ pairs occur at a selected $`t'`$, and each map $`t'\mapsto p t'\bmod1`$ preserves probability.

The prime count is at most $`P`$. Thus on a time set of measure at least $`P^{-1-o(1)}`$ it is at least $`P^{1-o(1)}`$ by (9), for instance by retaining points with count at least half its average on $`E`$. Take one record per such prime. Group these records according to dyadic ranges $`D\le d<2D`$ for their **key multiplicity** $`d`$, obtaining one such range with the same lower estimates up to subpower losses. One may choose the most populated range at each time and then one range common to a subset of at least an inverse logarithmic fraction of the measure.

There are at least $`P^{1-o(1)}/D`$ different centers. Indeed each key accounts for fewer than $`2D`$ records. Each center fixes $`b`$ and allows only boundedly many different $`l`$ by (10). Count on all real translates of the reduced rows from this range, using the largest outer radius in (10) at each $`b`$. By (8) their total mean is at most $`P^{m+o(1)}/D`$. The lower count exceeds twice this mean and two for large $`P`$. Hence [Weighted Rows, Theorem 1](../weighted-rows/README.md#1-statement) bounds the measure of these times by

```math
P^{2m-3+o(1)}D\le P^{2m-3+\theta+o(1)}.
```

In this and later uses an upper bound on the mean suffices even with its logarithmic factor, by monotonicity of $`u^2(1+\log^+(1/u))`$. The last exponent is strictly below $`-1`$, contradicting the lower estimate.

We conclude that selections with a large conditional probability at any $`p\in I_z`$ have negligible mass. Remove them. All remaining conditional probabilities only decrease. Case 1 of [Activations](activations.md#1-the-pair-space) gives the final contradiction, proving Lemma 3.
