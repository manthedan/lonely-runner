# A weighted family of inputs

[Main results and proof index](README.md)

## 1. Narrow windows and cuts

Suppose (2) occurs with probability bounded below along a subsequence. Fix $`\delta_1>0`$ small and then $`\theta>0`$ sufficiently small that $`2\theta+2\delta_1<\sigma/4`$ and $`2\theta<\delta_1/40`$ in terms of (5). Fix $`D>1/\delta_1`$. Use the setup of [Divisor Scales, Inputs §§1–2](../divisor-scales/inputs.md#1-choosing-inputs) through its choice of good marked orbits, with test (2) here in place of that result's hypothesis. The test is unchanged by the same projection since it uses labels, normal and $`p`$. We record the precise choices.

Order $`x\ge y`$, interchanging prescriptions accordingly. Set

```math
H_*=\log\log P_N,\quad U=H_*,\quad
\gamma=(x,y),\quad X=x/\gamma,\quad Y_0=y/\gamma,\quad W_s=sX/N.
```

We may take $`P_N\le L^2`$ and use $`p`$ defined as the largest prime factor of $`f`$ at most $`L^2`$, both at ordinary width and in the projected test. All factors of $`f`$ above $`L^2`$ exceed $`N^{\kappa(1-\delta)}`$. Keep

```math
u\le\exp(L^{1/2000}),\qquad p\nmid XY_0,\qquad
k_0=(a,b)\le K_0,\qquad c=uf,
```

with $`K_0`$ a sufficiently large fixed integer. In particular all primes dividing $`u`$ have log-log at most $`B/4`$.

Take a sufficiently small fixed $`\lambda>0`$, let $`C_2>10/\lambda^2`$ and fix $`C_1>\max(C_2,10/\lambda)`$. At the narrow radius $`s/N`$ in (4), with $`J=D_{xy}`$ on that input, use [Last Prime, Input §3](../last-prime/input.md#3-keeping-a-narrow-input) including

```math
\lambda W_s\le |J|\le2 W_s,\quad |J|\le 2T N^A,\quad
|zt-n_z|\ge\lambda s/N,\quad R_{C_1s}\le K
```

for a large fixed $`K`$. Use its block and divisor tests (3)–(4) with $`h_0\to\infty`$ dyadic and $`h_0=o(\log\log\log H_*)`$. Keep at least $`B`$ prime choices $`R\mid d`$ with $`4B\le\log\log R<8B`$ at this radius.

Use also the first two [pair deletions of Late Primes](../late-primes/state.md#1-pair-deletions) at all primes of log-log at least $`h_0`$. As in Divisor Scales, exclude any two hits at distinct centers divisible at such a prime, and any hit divisible at $`r^2`$ with $`r\ge U`$ prime. Divisibility of a hit here requires divisibility of both label and numerator. Finally require

```math
\sum_{r\mid u,\ r\ge U}1/r=o(1),\qquad
\sum_{r\mid u,\ r\ge P_N}(\log r)/r\le P_N^{-c_0},
  \qquad \sum_{r\mid J,\ r\ge U}1/r=o(1) \tag{7}
```

with uniform bounds, $`c_0>0`$ fixed sufficiently small. The second estimate uses the same averaged irregularity bound as [there](../divisor-scales/inputs.md#1-choosing-inputs), summing $`O((\log r)r^{-1-c})`$ and using Markov. The third follows from the individual-pair displacement estimate.

We have a positive lower bound for the mass of valid triples under

```math
\frac1B\sum_Q Q^{-1}s^{-2}dt
```

summed over ordered triples. Its restriction to $`R_{C_1s}\le K`$ has bounded mass by the pair estimate. All cuts below are on this averaged measure until the final choice of $`Q`$.

## 2. Orbits and a conditional count

Use [Stable Orbits, Theorem 2](../stable-orbits/README.md#1-two-results) on the ordered triples at $`s/N`$ with the above $`U,B`$. For each triple the variables available on the marked orbit are independent bits at primes

```math
\mathcal R_0=\{r\ge U:\ \log\log r\le B/4,\quad
1\le v_r(z)\le e_r:=\min(v_r(x),v_r(y)),\quad r\nmid D_{xz}\}.
```

Here $`e_r`$ denotes the indicated minimum regardless of membership. At each $`r`$ there is a uniform unit and a uniform nonunit mark for $`n_z\bmod r^{v_r(z)}`$. The latter is used exactly on activation of the bit, of probability $`1/r`$. These coordinates amount to shifts by multiples of $`r^{-v_r(z)}`$, preserving labels, errors, displacements and the normal.

Pass to the restriction of the lifted measure to good marked orbits there, with a fixed sufficiently small probability threshold. This loses arbitrarily little valid mass. The full measure on these marked orbits, integrating all bit choices without any count or selection constraint, is bounded on average. We may suppose it is bounded by a fixed large constant at every $`Q`$ we use, by [the selection in Divisor Scales](../divisor-scales/inputs.md#2-the-orbit-restriction). The same argument allows requiring $`\mathcal E_s R_s^{1/10}\ll1`$. Since $`u,J`$ are fixed on each orbit, by (7) remove activations at any primes dividing $`u J`$ from the valid inputs at cost $`o(1)`$. Indeed on an orbit with any valid input the sum of their bit probabilities is uniformly $`o(1)`$.

At a triple form

```math
\mathcal D=\{r\in\mathcal R_0\cap\mathcal T:
v_r(z)=e_r,\ r\nmid J,\quad\log r\ge(\log\log p)^D\}.
```

We will pay for primes below this additional threshold by a direct count. The set $`\mathcal D`$ is fixed on each marked orbit, since the prescription depends only on $`x,y,\lambda_*`$. Let $`C_z`$ be the number of labels $`w\le C_2 z`$ in the list with $`z\mid w n_z`$. Every valid input has $`C_z\le K`$ because all these labels hit at radius $`C_1s/N`$.

After fixing the marked orbit and all bits outside $`\mathcal D`$, require that $`C_z\le K`$ have probability at least $`\tau`$ over the remaining bits, where $`\tau>0`$ is sufficiently small and fixed. On the discarded fibers the actual valid inputs thus have mass at most $`\tau`$ times the full marked measure, so this preserves positive mass. Equivalently for later use, replacing every activated valuation at $`r\in\mathcal D`$ by exactly one in the gcd $`(z,n_z)`$, this conditional test still holds, since the count is increasing in the gcd under divisibility. Thus the test with valuation one depends only on the labels and gcd factors away from $`\mathcal D`$.

## 3. Changing the selected times

For each $`r\in\mathcal D`$ in increasing order, if the current bit is active turn it off by the corresponding shift. Thus in the full unmarked sampling kernel an actual nonunit residue is sent to a uniform unit residue, and an actual unit is unchanged. The restriction to good marked orbits and the further tests can only decrease the transported measure relative to this unrestricted kernel applied to the measure on all triples.

All three labels remain hits at the same errors and centers up to common translation. The pair deletions persist since the shifts occur only at primes not dividing $`J`$ and changes preserve all other numerator coordinates modulo the corresponding label powers. In particular at changed primes the two anchor hits cannot both be divisible since $`J`$ is a unit. The label $`z`$ now has unit numerator there. Keep the original square exclusion for $`z`$ and the two-divisible exclusions among the three labels. No square restriction on the individual anchor hits is needed hereafter.

Stop and discard on first failure of $`R_{C_1s}\le K`$. This costs $`o(1)`$. In fact the unrestricted density at fixed labels after all changes through $`r`$ is at most

```math
\prod_{\substack{q\in\mathcal D\\q\le r}}(1-1/q)^{-1}
  \ll\log r
```

times the unweighted measure of the triples by independence and Mertens. Restricting to an actual change at $`r`$ gives a further factor $`1/r`$ since a uniform residue previously had probability $`1/r`$ of being active.

At a failure all hits on labels of level at least $`e_r`$ were already present, so at most $`K`$ such hits occur. A new lower hit gives irregularity at $`r`$ at width $`C_1s`$, either different levels at one center or three centers with just one minimum. For each distinguished pair of centers at most $`K^3`$ choices of the high triple need counting. The [averaged estimate (9)](../last-prime/average.md#2-irregularity) with fixed enlarged widths therefore bounds the loss by

```math
O_K\Big(\sum_{r\ge U}(\log r)r^{-1-c}\Big)=o(1).
```

Here and below one may use its proof up to $`\exp(\exp(B/4))`$, because the enlarged denominators for its moment estimate still have log-log between $`B/2`$ and $`16B`$, as in [Stable Orbits, Windows](../stable-orbits/windows.md).

Choose now one $`Q`$ keeping positive normalized mass. Use the surviving image measure on individual triples, including their transported times. Its mass is bounded above and below by positive constants. Relative to $`s^{-2}dt`$ for each ordered triple it has density at most

```math
W_z\,1_{\{r\nmid n_z\text{ at every }r\in\mathcal D\}},
  \qquad W_z=\prod_{r\in\mathcal D}(1-1/r)^{-1}\ll(\log p)^{1/4}. \tag{8}
```

The last bound uses (2).

In short, these weighted inputs retain the count cutoff, the arithmetic tests and the conditional test with valuation one. They have no activations in $`\mathcal R_0`$ at primes in $`\mathcal T`$ with $`\log r\ge(\log\log p)^D`$. Indeed the primes there outside $`\mathcal D`$ divide $`uJ`$. Conditions depending only on orbit data and on bits outside $`\mathcal D`$ can be estimated on the original good marked measure at this $`Q`$, with no factor $`W_z`$.
