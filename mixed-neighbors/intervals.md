# Finding a neighbor in a nearly tiled interval

[Joint measure](measure.md) · [Comparison](compare.md) · [Statement](README.md)

## 1. Uncovered length and excess

Fix $`n\ge1`$ and an original list $`A`$ of at most $`n`$ blocks. Use any larger finite list $`D`$. For nonnegative $`d,\tau,\rho`$ suppose there is a positive invariant event $`E`$ on which

```math
z\le1+d,\qquad w(Y\setminus Y_A)\le\tau,\qquad
w(Y\setminus Y_D)\le\rho.
```

Work on each positive piece from [Joint measure §1](measure.md#1-a-restricted-measure). In this chapter $`N(s)`$ counts all intervals from $`Z`$ with labels in $`K`$ covering time $`s`$, without a length cutoff. On $`I_0=[-5b,5b]`$ put

```math
U=\int_{I_0}1_{\{N=0\}},\qquad V=\int_{I_0}(N-1)_+.
```

Endpoints do not affect these integrals. The expected count of intervals of the whole process meeting a compact interval of length $`L`$ is $`\int (L+\ell)\,d\alpha`$, so these are locally finite families almost surely. The same formula holds conditionally for the whole process given the intrinsic observations in Joint measure §1. Indeed the invariant rate on each mark set is its original rate by the [variance bound](../pair-criteria/observations.md#2-components-and-translates-of-residue-observations). Use an exhaustion of the meeting test.

For fixed $`0<a<b`$ use $`\Phi_L`$ and $`J_H=[\gamma H/2,2H]`$ as in [Comparison](compare.md). Then

```math
\begin{aligned}
  \limsup_{H\to\infty}\limsup_{\delta\downarrow0}\,
  \Phi_I([H,2H],U+V)&\ll_{a,b} d+\tau,\\
  \limsup_{H\to\infty}\limsup_{\delta\downarrow0}\,
  \Phi_J(J_H,U+V)&\ll_{a,b} d+\rho.
\end{aligned}\tag{9}
```

In fact $`V-U`$ has conditional expectation $`10b(z-1)\le10b d`$ given the intrinsic observations, by the first intensity for $`Z`$. To bound $`U`$ use coverage. The part covered by the omitted tail outside $`Y_A`$ or $`Y_D`$ within $`Y`$ costs at most $`10b\tau`$ or $`10b\rho`$ in conditional expectation by that same intensity formula. The rest costs at most $`10b`$ times the indicator that some interval of the selected blocks meets $`I_0`$.

Use [the box estimate (4)](measure.md#3-disappearance-in-a-box) with the centered interval of width $`\gamma H/2`$ on either width range. Centers outside this box meeting $`I_0`$ require $`\ell\ge\gamma H/2-10b`$. Their conditional expected number is at most $`\int_{\ell\ge\gamma H/2-10b}(10b+\ell)\,d\alpha`$, tending to zero. Both ranges have fixed log length and the respective tests have probabilities exactly $`b_I,b_J`$ at almost every width. This proves (9).

## 2. Two length cutoffs

Choose $`b_0\ge2`$ so that $`\int_{\ell>b_0}(2+\ell)\,d\alpha<1/10`$. Then choose $`0<a<1`$ and $`b\ge2b_0+4`$ so that

```math
\int_{\ell\notin[a,b]}(2b_0+4+\ell)\,d\alpha<1/10.
```

Given the intrinsic observations, with probability at least $`4/5`$ no interval longer than $`b_0`$ meets $`[-1,1]`$ and every interval meeting $`[-b_0-2,b_0+2]`$ has length in $`[a,b]`$. This uses the whole list, even though we next count only the neighbors in $`Z`$.

On this event and $`U+V<b\epsilon/4`$, $`0<\epsilon<\gamma`$, we have $`R_\epsilon\ge1`$. Take a $`Z`$ interval covering a point in $`[0,b\epsilon/2]`$, possible by $`U`$. Its center lies in $`[-b,b]`$, its length is in $`[a,b_0]`$ and its right endpoint $`e_0`$ is between zero and $`b_0+1`$. Take a second $`Z`$ interval covering a point in $`[e_0+b\epsilon/4,e_0+3b\epsilon/4]`$. It has length in $`[a,b]`$ and left endpoint greater than $`e_0-b\epsilon`$, since an earlier start would give at least $`b\epsilon`$ overlap inside $`I_0`$. Thus the root and partner qualify.

On the other hand $`R_*\le4V/a`$. Each such root overlaps another interval in length at least $`a/2`$ inside $`I_0`$, and $`N1_{\{N\ge2\}}\le2(N-1)_+`$. In particular, by (3) and the conditional length cutoffs,

```math
\begin{aligned}
  \Phi_I([H,2H],R_\epsilon)
  &\ge \tfrac45\log 2-\frac4{b\epsilon}
    \Phi_I([H,2H],U+V),\\
  \Phi_J(J_H,R_*)&\le \frac4a\Phi_J(J_H,V).
\end{aligned}
```

## 3. A sum over pieces

Insert these bounds in [the comparison (5)](compare.md#1-statement), with $`|I|\le n`$. First take $`\delta\downarrow0`$, then take a lower limit over positive integers $`H\to\infty`$, using (9) on that sequence. On every piece,

```math
1\ll_{a,b}
  \frac{d+\tau}{\epsilon}+n(d+\rho)
  +\liminf_{H\to\infty}
  \left\langle 1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle.
```

All constants here are common to the pieces. Multiply by their weights $`\pi`$ and sum, using Fatou's lemma to bound the sum of the last terms by the lower limit of the sums. At each $`H`$ that sum before the limit is $`(\log 4)\mathbb E[P_\epsilon\mid E]`$. The original marks have their original product pair intensity conditionally on $`E`$ by [the invariant pair calculation](../pair-criteria/observations.md#1-mark-rates-and-invariant-data). The allowed center ranges for the ordered pair have lengths $`2b`$ and $`4b\epsilon`$, the latter given the first center and both lengths. Thus, with $`\alpha_0`$ the total mark rate,

```math
1\ll_{a,b}
(d+\tau)/\epsilon+n(d+\rho)+8b^2\epsilon\alpha_0^2. \tag{10}
```


## 4. Exhaustion

Choose $`\epsilon`$ depending only on the length intensity so small that the last term including its implied constant is less than $`1/2`$. It follows that $`\tau+n(d+\rho)`$ has a positive lower bound depending only on this measure.

If just the first two conditions in §1 hold on a positive invariant event, the third can be imposed for every prescribed $`\rho>0`$ by enlarging $`D`$ and passing to a possibly smaller positive invariant event. Indeed the list of blocks is countable, its finite unions increase along an exhaustion, and the remaining weight decreases to zero almost surely by integrability. Let $`\rho`$ decrease to zero. Thus $`\tau+nd`$ has the same lower bound.

Now $`z\ge1`$ by [Tree Charts, Theorem 2](../tree-charts/README.md#2-coverings-and-finite-tests). Apply the last conclusion to rational upper bounds on $`w(Y\setminus Y_A)`$ and $`z-1`$. Countability of the possible finite choices and bounds gives the quantitative assertion of [Theorem 1](README.md#1-the-result). On $`z=1`$ it would bound every tail away from zero, contradicting exhaustion. This proves (1).
