# Combining the prime divisors

Here we prove the upper bound on the mass of a sum-free set needed for the [main theorem](README.md). The ingredients are the [structure above one third](dense.md), the [one-step estimate](one-step.md) and the [bound for several subgroups](collision.md).

Let $`G`$ be a finite abelian group with no prime divisor of its order congruent to one modulo three. Let $`P`$ be the set of prime divisors congruent to two modulo three. For $`R\subseteq P`$ put

```math
d_R=\prod_{p\in R}p,\qquad H_R=d_R G,\qquad
x_R=3\frac{|A\cap H_R|}{|H_R|}-1,
```

where $`A\subseteq G`$ is sum-free.

**Proposition 5.** We have

```math
\sum_{R\subseteq P} x_R/d_R\le0. \tag{1}
```

A vertex $`R`$ is called positive if $`x_R>0`$. By Lemma 1 each positive vertex has an interval order $`m_R\equiv2\bmod3`$. All prime divisors of $`m_R`$ belong to $`P`$. There is at least one, and we denote the largest by $`b_R`$.

## 1. Assigning a positive term

Use $`R+p`$ and $`R-p`$ for adjoining an absent prime and deleting a present prime. Each positive $`R`$ sends its term to a single neighboring vertex, changing the membership of one prime $`p`$. Choose the **largest** candidate prime in the following list.

1. Always include $`b_R`$.
2. Include $`p\in R`$ if for some $`q\in R\setminus\{p\}`$, $`T=R-p-q`$ is positive with both $`p`$ and $`q`$ dividing $`m_T`$.
3. If $`b_R\notin R`$, include $`p\in R`$ if $`T=R-p+b_R`$ is positive with $`b_T=p`$.

We claim that for the chosen destination $`S`$,

```math
x_R/d_R\le -x_S/d_S. \tag{2}
```

In particular the destination is negative.

If $`p=b_R\notin R`$, restriction to $`H_{R+p}=pH_R`$ gives an interval $`J_{m_R/p}`$. Thus $`x_{R+p}\le-p/m_R`$ and $`x_R\le1/m_R`$. If $`p=b_R\in R`$, apply the first case of Lemma 3 on $`H_{R-p}`$. The prime $`p`$ divides the order of $`H_{R-p}`$ since $`p\notin R-p`$.

For candidate 2, the restriction rule following Lemma 1 gives $`m_R=m_T/(pq)`$, and $`A\cap H_{R-p}`$ lies over $`J_{m_T/q}`$. Thus $`x_{R-p}\le-1/(p m_R)`$.

For candidate 3 it suffices to treat $`p>b_R`$. We have $`p\ge5`$ and $`p\nmid m_R`$. On $`H_{R-p}`$ extend the interval map from $`H_R`$ as in the second case of Lemma 3. If all of $`A\cap H_{R-p}`$ lay over its interval, restriction by $`b_R`$ would force $`x_T<0`$. Hence Lemma 3 applies. This proves (2).

## 2. Which assignments can coincide?

Fix a destination $`S`$. Suppose an assignment comes from $`T=S-p`$ for some $`p\in S`$. Then $`b_T=p`$, since only candidate 1 permits adjoining a prime. A second assignment from $`R=S-q`$ would have $`b_R=q`$. Taking $`p>q`$ by symmetry, candidate 3 at $`R`$ would include $`p`$ since $`R-p+q=T`$, a contradiction.

An assignment from $`R=S+q`$ is also impossible in this situation. This would be a positive restriction of $`T`$ by $`p,q`$, with $`p\mid m_T`$. We must have $`q\mid m_T`$, since otherwise the restricted interval has density below one third. Therefore $`p>q`$ and candidate 2 at $`R`$ would include $`p`$.

It remains to treat multiple assignments all from $`S+p`$. Suppose there exists any positive $`T=S-q`$ with $`q\mid m_T`$, regardless of where it sends its term. Put $`h=m_T/q`$. Each positive $`R=S+p`$ must have $`p\mid h`$ and $`m_R=h/p`$, by the same restriction argument. To send its term to $`S`$ it must choose $`p\ge b_R`$, forcing $`p`$ to be the largest prime factor of $`h`$. There can only be one such prime. Thus in the multiple case no such $`T`$ exists, and in particular no assignment to $`S`$ can use candidate 2.

For each incoming prime $`p`$ let $`r_p=b_{S+p}`$. We have $`r_p\le p`$. If $`r_p<p`$, candidate 3 requires $`S+r_p`$ to be positive with largest prime $`p`$. Consequently $`r_p`$ cannot itself be an incoming prime, since it would have to be at least $`p`$. Two incoming primes with the same $`r_p`$ are also impossible. Either one equals this common prime, just excluded for the other, or the largest prime at $`S+r_p`$ would have two different values.

The hypotheses of Lemma 4 now hold in $`L=H_S`$ for precisely the incoming primes. It gives

```math
x_S+\sum_{p\ \mathrm{incoming}} x_{S+p}/p\le0.
```

Divide by $`d_S`$. This pays all the incoming terms even when there are several. Sum over destinations, using (2) at the single ones and discarding any unused nonpositive terms, to get (1).
