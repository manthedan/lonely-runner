# Signed sums along a small family of rational arcs

## 1. Statement and scale

Use $`N^\delta\le H\le N^{1-\delta}`$ for fixed $`0<\delta<.1`$. Write $`\lesssim`$ for bounds up to $`N^{o(1)}`$. Fix $`0<p<\delta/10^5`$ and write $`P=N^{p+o(1)}`$, $`M=H/P`$. Let $`d=H N^{o(1)}`$ be integral. Use weights $`f(u)\lesssim1`$ supported at integers $`u\in(Nh/2,Nh]`$, $`h^{\pm1}\lesssim1`$. Weights can be complex with these magnitude bounds. Write

```math
F(\alpha)=\frac1N\sum_u f(u)e(u\alpha),\qquad
G(\alpha)=\sum_{m\ge1}\psi(m/M)F(m\alpha),
```

where $`\psi`$ lies in a bounded family of smooth functions of compact support in $`(0,\infty)`$. Allow additional exclusions $`(m,b)=1`$ for polynomially bounded $`b`$ and assume $`(m u,d)=1`$ on the two supports. For primes $`P\le\pi\le2P`$ coprime to $`d`$ take arbitrary weights $`|a_\pi|\lesssim1`$ independent of the rational arc.

Use any family of positive integers $`q`$ with parameters $`U_q\ge1`$ satisfying

```math
\sum_{q} q U_q\lesssim H. \tag{1}
```

For $`s=d q`$, $`c\in(\mathbb Z/s)^\times`$ put

```math
G_q(c,t)= G(c/s+t/(N h M)),\qquad
B_q(c,t)=\sum_{\pi\nmid s}
a_\pi G_q(\pi c,t\pi/P).
```

**Proposition.** There is a fixed $`\xi>0`$ such that

```math
\sum_q\sum_{c\in(\mathbb Z/s)^\times}
\int_{|t|\le U_q}|B_q(c,t)|\,dt
  \ll H^2 N^{-\xi}. \tag{2}
```

Here and below unit groups use counting measure. In particular (2) rules out magnitude $`\gtrsim1`$ on a set of combined measure $`\gtrsim H^2`$.

It suffices to consider one dyadic choice $`q\asymp Q`$, $`U_q\asymp U`$, with $`T=Q U`$. The number of choices of $`q`$ is

```math
\lesssim \min(Q,H/T).
```

Write $`\alpha_0=H/N`$, so $`P^3\alpha_0\le N^{-\delta/2}`$ for large $`N`$. By the divisor bound applied to $`m u`$,

```math
\int |G|^2\lesssim M/N. \tag{3}
```

We use Cauchy on the target sets of total measure $`\lesssim d\sum q U_q\lesssim H^2`$, except on an overlap removed in §2.

## 2. Removing overlap

Multiply each $`G_q`$ by a smooth cutoff in $`t/U`$, equal to one for $`|t|\le4U`$ and supported in $`|t|\le8U`$. The resulting functions agree with the inputs needed for (2). Their arguments $`\theta=c/s+t/(NhM)`$ are disjoint for different $`c`$ at fixed $`q`$, since $`s U\lesssim H^2\ll Nh M`$ with a power gap. For $`y=d\theta`$ these inputs require $`y`$ to be within

```math
W=8d U/(Nh M)
```

of a reduced fraction with denominator $`q`$. Use arcs twice this width to define multiplicity $`D(y)`$ among all these reduced fractions at all $`q`$ in the dyadic choice.

For each fixed $`q`$, delete the overlap in $`G_q`$ by multiplying by smooth factors in $`y`$ that vanish within $`W`$ of a reduced fraction at another denominator and are one outside its arc of width $`2W`$. Use factors in $`[0,1]`$ and call the resulting input $`G_q^\circ`$. All fixed derivatives of the cutoffs are polynomially bounded. The nonzero inputs are now disjoint on the original circle and

```math
\sum_q\|G_q^\circ\|_2^2\lesssim M^2 \tag{4}
```

by (3), changing variables at each $`c`$.

We record two bounds on the overlap. First

```math
\int D(y)(D(y)-1)\,dy\lesssim(P\alpha_0)^2.
```

Indeed for two denominators $`q,r`$ the number of pairs of distinct fractions within $`4W`$ is $`O(q r W)`$. Their nonzero numerator differences after multiplying by $`q r`$ are divisible by $`(q,r)`$ and each allows at most $`(q,r)`$ pairs. Here and in the sequel one may take differences modulo the circle. Fractions of the same denominator are separated, and summing the bound times the arc width gives the claim by (1). The sum of the input $`L^1`$ norms deleted is at most

```math
\lesssim NM \|G\|_2 \left(\int D^2\mathbf1_{D\ge2}\right)^{1/2}
  \lesssim H^2 \sqrt{M/N}.
```

Multiplying by $`P`$ for all prime choices still gives $`\lesssim H^2\sqrt{P\alpha_0}`$, negligible for (2).

Second, for any choice of one multiplicative character $`\chi_q`$ modulo $`s`$ per $`q`$, the projections of the deleted parts satisfy

```math
\sum_q\int |(G_q-G_q^\circ)_{\chi_q}(t)|^2\,dt
  \lesssim P\alpha_0 M^2, \tag{5}
```

where $`G_q`$ here carries the input cutoff and the subscript denotes the coefficient against the normalized character $`\chi_q/\sqrt{\varphi(s)}`$. For fixed $`q,t`$, $`|t|\le8U`$, let $`y_c=d(c/s+t/(Nh M))`$. The same difference count gives

```math
\sum_c D(y_c)\mathbf1_{D(y_c)\ge2}
  \lesssim d\sum_{r\ne q}q r W
  \lesssim s P\alpha_0.
```

Each relevant base fraction occurs at most $`d`$ times. Cauchy with weights $`D(y_c)`$ now bounds the squared coefficient at $`q,t`$ by

```math
\lesssim P\alpha_0\sum_c |G_q(c,t)|^2/D(y_c).
```

After integration and change of variables back to $`\theta`$, the factors $`1/D`$ ensure that the same point costs at most once. This proves (5) by (3).

## 3. Few large prime multipliers

Use character coordinates and on each half-line $`t=\pm e^z`$ use the isometry with factor $`e^{z/2}`$, followed by Fourier transform in $`z`$. On the resulting frequency $`\lambda`$ the multiplier for the operator in (2), up to conjugation or Fourier sign convention, is

```math
L_\chi(\lambda)=\sum_{\pi\nmid s}
a_\pi(\pi/P)^{-1/2+i\lambda}\chi(\pi).
```

Use $`G_q^\circ`$ in this step. All $`|\lambda|>N^A`$ cost a negligible power by (4) and the first derivative bound, for sufficiently large fixed $`A`$. Indeed differentiation in $`z`$ corresponds to $`1/2+t\partial_t`$ before taking Fourier transform, and all quantities defining the cutoffs, arguments and sums are polynomial in $`N`$. The trivial bound for $`L_\chi`$ is $`\lesssim P`$.

For any small $`\omega>0`$, at most $`\lesssim N^{2j_0\omega}`$ characters at each $`q`$ have

```math
\sup_{|\lambda|\le N^A}|L_\chi(\lambda)|
  >P N^{-\omega}, \tag{6}
```

where $`j_0`$ is fixed sufficiently large depending on $`A,p`$. To see this raise to power $`j_0`$ so the Dirichlet polynomial has length $`L=P^{j_0}\gg s N^A`$. Its coefficients and those after one $`\lambda`$ derivative are subpower by unique factorization and bounded ratios of primes to $`P`$. For a polynomial $`\sum_{l\asymp L} b_l\chi(l)(l/L)^{i\lambda}`$ the integral of its squared modulus on $`[-2N^A,2N^A]`$ summed over characters modulo $`s`$ is

```math
\lesssim (s N^A+L)\sum_l |b_l|^2.
```

Indeed orthogonality requires $`l\equiv l'\bmod s`$ on units. The integral for distinct arguments is $`O(L/|l-l'|)`$, with row sum over these congruent arguments $`O((L/s)\log L)`$ before the character factor. This proves the inequality, and applied also to the derivative it controls the supremum by the one-dimensional Sobolev inequality. Dividing the resulting bound $`\lesssim L^2`$ by the threshold raised to $`2j_0`$ proves the claim.

All characters outside (6) now give total output square
$`\lesssim H^2 N^{-2\omega}`$ by (4). For the exceptional characters we may use (5) to restore the full input on each arc with its cutoff, at output square cost $`\lesssim H^2 P\alpha_0 N^{2j_0\omega}`$. We prove next that for any one choice $`\chi_q`$ per $`q`$,

```math
P^2\sum_q\|(G_q)_{\chi_q}\|_2^2
  \lesssim H^2 N^{-2p}. \tag{7}
```

Taking $`2j_0\omega<p`$ will finish (2).

## 4. A character coefficient

Fix $`q`$, put $`s=d q`$ and $`\chi=\chi_q`$. Split the labels by $`k=(u,s)`$ and multipliers by $`e=(m,s/k)`$. These divisors have subpower many choices. In particular

```math
k\mid q,\qquad e\mid q,\qquad k e\mid q
```

by coprimality with $`d`$. Write $`u=k v`$, $`m=e n`$. For each unit $`c`$ the phase at $`c/s`$ is $`\mathrm e(c v n/s')`$ with $`s'=s/(k e)`$ and $`(v n,s')=1`$. Its character coefficient vanishes unless $`\chi`$ is induced from a character modulo $`s'`$. Otherwise it is a fixed factor of magnitude $`\lesssim\sqrt{k e}`$ times $`\chi'(v)\chi'(n)`$, where $`\chi'`$ denotes the inducing primitive character, of conductor $`b_\chi\mid s'`$. This follows by summing first on the fibers of $`U_s\to U_{s'}`$ and applying the primitive Gauss sum bound after expanding any extra unit restrictions. More explicitly the sum on $`U_{s'}`$ against the conjugate of the induced character with additive frequency one is bounded by $`\sqrt{b_\chi}`$, since in the Möbius expansion on extra primes only a quotient of length exactly $`b_\chi`$ can survive.

Let

```math
Z_{k,q}(t)=\frac1N
\sum_{\substack{u=k v\\(v,s/k)=1}}
f(u)\chi'(v)\mathrm e(t u/(Nh)).
```

The integral over $`|t|\ll U`$ of $`|Z_{k,q}|^2+|\partial_t Z_{k,q}|^2`$ is $`\lesssim k^{-2}`$ by Parseval over one period $`Nh/k`$. Indeed $`kU\lesssim H`$ is smaller than $`Nh`$ by a power. This integral will be denoted by $`\mathcal E_{k,q}`$ with a fixed enlargement to include all needed arguments. The derivative only inserts a bounded factor.

For principal $`\chi`$ the Gauss coefficient bound improves to $`\lesssim k e/\sqrt{s}`$ by the Ramanujan sum. Thus by the triangle inequality on the $`O(M/e)`$ terms, with dilations in $`t`$ bounded above and below, each such part has squared norm

```math
\lesssim (k e)^2 M^2 \mathcal E_{k,q}/(s e^2)
  \lesssim M^2/s.
```

Summing over $`q`$ and multiplying by $`P^2`$ gives $`\lesssim H`$, enough for (7).

For nonprincipal $`\chi`$, the character estimate yields squared norm

```math
\lesssim k M (b_\chi U)^{1/3}\mathcal E_{k,q}
  \lesssim M (H T)^{1/3} k^{-4/3}e^{-1/3}. \tag{8}
```

Indeed in each part the input $`Z_{k,q}`$ is sampled at $`t n/(M/e)`$ with the smooth weights $`\psi(n/(M/e))`$ times $`\chi'(n)`$ and unit restrictions. The Mellin operator proof in [Signed §2](../grid-fibers/signed.md#2-the-operator) applies without any condition on $`N`$.

For completeness the multiplier on the logarithmic line is bounded by

```math
\lesssim \sqrt{M/e}\,(b_\chi U)^{1/6}
(1+|\lambda|/U).
```

Expand the unit conditions by divisors, drop the terms forbidden by the primitive character, and use [the character estimate](../prime-window/operator.md#3-a-character-estimate) at lengths at most $`M/e`$, after Mellin inversion of the smooth test. This permits any fixed positive loss tending to zero in (8). There is no principal pole. One derivative of the input with a smooth cutoff in $`t/U`$ absorbs the last factor by Plancherel. Including the squared Gauss coefficient $`O(N^{o(1)} k e)`$ gives the first bound in (8), and the second follows from $`b_\chi\le s/(k e)`$.

## 5. The critical denominator range

The cost from (8), after the factor $`P^2`$ in (7), is

```math
\lesssim P H (H T)^{1/3}\min(Q,H/T)
  \lesssim P H^2. \tag{9}
```

The last bound is largest at $`T=H^{1/2}`$ since $`Q\le T`$. For (7) we are therefore done unless

```math
\begin{gathered}
H^{1/2}N^{-12p}\le Q\le T\le H^{1/2}N^{12p},\\
k e\le N^{24p},\qquad b_\chi\ge s N^{-24p}.
\end{gathered} \tag{10}
```

Indeed outside the first line one saves at least $`N^{8p}`$ from (9). Outside the second line the same saving follows from the respective bounds in (8).

In (10), all $`U\lesssim N^{24p}`$. At fixed $`k,t`$ the sums defining $`Z_{k,q}`$ are inner products with vectors

```math
N^{-1/2}\mathbf1_{(v,s/k)=1}\overline{\chi'(v)}
```

on the integer band $`u=k v`$, using a common input of norm $`\lesssim1`$. The derivative uses the same vectors. For two different inducing primitive characters, the absolute inner product is

```math
\lesssim N^{-1}\sqrt{\operatorname{lcm}(s_1,s_2)}
  \lesssim H N^{12p-1}.
```

To verify the first bound expand any coprimality restrictions by divisors. The product of the first primitive character with the conjugate of the second induces a nonprincipal primitive character of conductor dividing $`\operatorname{lcm}(s_1,s_2)`$. For its sums over intervals, completion modulo its conductor bounds the absolute value by the square root of that conductor times a logarithmic factor, using the primitive Gauss sum and the harmonic series for the nonzero frequencies. The divisibility expansion shortens the interval without changing this bound. The second bound uses the common factor $`d`$ of the two moduli.

For any one inducing character with conductor $`b_\chi`$, (10) permits $`\lesssim N^{24p}`$ choices of $`s`$ since $`s/b_\chi\le N^{24p}`$. Thus the absolute row sums in the Gram matrix are

```math
\lesssim N^{24p}+ Q H N^{12p-1}.
```

By the Gram bound and integration over $`|t|\ll U`$, for fixed $`k`$ we have

```math
\sum_q \mathcal E_{k,q}
  \lesssim N^{24p}(N^{24p}+ Q H N^{12p-1}).
```

There are at most $`N^{24p}`$ choices of $`k`$ and subpower many choices of $`e`$ at a given $`k,q`$. In the first estimate of (8) use $`k\le N^{24p}`$. The total cost in (7) on (10) is at most

```math
\lesssim P H (H T)^{1/3} N^{72p}
(N^{24p}+Q H N^{12p-1}).
```

This is $`\lesssim H^2 N^{-2p}`$ by $`N^\delta\le H\le N^{1-\delta}`$, (10) and $`p<\delta/10^5`$. This proves (7), and thus (2).
