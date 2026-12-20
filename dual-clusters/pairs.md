# Passing to a canonical pair

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#2-the-estimates). Take the parameters of (1). We show the count cannot be $`\gtrsim P^{7/3}`$ on any sequence. This proves the power saving by diagonal selection. Indeed, if the conclusion fails for every $`\epsilon>0`$, at the $`j`$-th step take a sufficiently late counterexample for $`\epsilon=1/j`$ with every subpower factor bounded by $`P^{1/j}`$.

## 1. The interval of multipliers

Fix adjacent $`L,M`$ of respective indices $`p,q`$. Their common point $`y\in Y`$ is unique, since $`p\ne q`$ and the determinant of $`L\cap M`$ is $`p q d\asymp_*P^{1/3}`$. The indices differ because $`y`$ is primitive and so determines its unique line at each prime. The determinant follows by the Chinese remainder theorem.

Take $`Q`$ to be rotation by $`90`$ degrees, so $`Qy/(p q d)`$ belongs to $`(L\cap M)^*`$. There is a unique ordered pair

```math
h_{LM}\in L^*/\Lambda^*,\qquad h_{ML}\in M^*/\Lambda^*,\qquad
h_{LM}-h_{ML}=Qy/(p q d)\bmod\Lambda^* \tag{7}
```

if we choose this orientation of the pair. Indeed $`(L\cap M)^*/\Lambda^*`$ is the direct sum of these two groups by their orders, and the right side has exact order $`p q`$ by primitivity of $`y`$ in $`\Lambda`$. Thus both entries are nonzero. Fix one orientation per unordered pair for the definition in (7). Reversing the orientation would change both entries by a sign.

The close pairs for these members are precisely

```math
(k h_{LM}, k h_{ML}),\qquad
0<|k|<p q d/(100\|y\|).
```

For the forward implication, the lift of the difference of norm below $`1/100`$ lies in $`(L\cap M)^*`$, so its evaluation at $`y`$ is an integer of absolute value below one. It therefore lies on the line spanned by $`Qy`$. Since $`y`$ is primitive in $`L\cap M`$, rotation and the determinant give exactly the integer multiples of the displayed representative in (7) on that line. Direct substitution gives the converse, with all multiples distinct and nonzero as $`p,q`$ exceed the upper cutoff. This proves the unrestricted count per adjacent pair. Use one positive integer $`K\asymp_* P^{1/3}`$ bounding all these cutoffs.

## 2. Compressing the lists

Suppose $`\mathcal Z\subset\mathcal D`$ with $`|\mathcal Z|\lesssim P^{5/3}`$ contains $`\gtrsim P^{7/3}`$ close pairs. Then $`\gtrsim P^2`$ ordered adjacent pairs of members supply $`\gtrsim K`$ close pairs apiece in $`\mathcal Z^2`$, using §1 and $`|\mathcal L|\lesssim P`$. We may restrict to a family with

```math
|\mathcal Z\cap(L^*/\Lambda^*)|\lesssim P^{2/3}
```

at both members. In fact each member occurs in at most $`|\mathcal L|`$ ordered pairs in each position. Taking the cutoff at a sufficiently large subpower times $`P^{2/3}`$ loses a negligible fraction by the bound on $`|\mathcal Z|`$.

Identify each $`L^*/\Lambda^*`$ with $`\mathbb F_p`$ additively. By [Lemma 3](ratios.md) there are $`\lesssim P^{1/3}`$ choices of $`h_{LM}`$ for this member over all the surviving pairs. The simultaneous list of possible entries on both sides of (7) thus has size $`\lesssim P^{4/3}`$. It contains $`\gtrsim P^2`$ ordered pairs at distance at most $`R\asymp_*P^{-1/3}`$ by (7), taking one upper bound on $`1/(p q d)`$. Different ordered pairs of members yield different ordered pairs of entries.

For clarity, take a maximal $`R`$-separated subset of this list and assign each point to a center within $`R`$. Count the pairs at the center assigned to their first entry. Both entries lie within $`2R`$ of it. Write $`M_\xi`$ for the number of entries within $`2R`$ of a center $`\xi`$. Then

```math
\sum_\xi M_\xi^2\gtrsim P^2,\qquad
\sum_\xi M_\xi\lesssim P^{4/3},\qquad
\max_\xi M_\xi\lesssim P^{2/3}.
```

The middle estimate uses bounded overlap by separation and the last follows from [the count in a square](squares.md#1-lines-at-a-frequency). Consequently there are $`\gtrsim P^{2/3}`$ centers with $`M_\xi\gtrsim P^{2/3}`$. This contradicts Lemma 4, proving Theorem 1.
