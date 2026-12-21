# A doubling test using convex progressions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider three rational returns at one time. We test a list of possible third speeds that can be chosen separately for every pair of speeds. We use [Raghavan's convex progression theorem](https://arxiv.org/pdf/2512.11217v2#page=2) and a [translation estimate](../phase-operator/README.md) to increase the allowed logarithmic doubling from powers below one third to powers below one half in the case of power margins. There is no bound on the speeds themselves.

## 1. Statements

Take at most $`C N`$ distinct positive integer speeds. At uniform $`t`$ modulo one, with one common lift, use hits $`|v t-n_v|\le T/N`$ with integral $`n_v`$. For an ordered triple $`x,y,z`$ of hits at distinct centers $`n_v/v`$ let

```math
x\ge y,\qquad X=x/(x,y),\qquad
h=\max(|a|,|b|,|c|),
```

where parentheses denote gcd and $`(a,b,c)`$ is a primitive integral normal to both $`(x,y,z)`$ and the numerator triple. Write $`\lambda`$ for the minimum sup norm of a nonzero integer relation on the speeds alone.

Put $`L=\log N`$. Fix $`B,C,T>0`$ and exponents

```math
0<\theta,\gamma\le1,\qquad 0<\xi<\min(\theta,\gamma).
```

For each pair and dyadic band $`H/2<h\le H`$, prescribe at most $`\exp(L^\xi)`$ nonempty finite sets $`Z`$ of integers independently of time. Use the largest doubling parameter $`K=\max(1,\max_Z |Z+Z|/|Z|)`$ over these lists, taking $`K=1`$ for no sets.

Assume for a sufficiently small absolute $`c_0>0`$ that

```math
\log(3K)\log\log(3K)
  \le c_0\min\{L^\theta,L^{\gamma/2},L^{\gamma-\xi}\}.
\tag{1}
```

**Theorem 1.** The probability that there exists such a triple of hits with

```math
\exp(L^\theta)\le h\le N^B,\qquad z\in Z,\qquad
X\ge h\max(N,|Z|)\exp(L^\gamma)
\tag{2}
```

for any of its listed sets tends to zero.

**Theorem 2.** In the [score setting of Common valuation levels, §3](../relative-digits/README.md#3-excess-in-a-score-bound), let $`\mu`$ be expected score and $`\pi`$ the raw product mass on each ordered triple. Use the lists with bands referring to $`\lambda`$. The sum of $`(\mu-\pi)_+`$ on the triples with

```math
\lambda\ge\exp(L^\theta),\qquad z\in Z,\qquad
X\ge\lambda\max(N,|Z|)\exp(L^\gamma)
\tag{3}
```

for any of their listed sets tends to zero.

For example assume $`h\ge N^\epsilon`$ and $`X\ge N^{1+\epsilon}h`$ with fixed $`\epsilon>0`$, and take $`|Z|\le C N`$. We may use $`\log K\le L^\alpha`$ and $`\xi=\alpha`$ for any fixed $`0<\alpha<1/2`$ by taking $`\theta,\gamma`$ close enough to one from below. The same applies to $`\lambda`$ in (3). Compare the [earlier range](../phase-dilates/README.md#1-small-doubling). Neither test applies without the height gap.

## 2. A finite estimate

Use the [record setting and notation](../phase-operator/README.md#1-setup) with weights $`w`$, including $`|b|,|c|\le H`$ and

```math
f=c(x,y,z)/(x,y),\qquad D_*=\max_{1\le d\le X}\sum_{z:\,f\mid d}w.
```

Take one set $`Z`$ of size $`n`$ with $`|Z+Z|\le K n`$. There is an absolute $`C_1`$ such that with

```math
F=C_1\log(3K)\log\log(3K)
```

we have

```math
\sum_{z\in Z} w\le e^F HD_*/M
  \qquad\text{if}\qquad
1\le M\le H,\quad X\ge Hn(2M)^F,
\tag{4}
```

where $`M`$ is integral and the sum includes every record with label in the set.

By [Raghavan, Improved Bounds for the Freiman–Ruzsa Theorem, Theorem 1.4, Question 1.2 and Definition 2.6](https://arxiv.org/pdf/2512.11217v2#page=2), a preprint, we may cover $`Z`$ by $`e^{O(t)}`$ translates of a convex progression, where $`t=\log(3K)\log\log(3K)`$. The progression has rank $`O(t)`$ and size at most $`n e^{O(t)}`$. A subgroup in a finite coset progression in $`\mathbb Z`$ must be trivial.

We specify the [symmetry convention](center.md) separately. For one translate, append a new coordinate in $`[-1,1]`$ mapping to the translation. We get a convex body $`Q\subset\mathbb R^r`$ symmetric about zero and a homomorphism $`\phi:\mathbb Z^r\to\mathbb Z`$ such that

```math
U_s=\phi(s Q\cap\mathbb Z^r),\qquad
r=O(t),\qquad |U_1|\le 3n e^{O(t)},
```

and $`U_1`$ contains the translate. We have

```math
|U_M|\le(2M)^r|U_1|,\qquad |U_{2M}|\le4^r|U_M|.
\tag{5}
```

Indeed choose one preimage per distinct value in $`U_M`$. Split the preimages by residues modulo $`2M`$, subtract a fixed one per class, then divide by $`2M`$. Within each class the new images are distinct and in $`U_1`$ by convexity and symmetry. Use modulus four on $`U_{2M}`$ for the other inequality. This argument needs no properness.

Restrict records to the translate and write $`W`$ for their total weight. If it is positive let $`S`$ consist of $`mz`$ for these records with positive weight and $`1\le m\le M`$. Then $`U_M+S\subset U_{2M}`$. Applying [the expansion estimate (4)](../phase-operator/README.md#2-the-estimate) on the integers to $`U_M`$, with zero perturbation and using the original $`D_*`$ as an upper bound, gives

```math
W\ll4^r\left((1+H/M)D_*+WH|U_M|/X\right).
```

By (5) and the hypothesis on $`X`$, the last term including its constant is at most $`W/2`$ if $`C_1`$ is large enough. Sum over the translates, increasing $`C_1`$ if necessary, to prove (4).

## 3. Proof on hits

The [normalization for Counting distinct sums](../phase-dilates/hits.md#1-reduction-to-a-fixed-pair) applies by (2). Namely take $`0<\eta<\min(\xi,\theta,\gamma)/2`$. After deleting probability $`o(1)`$, choose one witnessing triple per successful time. At a fixed pair and band the weights equal to $`N^2`$ times the probabilities of selection satisfy

```math
HD_*\le\exp(4L^\eta).
```

The normalization through that bound uses no doubling or list-size condition.

Take $`C_1 c_0\le 1/100`$ and $`M=\lceil\exp(3(F+L^\xi))\rceil`$. Then for sufficiently large $`N`$,

```math
\log M<L^\theta,\qquad
F\log(2M)\le4F^2+4FL^\xi\le L^\gamma/2.
```

On any contributing set $`Z`$, (2) gives $`H\ge\exp(L^\theta)`$ and $`X\ge Hn\exp(L^\gamma)/2`$. Apply (4), then sum over all the sets at this pair and band. We get a total weight at most

```math
\exp(L^\xi+F+4L^\eta)/M\le\exp(-L^\xi).
```

This tends to zero even after summing over $`O_B(L)`$ bands. Undoing the normalization over $`O_C(N^2)`$ pairs proves Theorem 1.

Theorem 2 follows by [the score deduction](../phase-dilates/hits.md#3-scores), using Theorem 1 with $`B=2`$ for the zero level of a shortest relation on the numerator vector. The large minimum norm and nonzero level bounds in that deduction are unchanged. The latter use $`X\ge N^2\exp(L^\gamma)/(3T)`$ when the nonzero level can occur.

## 4. Checks

[Finite checks](checks.md) illustrate the argument. We use Raghavan's preprint as an external input. The unrestricted single-grid question remains open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
