# Triple returns and the Fourier norm of the speed list

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We obtain the third moment for hits at three different centers on a speed list with a power saving in additive energy. The list may span the entire range up to $`N^{7/5-\xi}`$, $`\xi>0`$ fixed, with a Fourier norm condition in the upper part of this range. No condition on the gcds of pairs is required.

## 1. Theorem

Fix $`0<\epsilon,\kappa,\sigma<1/10`$ and $`C>3`$. Use $`H\to\infty`$ and

```math
H^{5/2+\epsilon}\le N\le H^C.
```

Let $`V\subset[1,NH]`$ be a set of at most $`N`$ positive integers and suppose

```math
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^3 H^{-\kappa}.
```

Write $`e(t)=\exp(2\pi i t)`$. Assume either

```math
\begin{split}
&H^3\le N H^{-\sigma},\qquad \text{or}\\
&\mathcal W(1_V):=\int_0^1\left|\sum_{v\in V}e(vt)\right|\,dt
  \le H^{-\sigma}\min\left(\frac N{H^2},
  \frac{\sqrt N}{H^{3/4}}\right).
\end{split} \tag{1}
```

At a uniform time $`t`$ modulo one use a real lift of $`t`$ and call $`(v,n)\in V\times\mathbb Z`$ a hit if $`|v t-n|\le1/N`$. Its center is $`n/v`$. Write $`p_N(V)`$ for the probability of no hits.

**Theorem 1.** The expected number of ordered triples of hits at three distinct centers is

```math
\left(\frac{2|V|}{N}\right)^3+o(1).
\tag{2}
```

This counts all choices of a hit at each of the three centers. In particular there is a constant $`c>0`$, depending only on the fixed parameters, such that

```math
p_N(V)\ge c
```

for all sufficiently large $`H`$. One can first remove any common factor of the speeds.

For example, take $`\sigma=\epsilon/8`$. If $`V`$ is the disjoint union of at most $`H^{1/2+\epsilon/4}`$ translated arithmetic progressions, then it satisfies the second condition of (1). Indeed each contributes $`O(\log H)`$ by the elementary geometric sum bound on the circle, whereas the minimum in (1) is at least $`H^{1/2+\epsilon/2}`$. The energy assumption still applies.

For an explicit family satisfying both restrictions, set $`L=\lfloor H^{1/4}\rfloor`$, $`m=\lfloor N/L\rfloor`$ and $`b=\lfloor H/(12L^2)\rfloor`$. Use

```math
v_{j,i}=\lfloor NH/2\rfloor+3mb(2L^2 j+j^2)+i,
  \qquad 0\le j<L,\quad 1\le i\le m.
```

All labels lie in $`[1,NH]`$ for large $`H`$. Equality of pair sums determines the same unordered pair of block indices on both sides. Indeed first recover the sum of the $`i`$ coordinates modulo $`3mb`$, then the sum of the squares of the two $`j`$ coordinates modulo $`2L^2`$, then the sum of these two indices. Thus $`E(V)\le 2L^2 m^3\le2N^3/L`$.

The result extends the [distinct-center moment calculation](../speed-energy/README.md#comparable-speeds) into a polynomial range of $`H`$. For $`H^3\le N H^{-\sigma}`$ the conclusion uses no condition on the Fourier norm. It gives no unrestricted single-grid theorem and does not settle the Lonely Runner Conjecture.

## 2. Proof guide

1. [Absolute cubic integrals](residual.md) give a power saving at all amplitudes after rational subtraction. Low mass gives a separate saving. At mass and amplitude of exponent zero, repeated paths force either a large Fourier norm of the input or enough large individual Fourier values to violate the energy bound.
2. [Mixed terms](mixed.md) treat three different physical scales and multiplier scales. An integral with one central term uses a sum over all residues with the zero displacement removed. With two central terms we use cancellation across unit residues after exact removal of the common gcd.
3. [The determinant identity and transfer](transfer.md) computes the main term using a continuous plane integral, supplies the uniform estimates for separated products and applies the two-displacement lower bound.

## 3. Checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) compares 885 ordered records with the separated frequency calculation and tests 18,984 signed unit sums. It checks a rectangular version of the offset integral with the origin removed in 3,328 cases, dyadic inequalities in 2,058,240 choices of scales and role, and 224 sample energy bounds for the blocks used in the example. These are finite checks of ingredients. The asymptotic estimates require the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
