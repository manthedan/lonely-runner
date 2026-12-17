# A growing Fourier direction forces concentration

[Main results and proof index](README.md)

This note has no restriction on the number of bounded prime factors. Symmetry is unnecessary.

## 1. Result

Let $`n\to\infty`$ be coprime to thirty. Suppose $`A\subseteq G=\mathbf Z/n`$ has density at least $`1/3-o(1)`$ and has $`o(n^2)`$ triples $`x,y,x+y\in A`$ with $`\gcd(x,y,n)=1`$. Suppose there is a character $`\chi`$ of order tending to infinity and

```math
\liminf |\widehat{1_A}(\chi)|\ge0.13
```

using normalized measure. Then $`A`$ has density $`1/3+o(1)`$ and ordinary triple density $`o(1)`$. Moreover there are surjective homomorphisms $`\psi:G\to\mathbf Z/m`$ with $`m\to\infty`$ such that $`A`$ differs by $`o(n)`$ points from the pullback of the open middle third $`I_m=\{j:m/3<j<2m/3\}`$.

The idea is to condition on a suitable connected quotient containing the chosen direction. Over each point we can average all the remaining labels by the [rank lemma](../coprime-thirds/rank.md). On the connected quotient the decreasing rearrangement then satisfies a simple three-variable inequality. A packing of quantiles shows a dichotomy between a binary profile and one with all Fourier coefficients small.

## 2. A connected rearrangement

Let $`L`$ be a compact connected metrizable abelian group. Suppose $`f:L\to[0,1]`$ is measurable of mean at least $`1/3`$, and with

```math
\ell(t)=\min(7t-1,(7t-1)/6)
```

we have

```math
\ell(f(x))+\ell(f(y))+\ell(f(x+y))\le1
```

almost everywhere. Put $`a=\Pr[f>1/7]`$. We prove

* If $`a<2/3`$, then $`f`$ is an indicator of measure $`1/3`$ up to a null set.
* If $`a\ge2/3`$, every nontrivial Fourier coefficient has magnitude strictly less than $`0.13`$.

Write $`v:(0,1)\to[0,1]`$ for the nonincreasing rearrangement of $`f`$, using right limits. Put

```math
z=\ell(v),\qquad h=z_+,\qquad s=1+\min(0,z),\qquad
7v=6h+s.
```

Then

```math
z(u)+z(v')+z(w)\le1\qquad
(u,v',w\in(0,1),\ u+v'+w\ge1). \tag{1}
```

In fact a strict violation gives three strict upper level sets with measures respectively greater than $`u,v',w`$ by right continuity. Three positive-measure sets in a connected compact abelian group with total measure above one have a positive measure of additive triples, by compact Kneser. To use that theorem for an almost-everywhere restriction, first remove null sets so that the triple restriction holds everywhere on the remaining sets. For almost every point in each of the last two sets its densities tend to one along a common sequence of shrinking identity neighborhoods, by continuity of translation in $`L^1`$ and a subsequence. Retain in the first set only shifts giving zero overlap. No surviving additive triple is possible. Now apply [compact Kneser, Griesmer, Proposition 1.1](https://arxiv.org/pdf/1112.6403#page=1) to the two input sets, using that a connected compact group has no proper open subgroup.

### The binary case

For $`0\le b\le\min(a,1/2)`$ put $`H_b=\int_0^b h`$. Using $`u=v'`$ and $`w=1-2u`$ in (1) gives

```math
\int_0^1 s\le1-4H_b+2b.
```

Indeed $`z(u)=h(u)`$ for $`u<b`$, and $`1-s(1-2u)\ge 2h(u)-1`$. If $`a\le1/3`$, take $`b=a`$ to get

```math
7/3\le 7\int_0^1 v\le1+2H_a+2a\le1+4a\le7/3.
```

Thus $`a=H_a=1/3`$, and equality in the bound for $`\int s`$ forces $`s`$ to vanish beyond $`1/3`$. This gives the assertion.

If $`1/3<a<2/3`$, put $`b=2/3-a`$ and $`l=a-b`$. The interval $`[b,a]`$ is centered at $`1/3`$. Three uniform marginals there can be coupled to sum to one. On the unit interval use $`t`$, $`t+1/2\bmod1`$ and $`3/2`$ minus their sum, then rescale. By (1),

```math
H_a-H_b\le l/3,\qquad
7/3\le7\int_0^1 v\le1+2H_b+2b+2l\le1+4b+2l=7/3.
```

But this forces $`h=1`$ almost everywhere on $`[0,b]`$, impossible by (1) using any such $`u>\max(0,1-2a)`$ and two quantiles just below $`a`$. This proves the first alternative.

### The Fourier estimate

If $`a\ge2/3`$, we have $`s=1`$ on $`[0,2/3)`$. Every nontrivial character of $`L`$ is uniform on the circle by connectedness. After rotating its phase, decreasing rearrangement bounds its Fourier magnitude by

```math
\int_0^1 v(t)\cos(\pi t)\,dt.
```

Indeed each upper level set of $`f`$ makes the largest contribution on an initial segment of the rearranged cosine. We give a short rational certificate for an upper bound strictly below $`0.13`$.

Use $`N=36`$ equal intervals indexed from zero. With subscripts denoting interval averages, $`7v_i=6h_i+s_i`$ and $`z_i=h_i+s_i-1`$. For $`i+j+k=N-2`$ nonnegative,

```math
(h_i+s_i)+(h_j+s_j)+\tfrac12(h_k+s_k+h_{k+1}+s_{k+1})\le4. \tag{2}
```

Apply (1) with $`u=(i+t)/N`$, $`v'=(j+t)/N`$, $`w=(k+2-2t)/N`$, uniform $`0<t<1`$.

Replace the integral by $`N^{-1}\sum_i v_i\cos(\pi(i+1/2)/N)`$ with error at most

```math
\frac{\pi/4+\pi^2/24}{N^2}.
```

Indeed the covariance on each interval is at most the product of the two oscillations divided by four by Cauchy–Schwarz and the variance bound for an interval. Sum using monotonicity of $`v`$. The midpoint error on the cosine average is at most $`\pi^2/(24N^2)`$ by Taylor's theorem.

Run `python3 -IB phase.py` for the [certificate](phase.py). Each midpoint cosine is bounded above by the Taylor polynomial through degree twenty at the argument with $`\pi`$ replaced by $`3.141592`$. Subtract the left side minus the right side of each of the following inequalities multiplied by its listed weight divided by $`10^8`$.

* `MASS` uses $`-\sum_i v_i/N\le-1/3`$.
* Each entry $`i,j,w`$ of `TRIPLES` uses (2) at $`k=N-2-i-j`$, with weight $`w`$.
* `DECREASING` uses $`h_i-h_{i-1}\le0`$ from $`i=24`$ through $`35`$.

The remaining linear expression is bounded using only $`h_i,s_i\in[0,1]`$ and $`s_i=1`$ for $`i<24`$. Adding the integration error with $`\pi<22/7`$ gives at most $`0.129465`$. This proves the second alternative.

## 3. Averaging on a kernel

Let $`H`$ be a compact metrizable abelian group whose continuous finite quotients have orders prime to thirty. At any set of primes use one test per prime, defined by an open subgroup of that prime index. Suppose $`A_1,A_2,A_3`$ are measurable subsets and almost no additive triple in them is primitive, meaning that at no tested prime do both inputs lie in the specified subgroup. Then

```math
\sum_{i=1}^3 \ell(\mu_H A_i)\le1. \tag{3}
```

First project to the profinite group $`W=H/H^\circ`$, with $`H^\circ`$ the identity component. Every test factors through $`W`$. The three conditional densities $`f_i`$ on $`W`$ satisfy

```math
\ell(f_1(x))+\ell(f_2(y))+\ell(f_3(x+y))\le1
```

for almost every primitive pair. Indeed given the two labels the inputs are uniform on their cosets of the connected group $`H^\circ`$. The three positive densities sum to at most one by the compact Kneser observation in §2, and $`\ell(t)\le t`$. A zero density also gives the inequality since $`\ell(0)=-1`$.

Take increasing finite quotient information generating the Borel sets of $`W`$. At each stage keep those tests already factoring through the quotient. For fixed $`\epsilon>0`$ use, on the finite quotient, the following three rows of values. On a coset where $`f_i`$ is within $`\epsilon`$ of its conditional average on at least nine tenths of the coset, use the positive part of that average minus $`\epsilon`$. Elsewhere use zero. These rows obey the same inequality on every primitive pair of the finite quotient. Indeed when all three values are positive, independent uniform lifts of the inputs give all three $`f_i`$ at least their listed values with probability at least $`7/10`$. At any unrecorded test the tested prime quotient is surjective even on the kernel of the finite quotient, so the total probability of a failed test is at most $`\sum_{d\ge7}d^{-2}<7/10`$.

Average each row over the finite quotient by the [rank lemma](../coprime-thirds/rank.md) with $`Q=7`$. For clarity, first project the quotient to all its recorded prime tests, which are independent by coprimality, then refine its kernel by a composition series of prime orders. Average the last label first, going backwards. On each prime step the third row may be translated by a carry. There is at most one exceptional pair of labels, namely zero at both inputs when averaging a tested prime. All primes are at least seven, so the lemma applies at every stage with primitive lower labels fixed. The three overall row averages therefore satisfy (3). By martingale convergence the bad cosets in the approximation have measure tending to zero. Send the quotient information to the full information, then $`\epsilon`$ to zero. This proves (3).

## 4. The growing character

Use the compact limit construction in [coprime-middle, §§3.1–3.2](../coprime-middle/#31-a-compact-limit). Here are details of the extensions needed. On an arbitrary subsequence one can pass further so membership of each prime among the prime factors is eventually constant. Keep all the eventually present primes as a countable set of tests. Include in the coordinates the chosen growing character, the reductions modulo every eventually present prime, and the Fourier lists of the indicators of $`A\cap dG`$ for every fixed squarefree product of these primes, including $`d=1`$. All such coordinates need only be defined eventually. The same diagonal extraction, Haar measure argument and Parseval truncations give the compact group $`K`$ and a limiting function $`g:K\to[0,1]`$. In particular the chosen character gives an infinite order character $`\gamma`$ of $`K`$, with $`|\widehat g(\gamma)|\ge0.13`$. Every finite continuous quotient of $`K`$ is cyclic of order prime to thirty.

By inclusion-exclusion at the tests through $`P`$, the integral of $`g(x)g(y)g(x+y)`$ on pairs passing those tests is at most $`\sum_{q>P}q^{-2}`$, since each larger prime costs at most $`q^{-2}`$ in the finite problem. Hence almost no additive triple of the support $`\{g>0\}`$ is primitive on all the tests.

To avoid creating small finite quotients in a kernel, include the available roots of the character. In the discrete dual $`\widehat K`$ let

```math
\Gamma=\{\xi: d\xi\in\mathbf Z\gamma
\text{ for some positive } d \text{ supported on } 2,3,5\}.
```

This subgroup is torsion-free since $`\gamma`$ has infinite order and $`\widehat K`$ has no torsion at those three primes. Let $`H`$ be its annihilator and $`L=K/H`$. By Pontryagin duality $`L`$ is connected, and the dual of $`H`$ is $`\widehat K/\Gamma`$. This quotient still has no torsion at $`2,3,5`$ by the definition of $`\Gamma`$. Thus $`H`$ qualifies for §3. Every finite collection of tests on $`K`$ maps $`H`$ onto the full product of the tested prime quotients, since the remaining quotient of that finite product would be a finite image of $`L`$. Compactness gives the same for all the tests simultaneously.

Let $`f`$ on $`L`$ be the conditional mean of $`g`$. The disintegration here can be made using Borel versions. Averaging a bounded Borel integrand over translates of $`H^2`$ defines a Borel function on $`L^2`$, first for continuous functions and then by the monotone class theorem. Its integral is the original one by Haar invariance. Apply this to the primitive triple indicator on the support. For almost every pair of labels in $`L`$, translate their fibers back to $`H`$ using representatives zero at all the tests, taking their sum as the output representative. The three support sets in those fibers satisfy §3 by the preceding primitive exclusion and disintegration of Haar measure. Their relative measures majorize the three means of $`g`$. Since $`\ell`$ is increasing, (3) gives the hypothesis of §2. The character $`\gamma`$ factors through $`L`$ and retains its Fourier coefficient. Hence §2 gives a binary profile of measure $`1/3`$. In particular $`g`$ is the indicator of the inverse image up to a null set. The projected triple inequality excludes ordinary triples almost everywhere in this profile, so the ordinary triple integral of $`g`$ vanishes. By convergence for $`d=1`$ this proves the two density assertions back in the finite groups.

## 5. The quotient

We give the last step also when some fixed prime two modulo three divides the orders. Use three copies of the indicator set in $`L`$ and delete null sets as in Section 2. The first two retained sets have sum of inner measure at most $`2/3`$ by exclusion of the third, and at least $`2/3`$ by compact Kneser. By [Griesmer, Proposition 1.2](https://arxiv.org/pdf/1112.6403#page=2), the first agrees up to a null set with the inverse image of a circle interval of length $`1/3`$ under a continuous surjective character. This is therefore the indicator profile. If the interval starts at $`u`$, the interior of its sum interval starts at $`2u`$ and has positive convolution throughout. Since the ordinary triple integral vanishes, this sum interval must be the complement up to endpoints. Thus $`2u=u+1/3`$ modulo one. The interval is the middle third.

Pull the character back to $`K`$. It is a finite integer combination of the ambient coordinates. Indeed their restrictions separate points and the algebra they generate is dense, so orthogonality detects every character. This same combination in the finite groups has orders $`m`$ tending to infinity by stabilization of the character relations. Write it as $`\psi/m`$ with $`\psi:G\to\mathbf Z/m`$ onto, in additive notation. By the weak convergence defining $`g`$, the mass of $`A`$ in the inverse image of the open middle third tends to $`1/3`$, since the boundary is Haar null. As both total densities tend to $`1/3`$, the normalized symmetric difference tends to zero.

This works on a further subsequence of every subsequence. Minimize the normalized difference plus $`1/m`$ over all cyclic quotient maps at each order. The minimum tends to zero, proving the assertion on the whole sequence.
