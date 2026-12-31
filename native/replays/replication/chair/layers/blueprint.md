# A finite comparison at the scale of the interactions

Research draft, 31 December 2026. [Explicit transition](transition.md) evaluates the comparison on two families. [Sharpness](sharp.md) treats arbitrary counts of outside speeds. [Checks and sources](sources.md) describe limitations and ancestry. No limit theorem or optimization assumption is needed for the main inequality here.

## L1. Problem and answer

Fix positive integers $`4L<N,\ Q\ge1`$. Choose **any** m actual holes $`H\subseteq[N-L,N-1]`$ in the progression $`Q[1,N-1]`$, meaning the missing speeds are $`Qq,\ q\in H`$. Replace them by m distinct positive integers outside that progression, exactly k of them outside $`Q\mathbb Z`$. Take $`0\le k\le m`$, requiring $`Q>1`$ when $`k>0`$. Let $`\pi_k`$ be the infimum over the inserted speeds of the length modulo one when all $`N-1`$ speeds clear strictly at $`1/N`$. In particular $`\pi_0`$ is independent of Q by scaling.

For $`q\in H,\ d=N-q`$, let

```math
w_q=\frac{2d}{Nq}\sum_{\substack{d\le F<N\\(F,q)=1}}\frac1F,\qquad
A_q(j)=\prod_{\nu=1}^{\min(j,r_q)}(1-1/p_\nu),
```

where $`p_1<\cdots<p_{r_q}`$ are the distinct primes of Q that do not divide q. Empty products are 1. Define

```math
M_k=\min_{\substack{S\subseteq H,\ |S|=k\\j_q\ge0\ \mathrm{integers},\ \sum_{q\in S}j_q\le k}}
\ \sum_{q\in S} w_q A_q(j_q).
```

Then

```math
-100\,kL/N^2\ \le\ \pi_k-\pi_0-M_k\ \le\ 31\,kL/N^2. \tag{11}
```

Only $`M_k`$ uses the prime factors of Q. The data for the individual q still enter the integral problem. The allocation cost $`M_k`$ is computable by minimizing over the first i sites with a given number of selected sites and spent rows, either skipping the next site or paying one of its finitely many prices. The comparison does not compute $`\pi_0`$ for arbitrary H. The error order cannot be reduced uniformly, even for $`k=o(m)`$.

## L2. What one deleted row can cost elsewhere

Use normalized insertions $`a/b`$ in Q units, reduced, $`b\mid Q`$. Call $`b=1`$ integral. Assign each insertion to one q dividing a, if possible, subject to this preference for integral rows. When $`a=\ell q,\ \ell(N-q)<N/2`$, assign it to q. This preference is unambiguous since then $`\ell=\lceil a/N\rceil`$. In particular any existing double $`2q`$ is assigned to q.

Use the single and pair cells of [X2](../switch/blueprint.md) on $`x=Qt\bmod1`$. The description before inserting any rows needs only $`q>N/2`$. A single cell has a unique original failure q, with $`x=(h+z/N)/q,\ 0<z<d/F`$ or its reflection, where $`hF=-1\bmod q`$ and $`d\le F<N`$. Its total measure for that q is $`w_q`$. A pair cell has two coprime failures with opposite signs, and total length including reflection at most $`2/(Nq)<3/N^2`$ per unordered pair. On singles at q the double $`2q`$ leaves length at most $`3L/N^2`$ since only $`F<2d`$ can contribute.

By [U4–5](../scattered/blueprint.md), deleting one row costs at most $`12m/N^2`$ from its noncentral hits, including pair cells. The bound counts all $`0<z<1`$ in either sign. Its central hits away from the assigned q cost at most $`16L/N^2`$ in total. Indeed the distinct integers $`a/q`$ for divisible sites span length at most $`a L/(N-L)^2`$, and the central cost per site is at most $`4/a`$ after the lift probability $`1/b`$. Thus deleting a row costs at most $`28L/N^2`$ whenever its **assigned central hit** is irrelevant or still covered. In pair cells use either coordinate's full strip for a bound. A central hit in the strip of the other coordinate is already included if it is noncentral in the coordinate used.

## L3. Upper direction by changing just k rows

Take any all-integral choice and a minimizing S and allocation of L1. Keep the smallest assigned multiplier at each occupied site outside S. There are at most $`m-k`$ such representatives. Keep enough other rows to retain exactly $`m-k`$ integral insertions. At every site outside S the central effect of each removed row assigned there is still covered by the smallest assigned multiplier.

For each selected q use the available first $`j_q`$ eligible primes, stopping at the end of the list, to insert $`Qq/p_\nu`$. They are outside $`Q\mathbb Z`$ and distinct by reduced fractions. Fill to k outside insertions arbitrarily, avoiding collisions. On a single at q the test for $`q/p_\nu`$ blocks the entire z range whenever $`p_\nu\mid qj+h`$ for the lift j. The divisibility events are independent at this one site since $`(q,p_\nu)=1`$ and the primes are distinct divisors of Q. This proves the upper bound $`M_k`$ on those singles. Charge $`3mk/N^2`$ for pairs touching S and L2 for the k removed rows elsewhere. Take the infimum. No independence across sites has been assumed.

## L4. Lower direction, first set aside k sites

Start from any allowed race. At least k sites have no assigned integral row. Choose any k of them as S. Every central integral obstruction there satisfies $`z\le 2d/N`$, by the assignment preference. Even their union costs at most $`4L/N^2`$ per site. Ignore all nonzero contacts at the k sites for a loss of at most $`12mk/N^2`$, and drop nonintegral central contacts there from rows assigned elsewhere, costing at most $`16kL/N^2`$. A nonintegral central contact assigned at q requires $`b\mid qj+h`$, by U4. Pick any prime of b and block the entire strip on its divisibility event instead. The prime is eligible at q. This strengthens the obstruction, and even with repeats, avoidance on this one site is at least $`A_q(j_q)`$ for $`j_q`$ rows assigned there. Thus the original price on the singles of S alone is at least $`M_k-32kL/N^2`$.

## L5. Put the remaining price back into a genuine integral race

Let D consist of sites outside S with any assigned nonintegral row, so $`|D|\le k`$. Install doubles at $`S\cup D`$. At sites outside this union keep the smallest assigned integral multiplier if any. Fill the remaining slots from the original integral rows, without repeating new doubles. This is possible because no double at S was present and at most $`|D|`$ of the $`m-k`$ integral rows were doubles at D. We have removed the k nonintegral rows and at most $`|D|`$ original integral rows. All assigned central effects outside the union remain covered.

On singles outside this union and pairs disjoint from it, deleting those rows costs at most $`56kL/N^2`$ by L2. The **entire new length** on singles in the union and pairs touching it costs at most $`12kL/N^2`$ by the double and pair bounds. The new integral list therefore has price at most the old price minus $`M_k`$ plus $`100kL/N^2`$. This proves (11).

## L6. Why the estimate is useful

For $`L=O(m)`$ and $`k=o(m)`$, the absolute error in (11) is $`o(m^2/N^2)`$ regardless of how big $`M_k`$ is. Even the second term is recovered when the outside rows dominate. Dropping all the noncentral interactions in [U2](../scattered/blueprint.md) would lose $`O(m^2/N^2)`$, exactly the scale of $`\pi_0`$ in the consecutive and even cases. This estimate need not resolve $`M_k`$ when it is smaller than the error allowance. For the integral price on dense terminal sets see [the additive review §§10–12](../../r4/additive/blueprint.md). The proof pays for actual changed rows in both directions and leaves the other interactions intact. This is the use of shared cost here.
