# Three-grid mixing below the linear step scale

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a product upper bound for marked hits on three grids with small pairwise step gcds. The two largest steps have a common scale $`H`$, up to subpowers. The range covers every fixed $`0<\alpha<1`$ when $`H=N^{\alpha+o(1)}`$. The proof conditions on the three steps together and controls the resulting matrix by multiplicative characters. We include the tensor and marked-hit arguments in full.

## 1. Product upper bound

For each of three ordered positions take a list of at most $`N`$ distinct positive integer speeds $`w`$. A hit at uniform time $`t\bmod1`$ uses

```math
N(w t-n)\in I_w
```

for an integer $`n`$ and an arbitrary interval $`I_w\subseteq[-C_0,C_0]`$, with $`C_0`$ fixed. Its center is $`n/w`$, using the common real lift of time. A mark $`p_w((w,n))`$ takes values in $`[0,1]`$ and is nonincreasing in the divisibility order of the gcd. The intervals and marks may differ by role. For a sublist $`U`$ in one role write

```math
\mu(U)=\frac1N\sum_{w\in U}|I_w|\,
\mathbb E_{n\bmod w}p_w((w,n)).
```

A score on an ordered triple of hits is nonnegative, bounded by the product of the marks and zero unless the centers are distinct. For any pair of positions and any two labels in them require the sum of scores over labels in the remaining position to be bounded pointwise by a fixed constant. The scores may depend on other hits. Assume uniform integrability of the total score when using unrestricted common factors.

**Theorem.** Consider $`N^{o(1)}`$ pairwise disjoint products of three sublists $`U_1\times U_2\times U_3`$. For each product suppose there are positive integers $`G,a_1,a_2,a_3`$ and a real number $`H`$ satisfying

```math
\begin{gathered}
N^\delta\le H\le N^{1-\delta},\qquad
U_i\subseteq G a_i[1,N^{1+o(1)}],\qquad a_i\le H N^{o(1)},\\
(a_i,a_j)=N^{o(1)}\quad(i\ne j),\qquad
\text{at least two }a_i\ge H N^{-o(1)}.
\end{gathered}
```

Here $`\delta>0`$ is fixed, all subpower bounds are uniform, and the data including $`H`$ may vary across products. There is no upper bound on $`G`$.

The expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G=1`$ the uniform integrability hypothesis can be dropped.

For example, uniform integrability holds when two positions count only the first label at each center in speed order, by the pair cap and [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems) on enclosing centered intervals. This example is optional. The proof of the stated theorem uses only the hypotheses above.

## 2. Proof guide

1. [Rows](rows.md) treats the matrix of products of two multiplicative characters, one from each of two coprime moduli of size $`H N^{o(1)}`$. A weighted long interval of length $`N`$ has few rows or columns with large squared norm. Orthogonality after writing $`u=r+B k`$ reduces the claim to a mean square over the starting residue $`r`$. A shorter smooth multiplier then saves a power in matrix norm away from the two principal characters by the ordinary Burgess bound.
2. [Primes](primes.md) bounds a cut norm on the lifts of $`x=d\theta`$ where $`d`$ is the product of the two moduli. A large value for the prime-filtered sum forces many primes to carry $`x`$ into a small family of intervals. This places $`x`$ near a rational with a subpower denominator. The two lift coordinates still separate after absorbing that denominator, so the row estimate applies.
3. [Tensor](tensor.md) proves a smooth asymptotic on the integer planes perpendicular to the speed triples. After conditioning on the least common multiple of all three steps, each of the three factors misses one of three independent coordinates. A cut norm bound on one factor combines with the three conditional square bounds to save a power. The remaining terms are evaluated by summing the central divisibilities.
4. [Hits](hits.md) weights a single opposite pair by its prime count. The pair cap controls the integrated deficit before any change of time. Projection removes an arbitrary common factor and a divisor expansion for the marks gives the product upper bound via the tensor estimate.

## 3. Checks

Run `python3 -IB check.py` here. The exact tests include the nonprincipal progression means, the rational CRT reduction with shared prime factors, the three-coordinate splitting and the signed matrix bounds. They also test failures of some weakened hypotheses. These finite checks supplement the proof.
