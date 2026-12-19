# Prime averaging in the tensor

## 1. Estimate

Use [the tensor proposition](../one-grid/tensor.md#1-statement), including [the stable variant (7)](../one-grid/tensor.md#5-stable-changes-in-the-gcd-cutoffs). Keep its notation $`\mathbf v=(x,y,w)`$ with $`w=b z`$, $`\mathbf m=(m,n,p)`$ and $`b\asymp_*H`$, replacing the exponent condition by $`N=H^{\nu+o(1)}`$ with $`\nu>2`$. We use the smaller scalar cutoff and bounds in [Larger steps §3](../width-source/README.md#3-a-shorter-scalar-cutoff). The following are the changes to that proposition.

* In the ordinary case and in [the two translated lists version](../grid-offsets/translated.md#1-statement), give each summand on the left of (2) of the tensor proposition the additional weight

```math
\Omega(n)=\mathscr H^{-1}\sum_{\substack{\pi\in\mathcal P\\
\pi\mid n}}1,\qquad
\mathscr H=\sum_{\pi\in\mathcal P}1/\pi.
```

Here $`\mathcal P`$ is a subset of the primes in $`[H^\gamma,H^{\gamma'}]`$ coprime to $`b_*`$ in (7) there, taking $`b_*=b`$ in the original version. Fix $`C>1`$ and take $`\gamma=\gamma'/C`$ with $`\gamma'>0`$ sufficiently small. Assume $`\mathscr H`$ is bounded below by a positive constant.
* In [the smaller-speed version](../grid-offsets/short.md#1-two-angular-scales), use the original tensor without prime weighting.

In each case the conclusion is (2) there with **unchanged** right side, including error $`O(T^{-1/20})`$. We use the same sufficiently fast subpower $`T`$, so all the initial subpower bounds are $`T^{o(1)}`$. As usual take $`\nu`$ in a fixed compact subinterval of $`(2,\infty)`$, with all structural exponent gaps bounded below.

The smaller-speed version follows by [Sampling §5](sampling.md#5-a-smaller-first-list) and the cited scalar-cutoff argument unchanged. In particular the rational alternative there for the scalar residual has bounded up to subpower fine offset. We prove the two prime-weighted versions in the rest of this chapter. All weights below are taken with fixed exponents unless expressly varied.

## 2. A prime shared by two multipliers

We can restrict each summand of $`\Omega(n)`$ to $`\pi\nmid m`$ at the cost of a fixed power of $`H`$ in the normalized tensor, in absolute value. To see this, for $`\pi\mid m,n`$ write $`m=\pi i,n=\pi j`$. Since $`\pi\nmid b`$, the relation in the tensor implies

```math
i x+j y\equiv0\bmod b,\qquad
0<|i|,|j|\lesssim H/\pi.
```

For fixed $`x,y,\pi,i,j`$ the product $`p z`$ is prescribed and nonzero, giving only subpower many choices by the divisor bound.

The congruence lattice has covolume $`b/(x,y,b)\asymp_*H`$. If the points in this range span the plane, their number is $`\lesssim H/\pi^2`$ by triangulation. In the remaining case the number is $`\lesssim H/\pi`$, improved to $`\lesssim H^{1-\lambda}/\pi`$ if the shortest nonzero vector has length $`>H^\lambda`$ for small fixed $`\lambda>0`$. In the translated case we have this improvement on all pairs by hypothesis.

In the ordinary case any short relation $`i x+j y\equiv0\bmod b`$ must use both coordinates since $`(x,b),(y,b)\lesssim1`$. At fixed $`y`$ there are $`O(H^{3\lambda})`$ possible classes of $`x`$ modulo $`b`$, using $`(i,b)\le H^\lambda`$. Take $`\lambda`$ sufficiently small in terms of the residue exclusion on $`X`$. Thus only a power-small fraction of $`N^2`$ pairs can have a short relation. Summing the counts, with $`\sum_{\pi\in\mathcal P}1/\pi^2\le H^{-\gamma}\mathscr H`$ and normalization $`1/(N^2 H\mathscr H)`$, proves the restriction.

## 3. The scalar residual

Use the expansion (3) of [the tensor argument](../one-grid/tensor.md#1-statement) with the stable changes there if applicable. In each term replace the product of the first two sums by

```math
\mathscr H^{-1}\sum_{\pi\in\mathcal P}
(G_X^d)^{[\pi]} G_Y^\pi \tag{1}
```

with the notation of [Sampling](sampling.md#1-the-paired-estimate). In particular $`G_X^d`$ already has the restrictions on divisibility by $`d`$ or $`d/(d,a_1)`$ and on $`(m,b)`$. All prime restrictions are on the actual multipliers $`m,n`$. The third sum $`V_d(b\theta)`$ is unchanged.

Use scalar arcs $`q\le H^{7/6}`$ and $`|u|\le W`$ as in the smaller scalar cutoff, and the same splitting $`V_d=U_d+Z_d`$. The sup bound for $`U_d`$ and the uniform square bound in $`d>T^{20}`$ are unchanged. We detail their use with (1).

For $`d>T^{20}`$ write $`(G_X^d)^{[\pi]}=G_X^d-(G_X^d)^\pi`$. The term using $`G_X^d`$ is bounded by the original argument, since the new combined weight on $`n`$ is at most a constant. In the other term apply Cauchy jointly in $`d,\pi,\theta`$. Thus apart from $`T^{o(1)}`$ the cost is at most

```math
\frac N H\!
  \left(\sum_{d,\pi}\int|(G_X^d)^\pi|^2\right)^{1/2}
  \left(\sum_\pi\int|G_Y^\pi|^2\right)^{1/2}
  \left(\sup_t\sum_{d>T^{20}}|U_d(t)|^2\right)^{1/2}.
```

The first two factors in parentheses are each $`\le T^{o(1)} H/N`$ by Parseval and the divisor bound. Indeed at fixed nonzero $`m`$ the admissible $`d`$ divide $`a_1 m`$ and only $`O_\gamma(1)`$ primes in the window divide $`m`$. The same prime count applies at $`n`$. The final factor in parentheses is $`\le T^{-18+o(1)}`$ by the cited scalar estimate. Thus this contribution is $`O(T^{-8})`$.

For each $`d\le T^{20}`$ change first to $`t=b\theta`$ and sum (1) over lifts. The absolute value of that sum is $`D(t)/\mathscr H`$ in [Sampling](sampling.md). Its integral is $`\lesssim H^2/N`$ by the same square bounds and Cauchy. If the normalized residual contribution at this $`d`$ does not save a fixed power, then along a subsequence

```math
N H\int D(t)|U_d(t)|\,dt\gtrsim H^3
```

since the normalization after lifting uses $`N/(b H)`$ up to subpowers.

By the integral bound and $`\|U_d\|_\infty\lesssim1`$, restrict to $`|U_d(t)|\gtrsim1`$ by choosing a sufficiently small reciprocal subpower cutoff, obtaining the same lower bound with this factor omitted. This set satisfies the required scalar hypotheses. Indeed either $`|V_d|\gtrsim1`$, on a set of measure $`\lesssim H/N`$ by Parseval, or $`|Z_d|\gtrsim1`$, which gives $`q\lesssim H`$ and $`|u|\lesssim1`$ on an arc and the same total measure bound. The paired estimate applies since $`c_Y(\pi e)=c_Y(e)`$ by $`\pi\nmid b_*`$. This is the desired contradiction. The power saving absorbs the subpower choices of $`d`$.

## 4. Central arcs

Use (5) of [the central calculation](../one-grid/tensor.md#4-the-scalar-central-term) with $`q\le H^{7/6}`$. The recombination in $`d`$ still holds. Replace the product of the first two sums on the unit group of $`M=B q`$ by

```math
\mathscr H^{-1}\sum_{\pi\in\mathcal P}
G_{X,w}^{[\pi]} G_Y^\pi. \tag{2}
```

Here $`M\mid w`$ and $`G_{X,w}`$ includes the original first cutoff, or the first cutoff in (7) of that argument.

First let $`M\le T^{1/5}`$. Remove both gcd cutoffs at the same cost $`O(T^{-4/5+o(1)})`$ as there, since the combined prime weight is bounded per multiplier pair. Dropping the restriction $`\pi\nmid m`$ now costs only $`H^{-\gamma+o(1)}`$ in the central contribution at these small moduli. Indeed at a fixed prime the double sum in (2) with $`\pi\mid m,n`$ has trivial bound $`\lesssim H^2/\pi^2`$, and the remaining parameters and number of residues at these moduli cost only subpowers beyond the normalization by $`H^2`$.

For each $`\pi`$ use Poisson summation with $`n=\pi n'`$, thus length $`H/\pi`$ in this position. Since $`\pi>M`$ and $`H/(\pi M)`$ grows by a power, the first two sums are negligible to arbitrary power accuracy unless $`M\mid x`$ and $`M\mid y`$. Hence $`M=1`$ by primitivity. At $`M=1`$ the second sum divided by $`H`$ gives $`J_2(s)/\pi`$ in the notation there, with negligible errors even after summing over the primes. Thus (2) yields exactly the original main term to this accuracy by $`\mathscr H=\sum_{\pi\in\mathcal P}1/\pi`$. The Fourier tail and continuum calculation there are unchanged.

For $`M>T^{1/5}`$ take the arithmetic mean and the part with that mean removed in each factor at each prime. Mixed terms sum to zero. The means in the first factor are bounded by $`T^{o(1)} H/M`$, uniformly in the prime, by the absolute Ramanujan estimate (6) of that calculation. The **sum over primes** of the absolute means in the second factor is at most $`T^{o(1)} H/M`$ by the same argument. Indeed (6) uses a bound by the sum over all nonzero $`n`$ of the absolute Ramanujan majorant, and the additional number of prime divisors of each $`n`$ is bounded. This gives the same cost $`O(T^{-1/5+o(1)})`$ for the terms using the means.

## 5. Both means subtracted

For the remaining terms we use the [nonconstant estimate](../one-grid/central.md#1-estimate), with [the new cutoff and exponents](../width-source/README.md#3-a-shorter-scalar-cutoff). We verify that for sufficiently small fixed $`\gamma'`$ its power saving persists after summing over the primes in (2).

Otherwise take $`\gamma'\downarrow0`$ and select diagonally as in [Sampling §4](sampling.md#4-excluding-the-assignments). The number and sizes of the primes are now subpower. By the triangle inequality a single prime must violate a power bound. For such a prime the original argument applies as follows.

* The congruence fiber sum in §2 of the nonconstant estimate uses precisely the same classes and lift bounds. All previous gcd conditions are kept. The extra restriction on $`m`$ is a difference of two divisibility tests, and that on $`n`$ is one such test. After the fixed integer scalings in §2 each test of modulus $`e`$ becomes one of modulus $`e`$ divided by its gcd with the scaling.
* In the operator bounds of §§3–5 these tests merely add to the divisor expansion. Indeed a multiple condition on a unit variable gives zero if its modulus shares a prime with the unit modulus, and otherwise rescales the length with a character factor of absolute value one. The subpower number of terms, smoothness bounds and independence from the primitive character in the counting argument are unchanged. The frequency inputs in (6) there have the same label weights. Thus all estimates persist.
* For two translated lists also use [the translated nonconstant bound](../grid-offsets/translated.md#5-nonconstant-components-on-the-scalar-arcs). The direct bound on the second sum uses only bounded up to subpowers weights. Its last reduction already uses arbitrary divisibility tests after expansion.

These checks give the contradiction with a fixed power saving for a sufficiently small prime window exponent. They complete the proof of the tensor estimate.
