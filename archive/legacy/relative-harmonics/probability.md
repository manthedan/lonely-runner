# Removing the prime condition for an event

[Main results and proof index](README.md)

## 1. A growing common displacement

Suppose that [Theorem 3](README.md#3-probability) fails. We have an event of probability bounded below on some sequence. Choose a witnessing triple measurably using any fixed order, giving score one only to this triple. By Theorem 2 we can already remove all triples with $`\log h<\tfrac12(\log N)^{1/2000}`$, using the theorem only on this part, where the prime condition is void.

For three distinct centers define

```math
d=\gcd_{i<j}\left|\frac{x_i n_j-x_j n_i}{(x_i,x_j)}\right|,
  \qquad D_0=\max_i x_i/G.
```

Then $`D_0\ge\max D_{ij}\ge N^{1+\delta}`$. Also $`D_0\le N^{2C}`$ since each $`x_i/G`$ is the lcm of $`x_i/(x_i,x_j)`$ and $`x_i/(x_i,x_k)`$. As in [the displacement calculation](../relative-primes/transfer.md#1-detecting-a-large-common-displacement-factor),

```math
(x/G)\times n=l a,\qquad |l|=d.
```

Here $`x`$ denotes the vector of labels. For fixed $`x,a,l`$ there is at most one class of numerator vectors modulo integer multiples of $`x/G`$. Its probability is $`O_T(1/(ND_0))`$ using the largest coordinate at uniform time $`Gt\bmod1`$. There are at most $`N^{2+o(1)}`$ choices of $`x,a`$ since two labels and the subpower coefficients determine the third. Thus the probability we lose by requiring $`d\ge J=N^{\delta/2}`$ is $`O_T(N^{-\delta/2+o(1)})`$.

Pass to a sublist with one reference as in [Windows §1](../relative-primes/windows.md#1-choosing-one-reference-label), using $`D_0\le N^{2C}`$ and keeping probability bounded below. Use (14) on this sublist. By Theorem 2 in its anchored form we can require $`b_z>\exp((\log L)^2)`$ in some fixed position, say $`z`$, and can also require $`(b_z,b_x b_y)=1`$ by removing the pairs sharing a change. In this last assertion $`x,y`$ denote the two other labels. Use the pair probability [bound (4)](../relative-primes/windows.md#1-choosing-one-reference-label) to remove such pairs.

## 2. A variable logarithmic scale

We use [the projection at the remaining primes](../relative-primes/rare.md), detailing the change to (11) there. The lower bound $`N^\delta`$ on $`b_z`$ is replaced throughout by $`\exp((\log L)^2)`$. Use [Windows §2](../relative-primes/windows.md#2-a-narrow-event-of-bounded-multiplicity) with this label test and the coprimality condition of §1. With a block parameter $`B\to\infty`$ chosen sufficiently slowly, it gives a prime $`Q`$ with $`B\le\log\log Q<2B`$ at which the event at radius $`T/(QN)`$ has probability $`\gg Q^{-2}`$. The lower bound on $`d`$ is no longer needed.

Remove the entire $`\mathcal F`$ part of $`v_0`$ to give $`D`$, and put $`v/D=a_v/b_v`$ in lowest terms, with the denominator exactly (14). As in [the projection §2](../relative-primes/rare.md#2-removing-the-frequent-primes-from-the-reference-label), $`b_v\mid D`$, $`a_v\mid v`$ and $`a_v`$ has $`O(L^4)`$ distinct prime factors. At $`t=(\theta+k)/D`$, $`\theta\in[0,1)`$, $`k`$ uniform modulo $`D`$, proposed hits are given by

```math
m=b_v n-a_v k,\qquad |\theta-m/a_v|\le r_v,\qquad
m+a_v k\equiv0\pmod {b_v},\qquad
r_v=\frac{T b_v}{QN a_v}.
```

Set $`U=\exp((\log L)^{3/2})`$. Discard times having any hit with $`(a_v,m)>U`$. The cost is $`O(1/(Q\sqrt{\log L}))`$ since the mean log gcd at each individual hit is $`O(\log L)`$ as there.

At a reduced projected denominator $`q`$ and dyadic $`r>0`$ consider the row of labels $`z`$ with

```math
q\mid a_z,\qquad a_z/q\le U,\qquad r\le r_z<2r,\qquad
b_z\ge\exp((\log L)^2).
```

If nonempty put $`M=\min b_z`$ over this row. All $`b_z`$ in the row lie between $`M`$ and $`2MU`$, since $`b_z=r_z QN a_z/T`$. Apply [the divisor bound (9)](../relative-primes/rare.md#1-a-divisor-bound-in-an-arbitrary-residue-system) with **base $`M`$ in place of $`N`$**. The interval of $`\log_M b_z`$ is contained in

```math
[1,1+\log(2U)/\log M]\subset[1,2]
```

and its length tends to zero uniformly since $`\log M\ge(\log L)^2`$. Thus the probability $`w_{q,r}`$ of $`b_z\mid k`$ for some label of the row is at most $`w_N=o(1)`$ uniformly in all the parameters, including $`Q`$.

The [conditional activation and variance calculation §§3–4](../relative-primes/rare.md#3-a-single-projected-center) now applies unchanged. At each reduced center $`l/q`$, activation requires $`b_z\mid qk+l`$. The union probability of activation is bounded by $`w_{q,r}`$ even after fixing the proposed pair hits, when restricted to $`(b_z,b_x b_y)=1`$. The sum over projected center intervals, with these weights, has mean $`O(1/Q)`$ and variance $`O(w_N/Q+\sqrt{w_N}/Q^{3/2})`$. Take $`B`$ slowly enough that $`e^{16B}=o(\log J)`$, $`Qw_N=o(1)`$ and $`Q=o(\sqrt{\log L})`$ throughout the block.

Thus for fixed $`\lambda>0`$ we can discard times with this sum above $`\lambda`$, as well as the previous gcd exceptions, at cost $`o(Q^{-2})`$. The remaining probability of success is at most $`\lambda`$ times the expected number of pairs at distinct centers at this radius, which is $`O(Q^{-2})`$ by the pair estimate. This contradicts the lower bound for sufficiently small fixed $`\lambda`$, proving Theorem 3.
