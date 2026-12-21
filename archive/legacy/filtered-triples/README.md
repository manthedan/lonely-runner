# Triple counts after deleting a small set of pair events

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds $`V\subset[1,NP]`$ with $`P\to\infty`$. Write $`E(V)`$ for the number of ordered quadruples $`a+b=c+d`$ in $`V`$. At uniform time $`t`$ on the circle a hit of radius $`R/N`$ is a pair $`(v,m)`$ with $`v\in V`$, $`m`$ integral, $`|N(vt-m)|\le R`$, and center $`m/v`$ modulo one. We use raw hits, so a speed at a shared center can still be counted. For two or three hits in a single count we require **pairwise distinct centers**.

**Theorem.** Fix $`\kappa,R>0`$. Suppose

```math
P^{3-o(1)}\le N\le P^4,\qquad
E(V)\le N^3P^{-\kappa}.
```

There exists a symmetric test on pairs of hits of radius $`R/N`$ with the following properties.

* The expected number of ordered hit pairs failing the test is $`o(1)`$.
* Uniformly over all $`f_i:V\to[0,1]`$ and intervals $`I_i(v)\subseteq[-R,R]`$, the expected sum of $`\prod_i f_i(v_i)`$ over ordered hit triples satisfying

```math
N(v_i t-m_i)\in I_i(v_i),\qquad i=1,2,3,
```

and passing the test at every pair equals

```math
\prod_{i=1}^3\left(\frac1N\sum_{v\in V} f_i(v)|I_i(v)|\right)
  +o(1). \tag{1}
```

In particular for every sublist $`W\subset V`$ the full ordered triple count at distinct centers, without testing pairs, has expectation at least $`(2R|W|/N)^3-o(1)`$. A full upper bound without the pair test remains open here. The test discards all triples touching a rejected pair. With probability $`1-o(1)`$ this changes no count at all. Rare times with many simultaneous hits can still matter in expectation.

The result covers the exact normalized height $`N^{4/3}`$ when the energy has a fixed exponent gap. There is a quantitative variant. For fixed $`\epsilon>0`$ there is some $`\Delta=\Delta(\epsilon,\kappa,R)>0`$ for which $`P^{3-\Delta}\le N\le P^4`$ suffices with error at most $`\epsilon`$ in both conclusions for all sufficiently large $`P`$. We decrease $`\kappa`$ below $`.01`$ in the proof.

The pair test uses just the labels and the absolute integer displacement. For $`x,y`$ the labels it uses the number of prime divisors of

```math
d=\frac{|x m_y-y m_x|}{(x,y)}
```

in a fixed range, with primes having many label multiples removed. It imposes the same rule on every pair, independent of the third label.

## 1. The pair test

The [single-role estimate](role.md) handles up to nine ordinary prime tests on one multiplier. The [selection argument](primes.md) combines the estimates across all three positions.

Use the choices of [Counting distinct prime choices §1](primes.md#1-the-prime-selection). In particular take a sufficiently small $`b>0`$ given $`\kappa`$, then $`0<a<b`$ such that $`\log(b/a)`$ is an arbitrarily large **fixed** number. Finally take $`\Delta`$ sufficiently small given these choices. Write

```math
\omega(d)=\#\{\pi\in\mathcal D:\pi\mid d\},\qquad
L=\sum_{\pi\in\mathcal D}\frac1\pi=\log(b/a)+o(1).
```

Keep pairs with both speeds above $`N`$ satisfying the [label conditions (1)](primes.md#1-the-prime-selection), and require $`\omega(d)\ge3`$. The label conditions discard $`o(N^2)`$ ordered label pairs, costing $`o(1)`$ by the [nonzero displacement bound](../short-relations/moments.md#1-two-nearby-times) at fixed $`R`$. For any remaining label pair put $`A=\max(x,y)/(N(x,y))>P^{\kappa/8}/2`$. Then $`1\le d\le 2RA`$, and the expected number of ordered hits for this pair at a specified value of $`d`$ is at most $`4R/(N^2 A)`$ by [Cap §4](../prime-window/cap.md#4-the-loss-on-winners). On a uniform integer through $`\lfloor 2RA\rfloor`$, $`\omega`$ has mean $`L+o(1)`$ and variance at most $`L+o(1)`$ by the same floor and two-prime computation, since $`b<\kappa/8`$. Hence for $`L\ge10`$ this last test costs $`O_R(1/L)+o(1)`$ in total.

## 2. The effect on triples

Let $`\mathcal J`$ be the weighted triple sum and integral with the label conditions, before imposing $`\omega\ge3`$, and $`M_i=N^{-1}\sum_v f_i(v)|I_i(v)|`$. Write $`\omega_i=\omega(d_i)`$ at the pair opposite position $`i`$. At a triple choose three mutually distinct primes, one dividing each $`d_i`$. Write $`T`$ for the number of these ordered choices. Give each choice mass $`1/L^3`$ times the original weight and integrate over time. Call the resulting finite measure $`\rho`$. By [the prime count (2)](primes.md#1-the-prime-selection),

```math
\int 1\,d\rho=M_1M_2M_3+o(1). \tag{2}
```

Let $`X_i`$ count the primes available at $`d_i`$ after deleting the three chosen primes. Thus $`1\le\omega_i-X_i\le3`$. Adding $`j`$ more ordered slots at $`i`$ and using [the same estimate](primes.md#1-the-prime-selection) gives

```math
\int (X_i)_j\,d\rho
  = L^j M_1M_2M_3+o(1),\qquad 0\le j\le8,
```

where $`(x)_j=x(x-1)\cdots(x-j+1)`$. In particular $`X_i`$ has the first eight moments of a Poisson variable of mean $`L`$, scaled by the mass in (2), up to $`o(1)`$. For the eighth centered moment this gives

```math
\int (X_i-L)^8\,d\rho
  =(L+119L^2+490L^3+105L^4)M_1M_2M_3+o(1).
```

Only a fixed $`L`$ range is used before taking the upper limit in $`P`$.

Put $`u_i=\omega_i/L-1`$. For $`L\ge20`$ these identities imply

```math
\int u_i\,d\rho=O_R(L^{-1})+o(1),\qquad
\int u_i^2\,d\rho\ll_R L^{-1}+o(1),\qquad
\int u_i^8\,d\rho\ll_R L^{-4}+o(1).
```

Let $`F`$ be the set $`\max_i|u_i|\le1/2`$. Its complement has mass $`O_R(L^{-4})+o(1)`$, and the integral of $`|u_i|`$ there is $`O_R(L^{-1})+o(1)`$ by Cauchy.

On $`F`$ all pairs pass. By choosing the primes successively,

```math
\prod_i(\omega_i-2)\le T\le\prod_i\omega_i,
```

so

```math
\frac{L^3}T=1-\sum_i u_i+
  O\left(L^{-1}+\sum_i u_i^2\right).
```

Indeed the loss in the product comparison is $`O(1/L)`$ relative to its upper bound, and one applies the quadratic Taylor bound to $`\prod_i(1+u_i)^{-1}`$. On all triples passing the test we still have $`T\ge1`$ by the same successive choices. Thus

```math
\begin{aligned}
  \mathcal J\mathbf1_{\min\omega_i\ge3}
  &=\int_{\min\omega_i\ge3}\frac{L^3}T\,d\rho\\
  &=\int_F\frac{L^3}T\,d\rho+O_R(L^{-1})+o(1)\\
  &=M_1M_2M_3+O_R(L^{-1})+o(1).
\end{aligned}
```

This proves the quantitative version by choosing $`\log(b/a)`$ sufficiently large. For (1) take a sequence of fixed tolerances tending to zero, passing to each successive test sufficiently slowly. Uniformity in the weights and intervals ensures the same test works for all of them.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled. The checker uses only the standard library.

```sh
python3 -IB check_filter.py
```

[The script](check_filter.py) derives the eighth centered polynomial, checks the selection identities and the elementary bounds on $`T`$ over 32,768 triples of prime sets, and compares both orders of assigning up to nine slots at one position on an explicit simultaneous hit. These tests check finite arithmetic only.
