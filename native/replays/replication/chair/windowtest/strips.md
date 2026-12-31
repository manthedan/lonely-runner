# Robustness to arbitrarily translated extra tests

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

Independent chair proof, using the common direction idea from the 30 December work as acknowledged in [sources](sources.md). No assumption on how the new tests are selected. The test frequency must be a nonzero integer.

## R1. Cost in the restricted range

For $`4L<N`$, fixed $`T\ge3`$ and the union $`\mathcal W_T`$ of [W2](blueprint.md), any single additional test has

```math
\left|\{t\in\mathcal W_T:\|\omega t-c\|\le1/N\}\right|
  \ll T L/N^2. \tag{8}
```

The implied constant is absolute, including arbitrary Q and c. The proof below does not require m to be comparable to L. Either sign of the frequency is allowed by changing c.

## R2. Reducing the cost to a weighted strip count

Write $`|\omega|/Q=a/b`$ in lowest terms, $`D=\max(b,a/N)\ge1,\ \xi=bc`$. On either reflected sign change c as needed and write $`t=(j+(h+z/N)/q)/Q`$. A hit at integer w gives

```math
n=a(h+jq)-bwq,\quad |n-\xi q|\le 2D,\quad
n\equiv ah\bmod q,\quad (n,q)=(a,q)=g.
```

Each n determines h modulo $`q/g`$, hence determines $`\Delta=F`$ for singles or $`F-q`$ for pairs modulo $`q/g`$ by $`h\Delta=-1\bmod q`$. Each type has $`O(1+TLg/N)`$ possible positive $`\Delta`$ since $`q>3N/4`$. Given a type and $`\Delta`$, h is fixed modulo q. The lift lies in one class modulo b, and the intersection length summed over lifts is at most
$`\min(1/(Nqb),2/(Na))\le 2/(DN^2)`$.
The plain count of n is $`O(D)`$ for each q. It therefore suffices to show

```math
\sum_{\substack{3N/4<q<N,\ |n-\xi q|\le2D\\(q,n)=(a,q)=g}} g
  \ll ND. \tag{9}
```

The double equality matters. If $`D\ge N`$, each q has $`O(D/g)`$ possible multiples of g and we are done.

## R3. Slicing all common divisors in one direction

For $`D<N`$ choose a primitive pair $`1\le u\le\sqrt{N/D},\ k\in\mathbb Z`$ with $`\rho=|u\xi-k|\le\sqrt{D/N}`$, by circular spacing of the first $`\lfloor\sqrt{N/D}\rfloor+1`$ multiples and reduction. Write $`B=2uD+N\rho\le3\sqrt{ND}`$. The integer $`H=un-kq`$ has $`|H|\le B`$.

If $`H=0`$, then $`(q,n)=g(u,k)`$ as a vector with common divisor g. Here $`g\mid a,\ 3N/4<gu<N`$. Setting $`w=a/g`$, the contribution is bounded by $`\sum_{au/N<w<4au/(3N)} a/w\ll a\le ND`$. This estimate includes intervals meeting the integer 1 and holds for arbitrary rational translates.

Otherwise $`q=gv,\ n=gj,\ H=gh`$. For fixed $`g\mid a,\ 0<|h|\le B/g`$ all solutions of $`uj-kv=h`$ are on one progression of step $`(u,k)`$ in $`(v,j)`$. The continuous parameter interval has length $`\lambda`$ with $`u\lambda\le N/g,\ \rho\lambda\le4D/g`$, hence $`\lambda\le6ND/(gB)`$. We need $`(v,a/g)=1`$.

Split $`a=a_1a_2`$ with $`a_1`$ supported on primes dividing u, $`a_2`$ coprime to u, and similarly $`g=g_1g_2`$. Necessarily $`(h,a_1/g_1)=1`$, since k is a unit at these primes. The remaining coprimality along the progression gives at most

```math
\frac{6ND}{gB}\frac{\varphi(a_2/g_2)}{a_2/g_2}+O(\tau(a))
```

solutions by inclusion-exclusion. The extra requirement $`(v,j)=1`$ may be dropped for this upper bound.

## R4. Adding up without losing a divisor factor

After weighting by g, all rounding errors sum to $`O(B\tau(a)^2)\ll ND`$, since $`a\le ND,\ \tau(a)\ll a^{1/4}`$. The latter elementary bound follows by absorbing $`e+1`$ into $`p^{e/4}`$ outside the finitely many primes below 16 and taking finite suprema at those primes.

For fixed $`g_2\mid a_2`$, the number of pairs $`(g_1,h)`$ in the main term is at most $`2B/g_2`$. Indeed $`g_1h=H/g_2`$ determines $`g_1=(g_1h,a_1)`$ by the preceding coprimality. Therefore the main term is

```math
\ll ND \sum_{g_2\mid a_2} \frac{\varphi(a_2/g_2)}{a_2} =ND
```

up to an absolute factor. This proves (9) and (8).

## R5. Application and sharp order

For W1, intersect the success condition with avoidance of any $`o(m)`$ tests as in R1, including arbitrary centers and arbitrary nonzero integer frequencies chosen with the race. By (8) this costs $`o_{C,T}(1)`$ in normalized units inside $`\mathcal W_T`$ at fixed T. Thus the lower bound of [J6](local.md) is unchanged, and the upper bound can only decrease. The same optimum (5) holds with these tests, also on the full circle, uniformly over lists of tests of the given size. For a prescribed positive arc length lower bound, [K1](compact.md) even gives strict length $`\gg_{C,a} m^2/N^2`$ for at most $`c(C,a)m`$ tests with a sufficiently small positive coefficient. First choose T to leave a fixed margin, then the coefficient. At m tests the original missing labels with centers zero kill all strict times by spacing. These are supplementary tests at the **original radius**. Adding runners to the ordinary conjecture would change the radius.
