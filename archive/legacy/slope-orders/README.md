# Separated orders in a conditional sparse pair count

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For an ordinary linear lattice with speed row $`b`$, write $`\gamma=\gcd(b)>0`$. The order of a speed $`v`$ on shifts by $`1/\gamma`$ is the reduced denominator of $`v/\gamma`$. We show that widely separated orders cannot contribute to a discrepancy in the conditional sparse pair formula. Thus in the rank reduction the remaining reduced denominators can all be taken subpolynomial after one change of scale.

## 1. The reduction

Use [the observations and notation for conditional pairs](../slope-rank/README.md#1-the-result), with no height or tail condition. In particular $`W_N`$ consists of at most $`N`$ distinct positive integer speeds of additive energy $`o(N^3)`$, with the least speed at each center elected in a possibly larger list. Write $`Z`$ for the limiting ordinary observations and $`Y_{I,J}`$ for the limiting count of ordered winning pairs at distinct centers and scaled errors in prescribed bounded intervals. These intervals may depend on the speeds. Write $`m_I,m_J`$ for the limiting single means.

Fix any $`2.70<\lambda<2.702`$ admitted in [the three-hit bound](../central-unbounded/README.md#1-the-interval-estimate).

**Theorem.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails, on a subsequence there are one factor with linear speed row $`b=aB`$, a scale $`M\ge\|a\|`$, fixed $`C`$ and $`1\le\rho<\lambda`$, a positive integer $`G\mid\gamma=\gcd(b)`$, and a sublist $`V_N\subseteq W_N\cap[M/C,CM]`$ of positive limiting winning mean such that

```math
\begin{aligned}
  \frac{M}{G}&=N^{\rho+o(1)},\qquad \|b/G\|\ll M/G,\qquad
    \gamma/G=o(M/(NG)),\\
  v/G &= A_v/B_v\quad\text{in lowest terms},\qquad
    A_v=N^{\rho+o(1)},\quad B_v\le N^{o(1)}
    \quad(v\in V_N).
\end{aligned} \tag{2}
```

The subpolynomial bound is uniform over the sublist. Formula (1) fails on this sublist with its original election, both intervals $`[-1,1]`$ and just the limiting linear lattice at level one of the single factor. One may take $`G=(v_*,\gamma)`$ for some $`v_*\in V_N`$.

In addition, for every fixed $`D,\epsilon>0`$

```math
\sup_{1\le m\le N^D}
|\{v\in V_N:\gcd(A_v,m)\ge N^\epsilon\}|=o(N)
  \qquad(m\text{ integral}).
```

Thus it suffices for (1) to exclude sublists of this form. For example it is enough, for each factor and every fixed $`\epsilon>0`$, that only $`o(N)`$ speeds have numerator of $`v/\gamma`$ in $`[N,N^{\lambda-\epsilon}]`$. The theorem does not bound the least common multiple of the $`B_v`$ by a power of $`N`$.

## 2. A bound for one linear factor

Apply [the rank reduction](../slope-rank/README.md#1-the-result) to obtain a failure with a single factor and a sublist $`V`$ already in one comparable range. Write

```math
\frac v\gamma=\frac{a_v}{d_v}\quad\text{in lowest terms}.
```

Then $`\|b/\gamma\|,a_v,d_v\le N^{D_0}`$ for fixed $`D_0`$. Uniform time modulo one suffices here.

Set

```math
\Delta(v,w)=\log_N H(d_v/d_w),
```

where $`H`$ is rational height, the maximum of the absolute numerator and the positive denominator in lowest terms. This is a pseudometric since $`H(xy)\le H(x)H(y)`$ for nonzero rationals. Let $`F`$ be a continuous compact test of the linear lattice minus its Haar mean, scaled to have norm at most one. For $`U,T\subset V`$ write

```math
\mathcal C(U,T)=
  \mathbb E\left[F(L_N(t))
  \sum_{v\in U,\ w\in T,\ v\ne w} I_v I_w\right],
```

where $`I_v`$ denotes a winning hit at radius $`1/N`$.

We claim

```math
\mathcal C(U,T)=o(1)
  \quad\text{if }\Delta(v,w)\ge\eta
\text{ for all }v\in U,\ w\in T \tag{3}
```

for any fixed $`\eta>0`$. Also, if at most $`\tau N^2`$ ordered pairs of different members of $`U`$ have $`\Delta(v,w)<\eta`$, then

```math
\limsup_N|\mathcal C(U,U)|\le4\tau. \tag{4}
```

Indeed apply [the prime argument](../cusp-pairs/lift.md) to the centered test on the specified rectangle. Its preliminary sparse deletion decreases the numbers of pairs and costs $`o(1)`$ at radius $`1/N`$. The later restrictions are also deletions. Up to arbitrarily small errors we have a normalized prime average of integrals of the restricted pair count at phase radius $`1/(qN)`$ times a test bounded by one, with factor $`q^2`$ for the prime $`q`$. The contribution outside a bounded window in $`(x,qz)`$ tends to zero on exhausting the windows, by (5) there. Inside a fixed window use [the separated pair estimate](orders.md) in both orientations, taking $`N`$ to infinity before sending the prime cutoff to infinity. This gives zero from $`\Delta(v,w)\ge\eta`$. In (4) the remaining pairs cost at most $`4/(qN)^2`$ each by distinct centers. This proves both claims. In particular we need only a rectangle before lifting, since its subdivision by $`\Delta`$ takes place after the lift.

## 3. Selecting a group with small distances

See also the estimate for [a large common numerator factor](common.md).

By the unconditional pair formula and the detected failure, choose $`F`$ as in §2 with
$`|\mathcal C(V,V)|\ge c>0`$ along a subsequence. All limits against such tests pass by [uniform integrability](../cluster-pairs/README.md#1-the-theorems). Fix $`\tau>0`$ small and then an integer $`L`$ large so that

```math
4\tau+8/(\tau L)<c/4.
```

For fixed $`\epsilon>0`$ form groups as follows.

As long as some label in the remaining list has at least $`\tau N`$ labels within $`\epsilon`$ in that list, take it as an anchor. Among the $`L`$ annuli

```math
\epsilon+(i-1)\epsilon/L<\Delta(v_*,v)\le\epsilon+i\epsilon/L,
  \qquad 1\le i\le L,
```

around this anchor $`v_*`$, choose one with at most $`N/L`$ remaining labels. Keep the labels at or inside its lower radius as one group, discard the annulus and continue outside its upper radius. There are at most $`1/\tau`$ groups. Distances from each to every later group and the remainder exceed $`\epsilon/L`$ by the triangle inequality.

All pairs involving discarded labels cost at most $`8/(\tau L)`$ in absolute value by the same distinct-center bound. The remainder contributes at most $`4\tau`$ in upper limit by (4) with $`\eta=\epsilon`$. Cross terms tend to zero by (3), since the number of groups is bounded. Thus for large $`N`$ one group $`U`$ has

```math
|\mathcal C(U,U)|\ge c\tau/2.
```

The lower bound is independent of $`\epsilon`$. Let $`\epsilon`$ decrease to zero sufficiently slowly and choose these groups. Apply [the divisor deletion](divisors.md#2-a-prescribed-integer) within each selected group, in its diagonal version for the sequence. This retains a discrepancy bounded away from zero. Pass to joint limits. This gives the asserted failure and positive winning mean, the latter by nonnegativity and the [unconditional pair formula](../conditional-pairs/moments.md#2-the-one-line-estimate).

Take $`V_N`$ to be the retained part of $`U`$, choose a new $`v_*\in V_N`$ and set $`G=\gamma/d_{v_*}`$. Then $`G=(v_*,\gamma)`$ and

```math
\frac{v}{G}=\frac{a_v d_{v_*}}{d_v},\qquad
B_v=\frac{d_v}{(d_v,d_{v_*})}\le N^{4\epsilon}.
```

Indeed distances to the new anchor are at most $`4\epsilon`$. Also $`A_v/a_v=d_{v_*}/(d_v,d_{v_*})\le N^{4\epsilon}`$. Hence the divisor conclusion for $`a_v`$ gives the one for $`A_v`$ by halving the fixed exponent in that conclusion.

## 4. The remaining exponent

Because $`v_*/G=a_{v_*}\asymp M/G`$ is polynomially bounded, pass to a subsequence with $`M/G=N^{\rho+o(1)}`$. Then $`a_v,A_v=N^{\rho+o(1)}`$ uniformly by the preceding estimates. Also $`\|b/G\|\le\|a\|\|B\|/G\ll M/G`$. For every fixed $`R`$ the row $`b`$ takes distinct values on the integer columns with $`\|Bj\|\le R`$ for all sufficiently large $`N`$. These columns number $`\gg_d R^d N`$ by the shrinking cell diameter, and their values are multiples of $`\gamma`$ of size at most $`MR`$. Thus $`M/(N\gamma)\to\infty`$ as $`d\ge2`$. This gives the $`\gamma/G`$ assertion in (2), $`a_v\ge v/\gamma\gg M/\gamma\gg N`$ with diverging ratio and $`\rho\ge1`$.

If $`\rho\ge\lambda`$, use [the large numerator estimate](high.md) on this retained list. In every fixed witness window it gives an upper limit $`O_{R,d}(q^{-3})`$ for the expectation of the pair count with witness, at phase radius $`1/(qN)`$. Exactly as in §2 the prime argument gives $`\mathcal C(V_N,V_N)=o(1)`$, a contradiction. This proves the upper bound on $`\rho`$ and completes the proof.

## 5. Finite checks

Run on Python 3.9 or later with assertions enabled.

```sh
python3 -IB check_orders.py
python3 -IB check_common.py
```

* [Order tests](check_orders.py) cover 3,600 weighted prime-power selections, 10,800 rounding estimates, 216,000 height triangles, 247,500 rescalings and 12,974 elections. They verify the shift action at 113,154 centers including 25,705 additional winners.
* [Common numerator tests](check_common.py) cover 3,528 windows and 38,808 coordinate slices. They check the invariant clipped count on 79,272 shift orbits together with the witness election and 602 three-label height comparisons.

These illustrate finite steps. The asymptotic estimates use the proofs above.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
