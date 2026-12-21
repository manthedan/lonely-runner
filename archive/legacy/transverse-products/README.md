# A product estimate with transverse prime divisibility

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We sum over primes dividing a multiplier in one angular sum, testing a second angular sum with multiples of the prime excluded. No individual smallness or smoothness is needed for the first sum. We obtain cancellation at the scale of the second moments on sets with a bound for rational approximation.

## 1. Two angular sums

Take $`N\to\infty`$, with polynomial parameters and uniform subpower factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Fix $`\epsilon>0`$. Assume

```math
\begin{gathered}
N^\epsilon\le D\le P\le N^{3/8-\epsilon},\qquad D^2 P\le N,\\
h\ge1,\qquad Y=Nh,\quad X=Y P,\quad K=hP^2.
\end{gathered} \tag{1}
```

Take any set $`\mathcal P`$ of primes $`p\in[D,2D]`$. For $`i=1,2`$, let $`V_i`$ have at most $`N`$ distinct positive integers $`\le Y`$ with coefficients $`|c_{i,v}|\le1`$. Use $`e(u)=e^{2\pi i u}`$ and

```math
F_i(s)=\frac1N\sum_{v\in V_i} c_{i,v}e(v s),\qquad
F_{2,p}(s)=\frac1N\sum_{v\in V_2:\ p\nmid v} c_{2,v}e(v s).
```

Use integer multipliers with $`|m|\asymp_*P`$, restricted to a common range, on the circle with Lebesgue probability measure. Set

```math
\begin{aligned}
  A_p(t)&=\sum_{m:\ p\mid m}|F_1(mt)|,\\
  B_p(t)&=\sum_{m:\ p\nmid m} b_{p,m}(pt) F_{2,p}(mt)
\end{aligned}
```

with arbitrary measurable $`|b_{p,m}|\le1`$.

We say that $`E`$ satisfies the assignment bound at $`X,K`$ if there is some fixed $`c>0`$ such that for every finite family of pairs $`(q,U)`$, with integers $`q\ge1`$ and reals $`U\ge1`$, one has

```math
\begin{gathered}
|E\cap\mathcal C_X|\lesssim N^{-c}\frac{K+\sum qU}{X},\qquad
\mathcal C_X=\bigcup_{(q,U)}
\bigcup_{a\bmod q}\{t:\|t-a/q\|\le U/X\}.
\end{gathered} \tag{2}
```

**Theorem 1.** Suppose the measurable set $`E`$ satisfies (2) and $`|E|\lesssim P/N`$. Then for some fixed $`\xi>0`$, eventually

```math
\int_E\sum_{p\in\mathcal P} A_p(t)
\min(1,|B_p(t)|)\,dt
  \le N^{-\xi}P/N. \tag{3}
```

The bound persists under uniform subpower enlargements of the coefficient bounds. We can also allow $`N^{o(1)}`$ choices of separated weights by summation. In the first list we may include or omit labels divisible by $`p`$, using $`F_{1,p}`$ defined as for the second list if we omit them.

The proof [counts prime multiples](levels.md) on sets of comparable amplitudes of the first factor. A full contribution would force the prime-multiplied angles into few arcs. We can then apply [Compressed Tags, Theorem 2](../compressed-tags/README.md#1-angular-estimates) to the second factor. This second step uses cancellation and the restriction that $`b_{p,m}`$ depends on $`pt`$.

## 2. A bounded part of a cubic integral

For a third list $`V_3`$ of at most $`N`$ positive integers in $`(Y_3/2,Y_3]`$, with $`Y_3\le Y`$ and $`Y_3\ge N^{1+\epsilon}`$, take $`|c_{3,v}|\lesssim1`$ and the corresponding $`F_3`$. Use a smooth profile $`\psi`$ with fixed compact support away from zero and uniform subpower bounds on each fixed derivative. Put

```math
G(t)=\sum_{m\in\mathbb Z}\psi(m/P)F_3(mt).
```

Choose a fixed $`\theta`$ with $`0<\theta<\epsilon/20`$. For each reduced fraction $`a/q`$ such that

```math
q\le (Y_3/N)P N^\theta,\qquad
\|t-a/q\|\le N^\theta/(Y_3 P),
```

consider the part of $`G`$ from $`q\mid v`$. Of zero and these parts choose $`Z`$ minimizing $`|R|`$ for $`R=G-Z`$, using a measurable tie rule. Suppose that for some fixed $`\kappa>0`$,

```math
\text{every translated progression of length at most }N^{1+\kappa}
\text{ covers fewer than }N^{1-\kappa}\text{ labels of }V_3.
\tag{4}
```

For the first two lists take complex scalars $`|a_{p,m}|,|b_m|\lesssim1`$. Use

```math
H_p(t)=\sum_{m:\ p\mid m} a_{p,m} F_1(mt),
  \qquad b_{p,m}(pt)=b_m
```

in the notation above.

**Theorem 2.** Under (1) and (4), for some fixed $`\eta,\xi>0`$,

```math
\int_{\max_p |B_p(t)|\le N^\eta}
|R(t)|\,\left|\sum_{p\in\mathcal P} H_p(t) B_p(t)\right|dt
  \le N^{-\xi}P/N \tag{5}
```

eventually. The maximum over an empty set is zero. The same conclusion holds with the restriction $`p\nmid v`$ on the first list.

The bound at small $`|R|`$ uses that $`b_m`$ is independent of the prime. In particular the sum over primes in (5) is taken before the outer absolute value. The estimate allows $`R`$ and $`H_p`$ to be arbitrarily large. The proof is in [the cubic application](cubic.md). When the second list lies in a size band and has a smooth profile, [Theorem 3](balanced.md#1-the-split-by-prime-divisibility) also treats the product after separate central subtractions on this list and two subsums. It leaves open only simultaneous large levels subject to a comparison of sizes. This result does not settle the single-grid problem or the Lonely Runner conjecture.

## 3. Checks

Run the [finite checks](check.py) using Python 3.10 or newer with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The checks include 6,642 incidences in image bins, 20,944 Fourier coefficient comparisons and 17,510 rational center groups. They test finite counting, prime exclusions and a coordinatewise Lipschitz truncation. The asymptotic power savings follow from the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
