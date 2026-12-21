# A law with one small pair

[Statement](README.md) · [Localizing the scores](local.md)

The lemma obtains a single grid of length $`N^{1+o(1)}`$ capturing a probability bounded away from zero in all three positions at once. We only require control of one pair.

## 1. Statement

Take three lists of at most $`K N`$ distinct positive integers each, bounded by $`N^C`$ with $`K,C\ge1`$ fixed. A probability law on their product, with coordinates $`X_i`$, has every pair atom bounded by $`K/N^2`$. Put

```math
H(x,y)=\max(x,y)/\gcd(x,y),\qquad
G^-=G/\gcd(G,M_N),\qquad
(\log\log N)\log M_N=o(\log N),
```

where $`M_N`$ is a positive integer. Assume for every permutation $`i,j,k`$ of the roles that

```math
\begin{aligned}
  &\sup_{G\le N^{2C}}
    \Pr(G^-\nmid X_i,\ G\mid X_j,\ G\mid X_k)=o(1),\\
  &\sup_{B>0}
    \Pr(X_i>N^\delta B,\ X_j\le B,\ X_k\le B)=o_\delta(1)
    \qquad(\delta>0\ \text{fixed}).
\end{aligned}
\tag{1}
```

Here $`G`$ ranges over positive integers. Suppose further that

```math
H(X_1,X_2)\le N^{1+o(1)}
\tag{2}
```

on the support. Then for some positive integers $`g`$,

```math
\Pr\{X_1,X_2,X_3\in g[N^{1+o(1)}]\}\gg1.
\tag{3}
```

The position of the small pair can vary on the support. Indeed one may first restrict to a choice of probability at least $`1/3`$. More generally the hypotheses persist under conditioning on any event of probability bounded below, increasing $`K`$ by a fixed factor.

## 2. Finding a common reference integer

For each prime power $`q=p^j`$, $`j\ge1`$, put $`w_q=\log_N p`$. Take $`\kappa=(\log\log N)^{-1/2}`$ and let $`P`$ be the lcm of the prime powers dividing at least $`\kappa N`$ labels across the lists, counting appearances in different lists separately. Then

```math
\log_N P\le3KC/\kappa,\qquad \tau(P)=N^{o(1)}.
```

Indeed at any label the sum of the weights over its prime powers is at most $`C`$, and all powers up to each chosen power qualify. The usual divisor bound gives the second assertion. Set $`F(x)=\gcd(x,P)`$. For every fixed $`\epsilon>0`$, there are at most $`\tau(P)N^{1-\epsilon}`$ labels in any list with $`x/F(x)\le N^{1-\epsilon}`$. Since each marginal atom is $`O(1/N)`$, with probability tending to one all $`X_i/F(X_i)\ge N^{1-o(1)}`$, by a diagonal choice of the loss.

On the other hand the expected sum of $`w_q`$ on powers dividing both $`X_1,X_2`$ but not $`P`$ is at most $`K^2 C\kappa`$. Indeed for each first label and each of its such powers there are fewer than $`\kappa N`$ choices in the other list. Apply the pair cap. Thus with probability tending to one,

```math
\gcd(X_1,X_2)\le N^{o(1)}\gcd(F(X_1),F(X_2)).
```

Consequently on an event of probability tending to one, by (2),

```math
X_i/F(X_i)=N^{1+o(1)}\quad(i=1,2),
  \qquad H(F(X_1),F(X_2))\le N^{o(1)}.
\tag{4}
```

For example $`X_1/\gcd(F(X_1),F(X_2))`$ is at most $`N^{1+o(1)}`$, and it is the product of $`X_1/F(X_1)`$ with an integer. Fix a common deterministic bound $`T=N^{o(1)}`$ for the last height on this event.

For some constant $`c>0`$ we may keep probability at least $`1/2`$ with every first label having at least $`cN`$ possible second labels satisfying the height bound on $`F`$. Indeed the discarded first labels account for at most $`K^2c`$ on the event by the pair cap. Greedily choose first labels from those retained, requiring that their $`F`$-values have mutual height greater than $`T^2`$, until maximal. There are at most $`K/c`$ choices, since their second-label neighborhoods are disjoint by submultiplicativity of $`H`$. Every retained first label has $`F`$-value within height $`T^2`$ of one of the choices. Thus we can condition on an event of probability bounded below where, for a fixed reference $`b\le N^C`$ depending on $`N`$,

```math
X_i\le b N^{1+o(1)},\qquad
b/\gcd(b,X_i)\le N^{o(1)}\qquad(i=1,2).
\tag{5}
```

Take $`b`$ to be the $`F`$-value of that choice, using (4) and the height bound $`T^3`$ in the second role. By the speed test in (1) we may further require $`X_3\le bN^{1+o(1)}`$ by a diagonal choice of the subpower factor.

## 3. Simultaneous divisibility

Use now just [the entropy partition for highly frequent powers](../positive-grid/entropy.md#2-a-partition-enforcing-most-of-the-highly-frequent-powers), with the trivial starting partition on this conditional law. That section uses the pair atom bound, polynomial height and first test of (1). It does not use a bound on the triple height. For a fixed sufficiently small $`h>0`$, pass to one of its nonviolating cells of probability bounded below. Let $`Q`$ be the lcm of powers dividing each individual role with conditional probability at least $`1-h/2`$. Its conclusion (4) gives a divisor $`g\mid Q`$ with $`Q/g=N^{o(1)}`$ and $`\Pr(g\nmid X_i)<h`$ for every role, with probabilities in the cell.

In this same cell, for each $`i=1,2`$ the sum $`\sum_{q\mid b} w_q\Pr(q\nmid X_i)`$ over prime powers is $`o(1)`$ by (5). For $`i=3`$ the same bound follows from the first test in (1). Indeed charge the failures already seen in the first two roles, then the event $`q^-\nmid X_3`$ with both successes, and finally $`q^-\mid X_3,\ q\nmid X_3`$. The second charge is uniformly $`o(1)`$ per tested power with total weight at most $`C`$. For each value of $`X_3`$ the last charge has weight at most $`\log_N M_N`$, by counting the powers at each prime.

Thus the powers of $`b`$ missing from $`Q`$ have total weight $`o(1)`$ by the fixed threshold $`h/2`$. It follows that $`b/\gcd(b,g)=N^{o(1)}`$. In the cell all three entries are multiples of $`g`$ with probability at least $`1-3h`$, and all are bounded by $`bN^{1+o(1)}`$. This proves (3), without requiring any cell probability bound at a tolerance tending to zero.
