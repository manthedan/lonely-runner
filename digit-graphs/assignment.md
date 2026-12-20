# A rational cover from transported digits

[Main result](README.md#1-the-result) · [Walks](walks.md#4-slopes)

## 1. Conditional entropy

Condition the walk of length $`2n`$ on [event (11)](walks.md#4-slopes). Write $`V_i`$ for the vertex at time $`i`$, $`E_i`$ for the next edge, and $`J_i`$ for the rational digit at time $`i`$. Thus $`J_0=s_{V_0}`$, and the affine updates, including the inverse on reverse steps, give

```math
J_{2n}=s_{V_0,V_{2n}}.
```

Use entropies to base $`N`$ under this conditioning. For each fixed $`n`$ the relative entropy of the conditioned path law against the original law is $`o(1)`$, since the event has probability $`\gtrsim1`$.

By the chain rule, the sum of the expected relative entropies of the outgoing edge distributions given the history, against the uniform choices at their vertices, is $`o(1)`$. The same bound holds when conditioning on just $`V_i,J_i,V_0`$, or $`V_i,J_i`$, by convexity. In particular the sums over steps of

```math
\mathcal I(J_i;E_i\mid V_i,V_0),\qquad
\mathcal I(J_i;E_i\mid V_i)
```

are each $`o(1)`$, where $`\mathcal I`$ is conditional mutual information. The original unconditioned walk also has uniform reverse transitions, so the sum of the expected relative entropies of incoming choices given the current vertex alone is $`o(1)`$.

Knowing $`E_i`$ determines both adjacent vertices and gives a bijective update of digits. With $`Z`$ either $`V_0`$ or a constant,

```math
\begin{aligned}
  &\mathcal H(J_{i+1}\mid V_{i+1},Z)-\mathcal H(J_i\mid V_i,Z)\\
  &=\mathcal I(J_{i+1};E_i\mid V_{i+1},Z)
    -\mathcal I(J_i;E_i\mid V_i,Z).
\end{aligned}
```

At the terminal vertex the entropy on the left is zero for $`Z=V_0`$ and at most $`C+o(1)`$ for constant $`Z`$, by the possible initial rows. It follows that

```math
\max_i\mathcal H(J_i\mid V_i,V_0)=o(1),\qquad
\sum_i\mathcal I(J_{i+1};E_i\mid V_{i+1})\le C+o(1). \tag{12}
```

In the second estimate, add the incoming relative entropies given the vertex alone. We obtain a bound $`C+o(1)`$ on the sum of the expected relative entropies of incoming edges given vertex **and digit** against the uniform choices. This will control denominators after inverse updates.

Take $`L`$ fixed with $`L\epsilon>C+1`$. Let $`n\to\infty`$ sufficiently slowly along a subsequence, retaining the preceding bounds. All positive reduced digit denominators have subpower divisor counts. Indeed for fixed $`n`$ they have polynomial height, so we can impose this when taking the diagonal subsequence. We also retain probability $`\gtrsim1`$ in (11). No new scale or graph is selected by this diagonal choice. In particular the [divisor savings (8)](walks.md#2-label-divisibility) still hold for every fixed positive $`b`$.

Pick a block of $`2L`$ consecutive steps starting at an even index $`i_0`$ on which the incoming relative entropies given vertex and digit sum to $`o(1)`$. This is possible by averaging over disjoint blocks in (12). Put $`i_1=i_0+2L`$.

## 2. Divisibility at both ends

In this block, with conditional probability $`1-o(1)`$, we have simultaneously on each edge

```math
(m,\operatorname{den}J)\lesssim1 \tag{13}
```

at **both** its vertices. Here $`\operatorname{den}`$ means the positive reduced denominator.

Indeed fix $`b>0`$. The conditional marginal at any vertex is at most a subpower times the stationary one, by the probability of (11). Given that vertex and its digit, first test a uniform edge at it. By the divisor bound for digits and (8), the event of gcd at least $`N^b`$ has probability saving a fixed power after averaging over the vertex and digit. For example at a row one uses the maximum in (8) times the number of possible divisors of the specified denominator. At bins use the bin version of (8). Passing to the actual edge conditional on the digit changes the joint law by relative entropy $`o(1)`$ on the base-$`N`$ scale. The probability of this event therefore becomes $`o(1)`$, by the binary lower bound $`r\log_N(1/s)-\log_N2`$ for relative entropy at event probabilities $`r,s`$. This works in both directions. Let $`b`$ tend to zero slowly to get (13).

By the first estimate of (12), for each time of the block and given the initial vertex $`V_0`$ and current vertex $`V_i`$, a list of $`\lesssim1`$ possible digits suffices with probability $`1-o(1)`$. This follows by cutting off conditional values of probability less than $`N^{-\eta}`$ for $`\eta\downarrow0`$ sufficiently slowly and using Markov's inequality on negative log probability.

Write $`J=n_x/e_x`$ on a row and $`J'=n_y/e_y`$ on an adjacent bin. On any retained path through that edge,

```math
J'=mJ+I,\qquad e_y=e_x/d,\qquad d=(m,e_x)\lesssim1. \tag{14}
```

In particular $`d\mid m`$, $`m/d`$ is coprime to $`e_y`$, and

```math
n_y\equiv e_y I\bmod m/d.
```

For given bin, digit $`J'`$ and $`m`$, this leaves $`\lesssim1`$ possibilities for the incoming row including branch. Indeed there are only subpower choices of $`d`$, then of $`I`$ since $`|I|\lesssim m`$ and the residue is fixed. Use (1) and row spacing.

## 3. A block from a fixed start

Take a history up to the start of the block, including that vertex but excluding its next edge. For $`\gtrsim1`$ probability under the original walk, such a history has conditional probability $`\gtrsim1`$ of continuation through (11), the lists and (13) under the same original law. This follows by averaging. The initial vertex $`V_0`$ of the full walk is known. Thus the digit $`s`$ at the start row $`x=V_{i_0}`$ is fixed, and at any end row $`x'=V_{i_1}`$ the final digit $`s'`$ of the block has $`\lesssim1`$ choices using the lists. Each specific block continuation has probability $`\lesssim P^{-2L}`$ by [degrees (7)](walks.md#1-a-minimal-graph). There are at least $`\gtrsim P^{2L}`$ distinct such blocks. The start rows $`x`$ so obtained number $`\gtrsim K`$ by stationarity.

Fix one such history at each of these $`x`$. Put

```math
e=\operatorname{den}s,\qquad
U=\max(1,X|s+x|),\qquad
e'=\operatorname{den}s'.
```

From (14) across the block, $`e/(e,e')`$ and $`e'/(e,e')`$ are $`\lesssim1`$. In particular $`(e,e')\asymp_*e`$, $`e'\asymp_*e`$, and the set of possible $`e'`$ from this history has subpower size. The bounds are uniform, since $`2L`$ is fixed.

Let $`A,B`$ be the products of the $`L`$ multipliers respectively on odd and even steps within the block. Substitution in the exact digit equations and in (1) gives

```math
A s-B s'\in\mathbb Z,\qquad
|A(s+x)-B(s'+x')|\lesssim P^L/X. \tag{15}
```

Indeed at each step from row to bin the digit plus the circle representative is multiplied by $`m`$ up to $`O(N^{o(1)}/Y)`$ and in reverse the error after division is $`\lesssim1/X`$.

Fix $`x',s'`$ and $`B`$. The first relation in (15) puts $`A`$ in one residue class modulo $`e`$ and the second confines it to an interval of length $`\lesssim P^L/U`$, using $`A\lesssim P^L`$ when $`U=1`$. Thus there are $`\lesssim1+P^L/(eU)`$ choices. For fixed $`A,B`$ there are subpower choices of all multipliers by divisors and then of the walk, by (14) at bin departures and by spacing at row departures. The digit is computed at each step so (14) is available. The number of distinct end rows from this history is consequently

```math
\gtrsim\min(P^L,e U).
```

It is at most $`\lesssim K`$, so $`P^L\gg K`$ by a power gives $`e U\lesssim K`$. Further (15) shows $`|s'+x'|\lesssim U/X`$. Thus some denominator $`e'\asymp_* e`$ has $`\gtrsim e U`$ rows within distance $`\lesssim U/X`$ of reduced fractions of that denominator.

To relate the two sets of denominators, fix a uniform bound $`B_0=N^{o(1)}`$ so all the ratios just proved obey

```math
e/(e,e'),\ e'/(e,e')\le B_0.
```

Both $`e`$ and $`e'`$ are $`\lesssim K`$ and $`U\lesssim K`$. A given $`e'`$ can accompany at most $`B_0^2`$ distinct start denominators, by multiplying by ratios with numerator and denominator at most $`B_0`$.

## 4. Covering the starts

Select dyadic scales $`Q,V\ge1`$ with $`e\asymp Q,\ U\asymp V`$ at $`\gtrsim K`$ starts, and let $`M`$ count their distinct start denominators. From §3 we obtain $`\gtrsim M`$ distinct end denominators $`\asymp_* Q`$, each contributing $`\gtrsim Q V`$ rows with offset $`\lesssim V/X`$ from their reduced fractions.

Two distinct end denominators $`q,q'`$ share at most $`\lesssim (Q V)^2/X`$ such rows. Indeed lift the reduced fractions near each row. The cross determinant is a nonzero multiple of $`(q,q')`$ of absolute value $`\lesssim Q^2 V/X`$. Each determinant gives $`O((q,q'))`$ pairs since the fractions lie in a bounded interval, and each pair accounts for $`\lesssim V`$ rows by spacing. We used $`Q V\lesssim K\ll X`$ with a power gap.

Taking one suitable end denominator per start denominator and counting memberships $`S`$ over the resulting distinct end denominators, Cauchy–Schwarz gives

```math
S\gtrsim M Q V,\qquad
S^2\lesssim K\big(S+M^2(Q V)^2/X\big).
```

Absorb the last term using $`K/X`$ power-small. We have $`M Q V\lesssim K`$. But now all selected start rows are covered at cost $`\lesssim K`$ by the $`M`$ start denominators with width $`2V/X`$, using the initial digits $`s`$. This contradicts the assignment hypothesis, proving [Theorem 1](README.md#1-the-result).
