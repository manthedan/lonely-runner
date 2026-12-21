# Counting from both sides of twice the number of runners

**AI-assisted computational preprint for independent review, 16 December 2026.** The proof uses finite integer and rational certificates, with a separate handwritten limiting argument. It has no Lean verification.

## 1. Result

Let $`N`$ include the stationary observer and put $`C=7/3=2+c`$. Write

```math
D_N(V)=|\{t\in\mathbb R/\mathbb Z:\ \|tv\|>1/N\ (v\in V)\}|.
```

Take sets of at most $`N`$ distinct positive integer speeds with $`o(N)`$ outside $`[1,CN]`$. Assume $`D_N(V_N)\to0`$. Discard the outliers and take a subsequence with the positive-list limiting density $`F`$ of [the row tests, Section 4](../rows.md). It is a measurable function of the real position, all the $`p`$-adic labels and the extra Fourier coordinates.

**Theorem.** Suppose the coordinate in $`\mathbb Z_5`$ enters $`F`$ only through the indicator of divisibility by five. All other coordinates are unrestricted, including their joint dependence. Then on this subsequence

```math
\min_{g=1,2}|V_N\triangle g\{1,\ldots,N-1\}|=o(N).
```

In particular for $`N-1`$ speeds, all sufficiently late members of this subsequence have a time with clearance at least $`1/N`$. This follows by the [replacement theorem](../replacement.md), including the original unrestricted outliers.

[The previous result](../with-seven/) needed the additional restriction that the seven-adic dependence factor through the residue modulo seven. Here we allow all digits at seven. In fact we use no weighting theorem for powers of seven. We count upper denominators prime to seven and leave the others out of the final lower bound. It works because missing denominators **below** $`2N`$ force an interval of speeds that can be counted again **above** $`2N`$ by reflection. The remaining restriction at five is essential to the proof presented here. The full conjecture remains open in this work.

## 2. Quantities and conventions

Take finite quotients $`G=\mathbb Z/m`$ of the labels at primes at least seven, with the prime divisors of $`m`$ running from seven through a cutoff of at least 263 and $`m`$ eventually divisible by each fixed integer coprime to 30. Retain the indicator at five and retain exactly the other labels

```math
\mathcal X=\mathbb R\times\mathbb Z_2\times\mathbb Z_3\times K
```

in the notation of [the application](../application.md). Write $`U_6`$ for units at both two and three. Use product Lebesgue and normalized Haar measures.

Use the enlarged density $`B_m`$ of [the application, Section 5](../application.md) with these finite quotients, denoted by $`F_m`$ here. Explicitly, on each fiber above a retained label let $`\bar F`$ be the conditional mean of $`F`$. Use $`\min(1,\bar F+\varepsilon)`$ if the conditional probability of $`|F-\bar F|>\varepsilon`$ is below $`1/16`$, and one otherwise inside $`(0,C)`$. Use zero outside. The total excess mass is at most $`C\varepsilon+16\|F-\bar F\|_1/\varepsilon`$. This tends to zero by first refining at fixed $`\varepsilon`$, then sending $`\varepsilon`$ to zero. The hypothesis at five is used here.

Write $`M`$ for total mass of $`F_m`$, $`H`$ for three times its mass on $`2<v<C,\ v\in U_6`$, and

```math
D=3(1-M)+H.
```

Here $`v`$ denotes a speed position including its labels, with inequalities on its real coordinate. In these integrals one may first condition on a speed label in the finite quotient and at five. We call the corresponding value of $`D`$ the **price** of that label, retaining the constant three in every conditional price.

We use two probability spaces with the same set of labels $`(i,T)`$. For denominators we condition on $`U_6`$ and on being a unit at seven. The bit $`i`$ indicates divisibility by five, and $`T`$ is the set of divisors among the primes $`p\ge11`$ dividing $`m`$. Write $`\pi`$ for the law of $`(i,T)`$, with bit probabilities $`1/5`$ and $`1/p`$ independently. For speeds we will use the same law on $`(i,T)`$ conditional on being a unit at seven, and also other distributions specified below. Conditional on a mask the remaining finite digits are always uniform unless stated otherwise.

We consider denominators at $`2+d`$ and $`2-s`$, $`0<d,s<c`$, holding $`v=(i,T)`$ fixed. A gap means $`F_m<1`$. Let $`b_v\in[0,c]`$ be the essential infimum of $`s`$ over gaps below two on this denominator class. Use $`c`$ if none occur. Thus the full interval of length $`b_v`$ immediately below two has $`F_m=1`$ almost everywhere on this class. Let $`h_v(y)`$ be the integral through depth $`0<d<y`$ of mean upper occupancy $`F_m`$ conditional on the denominator class. In particular

```math
H\ge \alpha\,\mathbb E_\pi h_v(c),\qquad \alpha=6/7.
```

For each denominator bit $`i`$ choose a probability $`\beta_i`$ for the speed bit to equal one, with $`\beta_1=0`$, $`0\le\beta_0\le1/3`$. In the speed law at $`v=(i,T)`$ take this bit, use uniform labels at seven, and condition the speed mask at the tail primes $`p\ge11`$ to avoid $`T`$. Denote expectation over the resulting speed bit and tail mask by $`K_v`$. Write $`A_v`$ for the expectation of the price with this law including the uniform labels at seven. These choices can be made after observing the profiles.

## 3. The two estimates from the row tests

Here we state the inputs for the rest of the proof. [The row argument](rows.md) proves them, including transfer through the enlarged profiles. [The tail argument](tail.md) gives the numerical bound in (4).

* At a gap below two in class $`v`$,

```math
\frac52s\ \ge\ A_v+\alpha K_v\min(s,b). \tag{1}
```

Here $`b`$ in an expectation is evaluated at the sampled speed bit and tail mask. We retain only the speeds prime to seven in the second term.
* For any $`0\le x\le c`$ put

```math
\rho=\alpha/3=2/7,\quad t_v=(x-b_v)_+,\quad
P_v=A_v+\rho(x-K_vt),\quad
\phi(d)=d+\rho(x-d)_+.
```

At an upper gap in class $`v`$ we have

```math
\phi(d)\ge P_v. \tag{2}
```

We also have $`\phi(c)\ge P_v`$ without requiring a gap. In particular using $`x=0`$, $`i=0`$, $`T=\varnothing`$, $`\beta_0=1/5`$ gives $`D\le c`$.
* Put $`Q_v=h_v(c)+\rho(x-h_v(x))`$. For each fixed bit $`i`$,

```math
\mathbb E_T Q_{i,T}\ \ge\
P_{i,\varnothing}+\gamma\,
\mathbb E_T(P_{i,\varnothing}-P_{i,T})_+,
  \qquad \gamma=7/13. \tag{3}
```

More precisely the tail calculation, with $`T_{>p}=\{q\in T:q>p\}`$, gives

```math
\mathbb E_T (Q_{i,T}-P_{i,T})\ \ge\
  \frac{20}{13}\,\mathbb E_T\sum_{p\in T}
(P_{i,T_{>p}}-P_{i,T_{>p}\cup\{p\}})_+. \tag{4}
```

Indeed the sum dominates $`(P_{i,\varnothing}-P_{i,T})_+`$ by telescoping. All assertions about gaps are almost everywhere.

## 4. Choosing the probability at five

Suppose $`D>0`$ and divide the prices, widths, integrals and real length variables in (1)–(4) by $`D`$. Use the same letters, so $`D=1`$ and the rescaled cap satisfies $`c\ge1`$. Fix

```math
x=\frac{1}{5/2-\alpha}=\frac{14}{23},
  \qquad \bar t=\mathbb E_\pi t,\qquad P_*=1+\rho(x-\bar t).
```

In particular $`1\le P_*\le27/23`$.

Write $`Z_j`$ for the price averaged over speeds with bit $`j`$ at five and all other finite labels unrestricted, plus $`\rho(x-\mathbb E_T t_{j,T})`$. Thus

```math
P_*=\tfrac45 Z_0+\tfrac15 Z_1,\qquad
P_{i,\varnothing}=(1-\beta_i)Z_0+\beta_i Z_1.
```

Choose $`\beta_0=7/25`$ when $`Z_1\ge Z_0`$ and $`1/5`$ otherwise, always $`\beta_1=0`$. Then

```math
\mathbb E_i P_{i,\varnothing}\ge
  P_*+\gamma\,\mathbb E_i(P_*-P_{i,\varnothing})_+.
```

Indeed in the first case the two quantities above $`P_*`$ before multiplication by $`\gamma`$ are $`(3/125)(Z_1-Z_0)`$ and $`(1/25)(Z_1-Z_0)`$. In the second case both unconditioned tail prices are at least $`P_*`$. Put

```math
\delta_v=(P_*-P_v)_+,\qquad J=\mathbb E_\pi\delta_v.
```

By (3) and subadditivity of the positive part,

```math
\mathbb E_\pi Q_v\ge P_*+\gamma J. \tag{5}
```

## 5. How much of the lower interval can be missing?

We use

```math
K_v f\le r_v\,\mathbb E_\pi f\quad(f\ge0),\qquad
r_v\ge1,\qquad \mathbb E_\pi r_v\le L=1781/1250. \tag{6}
```

Take $`r_v`$ equal to $`\prod_{p\in T}p/(p-1)`$ times $`7/5`$ if $`i=0`$ or $`5/4`$ if $`i=1`$. The factors at five dominate the density ratios for both choices in Section 4. The mean multiplier from five is $`137/100`$. The remaining mean is at most

```math
\prod_{p\ge11}\left(1+\frac1{p(p-1)}\right)<26/25.
```

For example sum $`1/(p(p-1))`$ at the primes from 11 through 1000, add $`1/1000`$ for the remaining integers and bound the product by $`1/(1-\text{sum})`$. [The checker](check.py) verifies this with rational arithmetic.

When $`t_v>0`$, let $`s`$ approach $`b_v=x-t_v`$ in (1). Use
$`\min(b_v,b_w)=x-\max(t_v,t_w)`$. Since $`(5/2-\alpha)x=1`$, this gives

```math
\frac{t_v}{x}\le 1-A_v+\alpha K_v(t-t_v)_+
  \le \delta_v+\rho\bar t+ \rho K_v\big(3(t-t_v)_+-t\big). \tag{7}
```

The last inequality uses $`P_*-P_v=1-A_v-\rho\bar t+\rho K_v t`$.

Choose $`y\in[0,x]`$ by the equation

```math
R=\mathbb E_\pi (t-y)_+,\qquad
y=\rho x(\bar t+2R).
```

There is a solution by continuity, since $`\rho x<1`$. Where $`t_v>y`$, the last integrand in (7) is bounded by $`2(t-y)_+`$. By (6),

```math
(t_v-y)_+\le x\delta_v+2\rho x(r_v-1)R.
```

This also holds at the other labels. Averaging and using $`\bar t\le y+R`$ gives

```math
\bar t\le
  \frac{1+2\rho x}{1-\rho x}
  \frac{x}{1-2\rho x(L-1)} J
  =\frac{271250}{232769}J. \tag{8}
```

This comparison uses one common cutoff $`y`$. Bounding each conditional expectation by the entire mean loss before making the cutoff would weaken (8).

## 6. The contradiction

By (2), the upper interval is full wherever $`\phi(d)<P_v`$. Thus

```math
x-h_v(x)\le \frac{x}{1-\rho x}\delta_v. \tag{9}
```

Indeed the left side is at most $`x`$ if $`P_v\le\rho x`$, at most $`(x-P_v)/(1-\rho)`$ if $`\rho x\le P_v\le x`$, and zero above $`x`$. Compare with the right side at the endpoints, using $`P_*\ge1`$.

Combining (5), (8), (9) and $`Q_v=h_v(c)+\rho(x-h_v(x))`$ yields

```math
\mathbb E_\pi h_v(c)\ge
  1+\rho x+\left(\frac7{13}-\frac{126504}{232769}\right)J.
```

Here the subtracted coefficient is $`\rho(271250/232769+x/(1-\rho x))`$. For $`J\le1`$ the last lower bound exceeds $`7/6+1/500`$. For $`J\ge1`$, just use (5), $`P_*\ge1`$ and $`x-h_v(x)\le x`$, obtaining at least $`1+7/13-\rho x`$, also larger. Undoing the scaling gives

```math
H\ge (1+3/1750)D \quad\text{if }D>0. \tag{10}
```

Now let $`m`$ refine and $`\varepsilon`$ tend to zero as in Section 2. The limiting profile has mass at most one, so its limiting $`D`$ is at least its limiting $`H\ge0`$. By (10) both are zero and the limiting mass is one.

If stability failed we could pass to a subsequence staying a fixed normalized distance from both templates. The retained lists then have size $`N-o(N)`$ and can be adjusted to size $`N-1`$ inside the height by inserting or deleting $`o(N)`$ speeds, changing $`D_N`$ by at most $`o(1)`$. By [the branching theorem, Theorem 2](../branching.md), on a further subsequence there is a fixed $`\xi>0`$ such that almost all denominators with

```math
2<q/N<2+\xi,\qquad 1-\varphi(q)/q<\xi
```

are present. Here and above almost all on this scale allows $`o(N)`$ exceptions. There are $`\gg_\xi N`$ such denominators in $`U_6`$. Avoid all primes up to a sufficiently large fixed cutoff and use Markov's inequality on the sum of $`1/p`$ over larger prime divisors, whose conditional limiting mean is at most the sum of their reciprocal squares. This last estimate follows by fixed progression counts and an $`O(\log N/N)`$ error before conditioning. Thus the limiting $`H`$ is positive, a contradiction. Restoring the outliers proves the result.

## Verification

[The two row counts](rows.md) and [the estimates at the tail primes](tail.md) are part of the proof. Run `python3 -IB check.py` here with Python 3 and a C++ compiler. The program checks the arithmetic and finite potentials. It does not check the limiting arguments.

For parallel checks use `python3 -IB check.py --workers 4`. The tables use only exact integer comparisons, and the allocation uses rational arithmetic. Code is covered by the [repository license](../../../../LICENSE). The license excludes the written mathematics.
