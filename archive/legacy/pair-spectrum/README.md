# A spectrum of relation heights at a common pair of speeds

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

In an almost cover with small additive energy we count the relation heights that can occur at each fixed pair of speeds. The relevant relation has three coefficients of the same power order. At sufficiently high reduced pair heights, each is a prime times a subpower integer. We bound the weight at each of these primes by the reciprocal prime times the two winning fractions and the two tested lengths. A second displacement of shortened intervals gives enough weight to require a positive range of exponents at many common pairs.

## 1. Consequences for almost covers

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds of arbitrary size. Write

```math
p_N(V)=\Pr_{t\bmod1}\{\|vt\|>1/N\ \text{for every }v\in V\},\qquad
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)}
```

at uniform time, and $`E(V)`$ for the number of ordered solutions of $`a+b=c+d`$ in $`V`$. Assume

```math
p_N(V)=o(1),\qquad E(V)=o(N^3).
```

**Theorem 1.** For ordered distinct pairs we have

```math
\begin{aligned}
  \liminf_{N\to\infty} N^{-2}\#\{(x,y):H(x,y)<N^{2.6987}\}&\ge0.00042,\\
  \liminf_{N\to\infty} N^{-2}\#\{(x,y):H(x,y)<N^{2.69898}\}&\ge0.004.
\end{aligned}
```

The two constants use different estimates for the ratio of the reduced triple exponent to the relation exponent.

Use $`P^+(u)`$ for the largest prime factor of $`u>1`$. For a triple write

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)},\qquad
a x+b y+c z=0,\qquad M=\max(|a|,|b|,|c|),
```

where the relation is primitive, has no zero entries and is taken up to overall sign.

**Theorem 2.** Suppose in addition that

```math
\#\{(x,y):H(x,y)<L_N\}=o(N^2)
  \qquad\text{for some }L_N=N^{5/2+o(1)}.
```

There is an absolute $`\eta>0`$ such that, for at least $`0.0008N^2`$ ordered pairs $`x,y`$ eventually, one can find a set of primes $`\mathcal P_{xy}`$ with

```math
\sum_{p\in\mathcal P_{xy}}\frac1p\ge0.014.
```

For each of these primes there is a third speed $`z`$ giving a triple of distinct labels with

```math
\begin{gathered}
D\ge L_N,\qquad H(x,y),H(x,z),H(y,z)=D N^{o(1)},\\
p=P^+(|c|),\qquad
P^+(|a|),P^+(|b|),p=M N^{o(1)},\\
  \frac{\log_N D-1}2-o(1)\le\log_N p\le1-\eta+o(1).
\end{gathered}
```

All errors are uniform and the third labels at a pair for different primes are distinct. Indeed there is only one such primitive relation on a given triple by the cross product bound $`D\le 2M_1 M_2`$ for two independent relations.

In particular, for any fixed number of exponent intervals at each such pair covering all its $`\log_N M`$, the union intersected with $`[3/4,1]`$ has logarithmic length at least $`0.014-o(1)`$, using length $`\int du/u`$ on the exponent axis. Enlarge the intervals by the uniform $`o(1)`$ needed for the $`\log_N p`$ and apply [Mertens' reciprocal prime estimate](../prime-cells/raw.md#3-counting-displacements). The estimate is uniform on subintervals of $`[0.7,1.1]`$ by monotonicity and a fixed mesh, followed by mesh refinement.

## 2. The score argument

Apply the [fixed-height reduction](../fixed-height/README.md) to get an almost-covering sublist which after dividing by one integer has polynomially bounded speeds. Its energy remains $`o(N^3)`$, so no grid $`g[1,CN]`$ at any fixed $`C`$ contains a positive proportion, by Cauchy–Schwarz on sums in the grid. Apply the deletion in [Scale mass, Theorem 1](../scale-mass/README.md) to obtain a further list $`U`$ with only $`o_L(N^2)`$ pairs of height at most $`LN`$ for every fixed $`L`$. This keeps almost coverage, since the discarded winning intervals had total length $`o(1)`$. Elect within $`U`$. We keep the original $`N`$ throughout, and every resulting pair or triple statement transfers to $`V`$ by multiplying back. We do not need equality of winning fractions under restoration.

Take the shortened intervals, mean $`h`$, raw mean $`K`$ and capped cubic of [Turnover](turnover.md). We have $`h\le K\le1.65`$. By (4) there, the score of the cubic has integral sum at least

```math
K^3+8\max\{0.030875,\ 0.00168+0.0138 h^2,\
0.016+0.00685 h^2\}-o(1).
```

Clip the score at full count $`B`$ and use [the extraction and prime bound](spectrum.md), with cut $`L_N`$ as in Theorem 2 or $`N^{5/2}`$ in Theorem 1. Keep $`B`$ fixed, then let it tend to infinity. Equivalently choose $`B`$ tending to infinity slowly enough by diagonalization that all $`o(1)`$ errors still vanish. The uniform bounds in (7), (11), (12) there persist by the same choice, with $`\xi=7/10`$ and absolute $`\eta`$. Write $`w`$ for the resulting weights on $`U`$ and set

```math
b_1=2.6987,\quad b_2=2.69898,\qquad
e_1=0.0138,\quad e_2=0.00685.
```

In Theorem 1, for either $`i=1,2`$, charge triples below the extraction cut and those retained with $`D<N^{b_i}`$ to the ordered pair of their first two labels. These are disjoint sets of triples and each has $`H(x,y)\le D<N^{b_i}`$. Hence the total score integral here is at most

```math
\frac{32}{N^2}\#\{(x,y)\in U^2:x\ne y,\ H(x,y)<N^{b_i}\}
```

by the pointwise cap eight and distinct-center pair probability at most $`4/N^2`$.

For the retained triples with $`D\ge N^{b_i}`$, (11) and [the two schedule ratios](schedule.md) place all opposite primes in a range of reciprocal sum $`\le e_i+o(1)`$ by (14) and Mertens' estimate. Thus (12) gives

```math
\sum_{D\ge N^{b_i}}\int S'(x,y,z;t)\,dt
  =\frac8{N^2}\sum_{D\ge N^{b_i}} w(x,y,z)
  \le8 h^2 e_i+o(1).
```

Insert both bounds in (6) and compare with the lower bound. The low-pair proportions in the two cases are at least $`8\cdot 0.00168/32-o(1)`$ and $`8\cdot 0.016/32-o(1)`$ respectively. This proves Theorem 1.

## 3. Many primes for the same labels

Under the additional hypothesis of Theorem 2 the triples below the cut cost $`o(1)`$, again by their first two labels. Thus

```math
\sum_{x,y,z}w(x,y,z)\ge
  (0.00168+0.0138 h^2-o(1))N^2.
```

For each pair consider all primes $`p`$ with a positive completion weight at $`p_c=p`$. By (11) their exponents lie in $`[3/4-o(1),1+o(1)]`$, so their reciprocal sum is at most $`\log(4/3)+o(1)<0.288`$. Discard primes at which

```math
\sum_{z:p_c=p}w(x,y,z)<10^{-4}/p,
```

leaving $`\mathcal P_{xy}`$. We may discard them separately at the first pair only. The cost is at most $`0.0000288 N^2`$.

All pairs whose remaining reciprocal sum is below $`0.014`$ together contribute at most $`(0.014 h^2+o(1))N^2`$ by (12). Thus the other pairs retain at least

```math
(0.00168-0.0000288-0.0002\cdot1.65^2-o(1))N^2
```

weight. Each carries at most $`4\cdot0.288+o(1)`$, also by (12). This proves the claimed number of pairs, with (11) giving the remaining assertions.

The result does not handle an unrestricted almost cover of positive normalized energy, or establish the conjecture.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_turnover.py
python3 -IB check_spectrum.py
```

The [first check](check_turnover.py) certifies the integer inequalities for the second displacement and the lower bound (4). The [second](check_spectrum.py) verifies the schedule cutoffs and the numerical margins. It also tests the individual-prime comparison at finite pairs by direct integration over their center differences.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
