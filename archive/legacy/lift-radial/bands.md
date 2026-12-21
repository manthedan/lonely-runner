# Prime averaging on one band

[Theorem](README.md) · [Lifts](lifts.md) · [Smooth tests](smooth.md)

## 1. The comparison

Assume that $`b`$ is supported on primitive $`j`$, and let $`u`$ be uniform on the torus. Fix a complex smooth function $`\psi`$ supported on $`[1,2]`$ and a constant $`C>0`$. For real $`0<M\le CH`$ put

```math
S_M(u)=\sum_{m>0}\psi(m/M)F(mu),\qquad \mu=M/N.
```

All the vector frequencies $`mj`$ are distinct, since $`m`$ equals the content of the vector. Parseval gives $`\|S_M\|_2^2\ll\mu`$. We prove, uniformly on these scales and for any fixed $`\delta>0`$,

```math
\Pr(|S_M|>\delta)=o(\mu). \tag{5}
```

Choose a smooth radial cutoff $`\chi`$ on the complex plane, between zero and one, vanishing near zero and equal to one for $`|z|\ge\delta`$. Take $`G(z)=\chi(z)/\overline z`$, extended by zero. It is bounded with bounded first and second derivatives as a map of real planes. Set

```math
B(M)=\mu^{-1}\mathbb E S_M\overline{G(S_M)}=\mu^{-1}\mathbb E\chi(S_M).
```

This is uniformly bounded. It vanishes on every fixed bounded range of $`M`$ for sufficiently large $`N`$ by (2) in the [statement](README.md#1-statement).

Write $`S=S_M`$ and $`D_p(u)=S_{M/p}(pu)`$ for the part from harmonics divisible by a prime $`p`$. We use the estimate

```math
\sum_{P\le p<2P}
  \left|\mathbb E D_p\overline{(G(S)-G(D_p))}\right|
  \ll \mu P^{-c},\qquad 1\le P\le 2M \tag{6}
```

with some fixed $`c>0`$. All sums over $`p`$ are over primes. Implicit constants may depend on the fixed parameters in the theorem, $`C,\delta`$ and the tests.

## 2. Reduction to a bound for the lifts

For each prime use a common torus variable $`u'`$. Put $`d_p=S_{M/p}(u')`$ and

```math
E_p(u')=\left|\mathbb E_{a\in\mathbb F_p^2}
G(S((u'+a)/p))-G(d_p)\right|.
```

Here $`a`$ is uniform. For fixed $`u'`$ the mean of $`S((u'+a)/p)`$ over these lifts is exactly $`d_p`$, since $`p\mid mj`$ implies $`p\mid m`$. In particular $`E_p\ll1`$ and Taylor's formula gives

```math
E_p\ll\mathbb E_a\Psi(S((u'+a)/p)-d_p),\qquad
\Psi(z)=\min(|z|,|z|^2).
```

Indeed the linear term averages to zero and the remainder satisfies both bounds. Integration and Parseval give $`\int E_p\ll\mu`$. Also

```math
\int\sup_{P\le p<2P}|d_p|^2\ll\mu/P.
```

To see this, extend $`p/P`$ to a real parameter $`v\in[1,2]`$. Both the extended sum and its first derivative in $`v`$ have squared norm $`O(\mu/P)`$ by the same orthogonality. Apply the fundamental theorem of calculus and Cauchy–Schwarz.

Conditioning on $`pu=u'`$ for each term, the left side of (6) is at most the integral of $`\sup_p|d_p|\sum_p E_p`$ in the block. Thus (6) follows by Cauchy–Schwarz from

```math
\int\left(\sum_{P\le p<2P}E_p\right)^2\ll \mu P^{1-2c}, \tag{7}
```

proved in [the lattice argument](lifts.md).

## 3. Descent

For $`M\ge2`$, unique factorization gives

```math
\left\|(\log M)S-\sum_{p\le2M}(\log p)D_p\right\|_2^2\ll\mu.
```

In fact on $`[M,2M]`$ the absolute multiplier error at $`m`$ is at most $`\log 2+\sum_{p^k\mid m,\ k\ge2}\log p`$. Its mean square is bounded. For distinct primes use the product of the reciprocals of the prime powers in bounding the joint divisibility density up to a constant. For a common prime sum $`(\log p)^2p^{-\max(k,l)}`$ over $`k,l\ge2`$ and then $`p`$. Both series converge.

Take the inner product with $`G(S)`$, of norm $`O(\sqrt\mu)`$, and use (6) on dyadic blocks. The sum of $`P^{-c}\log(2P)`$ over these blocks is bounded. Since $`pu`$ is uniform, we obtain

```math
B(M)=\sum_{p\le2M}\frac{\log p}{p\log M}B(M/p)+O(1/\log M).
```

For clarity, $`\sum_{p\le x}(\log p)/p=\log x+O(1)`$ follows by expanding $`\log(\lfloor x\rfloor !)`$ using prime powers. The floor errors are $`O(x)`$, since $`\sum_{p^k\le x}\log p\ll x`$ by summing over dyadic ranges with integer endpoints $`n,2n`$ powers of two and using $`\sum_{n<p^k\le2n}\log p\le\log\binom{2n}{n}`$. Powers with $`k\ge2`$ cost $`O(x)`$ in the main term.

For $`T\ge2`$ write $`b_T=\sup_{M\le\min(CH,\exp T)}B(M)`$. If $`e^T\le M\le e^{2T}`$, the primes up to $`\sqrt M`$ have total weight $`1/2+O(1/T)`$ and the same holds for the other primes. For the latter group $`M/p\le e^T`$. Boundedness and the recurrence give

```math
b_{2T}\le\tfrac12 b_{2T}+\tfrac12 b_T+O(1/T).
```

Iteration along $`T,2T,4T,\ldots`$ bounds the full supremum by $`b_T+O(1/T)`$. First let $`N`$ tend to infinity, then $`T`$. This proves (5).
