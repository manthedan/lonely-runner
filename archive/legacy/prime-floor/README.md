# Every large prime factor must clear a common threshold

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For three-term relations above quadratic normalized height, we bound the smallest prime factors of the coefficients after ignoring a subpower cofactor. All those prime factors satisfy the same lower bound that one can seek for the largest. The hypotheses can be stated by counting distinct coefficient values at a fixed pair of labels. We also bound the number of settings with many completions.

## 1. Statements

Take three lists of at most $`N`$ distinct positive integers each. They may overlap. On ordered triples of distinct labels write

```math
\begin{gathered}
a x+b y+c z=0,\qquad abc\ne0,\qquad \gcd(a,b,c)=1,\qquad
h=\max(|a|,|b|,|c|),\\
G=\gcd(x,y,z),\qquad D=\max(x,y,z)/G.
\end{gathered}
```

We count primitive integer relations up to overall sign. Use uniform limiting exponents $`[u]=\lim \log_N|u|`$ and call upper bounds $`N^{o(1)}`$ subpower.

In all statements assume

```math
\begin{gathered}
\mu=[D]>2,\qquad [c]=[h]=\alpha\in(0,1],\qquad
\gcd(x,y)/G\le N^{o(1)},\\
A=\mu-1-\alpha.
\end{gathered} \tag{1}
```

Use either of the following settings.

* **Polynomial speeds.** All three lists are bounded by a fixed power of $`N`$. We need no analogous assumptions to the last gcd bound on the other two pairs.
* **Unrestricted speeds.** All three pair gcds are at most $`G N^{o(1)}`$, and the two largest speeds have ratio at most $`N^{o(1)}`$. There is no upper bound on absolute heights. The assumption that $`\mu`$ is finite is retained.

At each $`x,y`$ count distinct positive values $`j=|c|`$ having at least one completion $`z`$ as above. Fix any $`\epsilon>0`$. Mark a setting $`x,y,j`$ if it has at least $`N^\epsilon`$ different completions, or some completion has either of the following defects in at least one $`u\in\{|a|,|b|,|c|\}`$.

1. $`u\le N^{\alpha-\epsilon}`$.
2. Its small prime factors contribute a power of $`N`$, in the sense

```math
\prod_{\substack{p\le N^{A-\epsilon}\\p\ \mathrm{prime}}}
p^{\nu_p(u)}\ \ge N^\epsilon. \tag{2}
```

**Theorem 1.** For some $`\xi>0`$ along the sequence, eventually

```math
\sum_{x,y}\sum_{j\ \mathrm{marked}}\frac1j
  \le N^{2-\xi}. \tag{3}
```

Thus at most $`N^{2+\alpha-\xi+o(1)}`$ settings are marked. No weights, energy assumption or covering property are needed.

**Theorem 2.** Alternatively put nonnegative weights $`w\le1/h`$ on triples with just the one **opposite divisor estimate**

```math
\sum_{z:\ n\mid c} w(x,y,z)\le N^{o(1)}/n
  \quad\text{at every fixed }x,y,\ n\ge1. \tag{4}
```

The total weight on marked settings or on triples with $`h w\le N^{-\epsilon}`$ is at most $`N^{2-\xi}`$ for some $`\xi>0`$.

There is at most one relation on each triple for large $`N`$, since two independent ones would have cross product of size at least $`D`$, impossible under (1).

## 2. Consequences

Call total weight $`N^{2-o(1)}`$ large. This upper scale follows immediately from (4) at $`n=1`$. On a large family Theorem 2 gives

```math
\alpha\ge A,\qquad \mu\le1+2\alpha. \tag{5}
```

For if $`\alpha<A`$, then all the factors of $`|c|`$ are counted in (2) for sufficiently small fixed $`\epsilon`$. Moreover, up to negligible weight, all three coefficients are products of a subpower integer and between one and $`\lfloor\alpha/A\rfloor`$ primes each, including repetitions. These primes are at least $`N^{A-o(1)}`$. Indeed let the fixed $`\epsilon`$ decrease sufficiently slowly. The same conclusions hold if the total in (3) taken over all settings, without the marking restriction, has exponent two.

For instance, when $`\mu>1+3\alpha/2`$ each coefficient has just one such prime and it carries the full exponent $`\alpha`$. This applies throughout $`\mu\ge5/2-\delta`$ for some absolute $`\delta>0`$, using [the gap below exponent one](projection.md#3-the-larger-range-of-height-exponents). The [counterexample](example.md) shows why the normalized height in (1) needs an upper bound even when all three estimates hold.

## 3. Proof guide

1. [Small simultaneous errors](arcs.md) realizes the data at common times. One divisor estimate controls the mass at the initial pair. A truncation by the distinct-center tail gives control of all three pair masses.
2. [Separation and displacements](separation.md) uses even smaller errors. A large pair gcd or one fast speed would cost a third power of the width where the construction retains a second power. Consequently the other two divisor estimates follow.
3. [An arbitrary omitted factor](projection.md) pairs independent completions at a fixed opposite divisor. An auxiliary prime is forced into the coefficient at the anchor. We apply the time construction on the projected triple itself.

4. [Growth of the small-prime part](growth.md) combines this projection with [factor recovery](../tagged-paths/README.md). The same omitted factor can be used at the next step, but the anchor accumulates small prime factors at every step. This excludes all omissions of exponent strictly between zero and $`A`$. The same projection gives the multiplicity bound and the assertions about distinct values.
5. [Unrestricted speeds](unrestricted.md) obtains the three estimates in the original time coordinate and selects a common rational scale of polynomial height.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. The proofs of the asymptotic statements are separate. This result does not settle the existence of almost covers at unrestricted heights or the Lonely Runner conjecture.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
