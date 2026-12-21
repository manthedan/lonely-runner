# Invariant densities on pairs of clusters

[Statement and proof index](README.md)

## 1. Separate scaling of time

Use the [model and notation](README.md#1-the-process). We need only the assumptions on the cluster intensity and its symmetries. Work with $`\eta^2=\eta\otimes\eta`$ on pairs of positive times and cluster marks.

**Lemma.** Let $`G(s,C,t,C')`$ be a bounded measurable function invariant almost everywhere under each simultaneous rational dilation of the two points and each simultaneous shear. Then for every fixed $`r>0`$,

```math
G(rs,C,rt,C')=G(s,C,t,C')
  \qquad\eta^2\text{-almost everywhere}.
```

We will use averages over primes in a fixed invertible residue class modulo a fixed integer $`m`$. For fixed $`0<a<b`$, at each large index $`j`$ choose a prime $`l`$ uniformly in $`[a2^j,b2^j]`$ in the stated class. The [prime number theorem in fixed progressions](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2) gives a lower bound for the number of choices by a positive constant times $`2^j/j`$ for all sufficiently large $`j`$. Average over $`j_0\le j\le J`$ with weights $`1/(jT_J)`$, $`T_J=\sum_{j_0\le j\le J}1/j`$. Since each prime belongs to boundedly many intervals its resulting weight $`\pi_l`$ satisfies

```math
\pi_l\ll\frac1{lT_J},\qquad
\sum_l \pi_l^2 l\ll \frac1{T_J}.
```

All constants here may depend on the fixed interval and modulus. The same bounds hold on each marginal when two such choices are made independently at a common $`j`$ using two fixed intervals.

## 2. The two-cluster change of variables

Let $`\widetilde\tau(dC,dz)=\tau(dC)\sum_{z\in C}\delta_z`$ be the measure keeping a designated root. Restrict to a root window

```math
V=d^{-1}\widehat{\mathbb Z}\times B,
  \qquad \rho(B)<\infty.
```

Use two copies with designated roots $`z=(a,b),z'=(a',b')\in V`$. At a prime $`l`$ choose

```math
e_l=\min(\nu_l(u_l(b)),\nu_l(u_l(b'))),\quad
w_l=l^{-e_l}u_l(b),\qquad w'_l=l^{-e_l}u_l(b').
```

At least one of $`w_l,w_l'`$ is a unit. For $`x\in\mathbb Z_l`$ let $`J_l(x)`$ be the common shear with parameter $`l^{-e_l}x`$. The changes on the two designated finite coordinates are $`x w_l,x w'_l`$. Although $`e_l`$ is selected using these two roots, this shear preserves the unrestricted product measure $`\widetilde\tau^2`$ because it preserves the two labels. One can partition by the countably many possible $`e_l`$ before applying the fixed transformations.

Take distinct primes $`p,k\nmid d`$. For the forward experiment weight $`\widetilde\tau^2`$ on the two designated windows by the following rule. Take independent $`x\in\mathbb Z_p,y\in\mathbb Z_k`$ with Haar probabilities. Require

```math
a_p+x w_p,\quad a'_p+xw'_p\in p\mathbb Z_p, \tag{1}
```

and multiply the restricted measure by $`p^2`$. Apply on the marked clusters and their designated roots

```math
J_k(y)\,D_{k/p}\,J_p(x). \tag{2}
```

Both designated roots remain in $`V`$. On the output use parameters $`-y,-x`$ and reverse the roles of $`p,k`$. The first requirement then says that the two designated $`k`$-coordinates after undoing $`J_k(y)`$ are multiples of $`k`$. It holds automatically, and the inverse change recovers the two input windows and (1). These two weighted experiments are transported exactly to each other. In fact the image sets for unrestricted $`\widetilde\tau^2`$ have measure multiplied by $`(p/k)^2`$ since $`\tau(qA)=\tau(A)/q`$. Hence the output weight is $`k^2`$.

After integrating out $`x,y`$, the forward weight is

```math
p\,\mathbf1_{\{w_p a'_p-w'_p a_p\in p\mathbb Z_p\}}, \tag{3}
```

since (1) is soluble in one residue class exactly under the displayed condition. The reverse marginal has the same form with $`k`$.

Fix $`r>0`$ and a small $`\delta>0`$. Choose $`p`$ near $`2^j`$ and $`k`$ near $`r2^j`$ with $`k/p`$ within a factor $`1+\delta`$ of $`r`$, both congruent to one modulo any fixed integer. Use the two-prime averages of §1 in class one, with interval widths decreased if necessary. One can use disjoint intervals by moving their centers slightly, even if $`r=1`$. The weights for each prime in any marginal are $`\ll 1/(lT)`$ with $`T`$ the divergent harmonic sum over block indices. Under the product reference on the designated windows, conditional on the labels, the contrast conditions in (3) are independent with probabilities $`1/p`$. Thus the **averaged** forward marginal weight tends to one in $`L^2`$ of this finite product reference, by summing variances. The same holds in reverse. Since the designated-root marginals are dominated by the product reference, the averaged measures converge in total variation to $`\widetilde\tau^2`$ on the two designated windows.

## 3. Agreement on compact observations

We claim that (2) preserves the eligible roots on any larger window $`V_0=d_0^{-1}\widehat{\mathbb Z}\times B_0`$ up to a set of averaged measure tending to zero. Here $`d\mid d_0`$ and $`B\subset B_0`$ with $`\rho(B_0)<\infty`$. We omit the finitely many primes dividing $`d_0`$. Preserving eligibility means that an input root is in $`V_0`$ if and only if its image is there. Then all fixed finite tests of the two clusters agree exactly if $`p,k`$ are one modulo the requisite residue modulus. Indeed at these fixed residue coordinates the transformation acts by multiplication by the congruent unit $`k/p`$ and the labels are unchanged.

First we give a normal order estimate with no bound on root counts. Write $`n(C)=\#(C\cap V_0)`$ and $`U=\{n>0\}`$. For $`p\nmid d_0`$ let $`B_p`$ be the event that $`C`$ has eligible roots both with and without $`p\mid a_p`$. For each fixed $`M`$ and the forward marginal prime weights $`\pi_p`$, we have

```math
\sum_p\pi_p p\,\tau(B_p\cap\{n\le M\})=o(1). \tag{4}
```

To see this take a uniformly selected eligible root on each $`C\in U`$. Its marginal is bounded by the product reference on $`V_0`$. Consequently the integral of $`\sum_p\pi_p p\mathbf1_{\{a_p\in p\mathbb Z_p\}}`$ on this selected measure tends to $`\tau(U)`$ by the same $`L^2`$ normal order argument. Each event is contained in $`pU`$, meaning that **some** eligible root has the divisibility. Replacing it by $`pU`$ gives the exact integral $`\tau(U)`$ by dilation. The difference has probability at least $`1/M`$ given $`C\in B_p`$ with $`n\le M`$. This proves (4).

Bound losses of input roots first. In the forward experiment one may discard clusters with $`n>M`$ at a cost tending to zero as $`M`$ increases after averaging, by total variation of the two designated marginals and finiteness of the eligible counts. Work with the first cluster and set $`e=\nu_p(u_p(b))`$, so $`e\ge e_p`$.

* If $`e=e_p`$, requirement (1) puts the shifted common coordinate $`\lambda_p`$ into $`p^{1-e}\mathbb Z_p`$. All roots of this cluster with tag valuation at least $`e`$ therefore remain integral at $`p`$ after division by $`p`$. Any eligible root of smaller tag valuation forces the original designated $`a_p`$ to be divisible by $`p`$. Under (3) with $`w_p`$ a unit this costs $`O(1/p)`$ since given both labels and $`a_p`$, the condition on $`a'_p`$ costs exactly $`1/p`$ under the product reference.
* If $`e>e_p`$, (1) forces the original $`a_p`$ to be divisible by $`p`$. The case $`p^2\mid a_p`$ costs $`O(1/p)`$ under (3) by domination by the product reference. Any eligible root of tag valuation strictly below $`e`$ must now have valuation exactly $`e-1`$ on its tag and a unit in its finite coordinate, since all share $`\lambda_p`$. Such a root implies $`B_p`$ and costs $`o(1)`$ on average by (4). Indeed (3) is bounded by $`p`$, the number of choices for the first designated root is at most $`M`$, and the total unweighted second designated measure is finite. With all eligible tag valuations at least $`e`$, (1) again puts every shifted eligible $`p`$-coordinate into $`p\mathbb Z_p`$.

At $`k`$ a loss after multiplication and the final shear requires some eligible tag valuation below $`e_k`$, hence below the valuation of the designated tag. Then the original $`a_k`$ must be divisible by $`k`$, of cost $`O(1/k)`$ under (3) by independence of the two prime coordinates in the product reference. No other prime can cause losses. These estimates hold also for the second cluster. Applying the same reasoning to the reverse experiment bounds all gains. This proves the claim.

## 4. Independence of the real scale

Take any bounded invariant function $`G(s,C,t,C')`$ under the two families of transformations in §1, where invariance is almost everywhere for each fixed transformation. It is enough to use measurable representatives in the following argument. Integrated invariance under the random parameters in (2) follows by Fubini and the countable choices of the normalization exponents. Work on fixed compact positive time intervals for $`s,t`$ and the designated-root windows. In the forward experiments,

```math
G(s,C,t,C')=G((k/p)s,\bar C,(k/p)t,\bar C')
```

where bars denote images by (2).

Approximate $`G`$ on the enlarged time ranges by a bounded function continuous in time and depending on the clusters only through fixed finite tests. The approximation can be made arbitrarily good in $`L^1`$ of Lebesgue time and the two designated-window measures because these measures are finite and the tests generate the cluster sigma field. Use a finite sum with continuous time factors, hence uniform continuity in the two times. Restrict all prime classes for the experiment to preserve the requisite residues. In the last display the error of replacing the right side by this function is bounded in the averaged limit by a constant times the approximation error. Indeed change both time variables, bound on the enlarged time ranges and use total variation of the reverse marginal. The factor is uniform for $`\delta`$ small with $`r`$ fixed. By §3 the approximant on the output clusters agrees with that on the input ones, with the same time variables, except on a negligible set. The time variables may then be replaced by $`rs,rt`$ up to an error tending to zero with $`\delta`$ by uniform continuity. Undo the approximation with the forward marginal. The resulting averaged integral of

```math
|G(s,C,t,C')-G(rs,C,rt,C')|
```

has limit equal to its integral on the initial windows. Send $`\delta`$ to zero and then improve the approximation. Thus this integral vanishes. Exhausting the designated windows gives the result on $`\eta^2`$, since each nonempty cluster eventually has at least one eligible root.
