# Recovering one slope through five primes

[Main results and proof index](README.md)

Use the [weighted hypotheses and preparation](../fourth-stage/recovery.md). Write

```math
c_6=\frac{611844975235}{205569990094},\qquad
c_7=\frac{56309911777265}{19901404710906},\qquad
c_8=\frac{296633}{108417},
```

which replace the earlier two-omission thresholds, and put

```math
\begin{aligned}
  &\rho_8=2416/893,\qquad C=c_6+f_7+f_8,\\
  &b'=(5+C)/5,\qquad
    \widehat b=(5+C+\rho_8)/6=2.704189443196209\ldots,
\end{aligned}
```

using the [three-omission constants](branches.md). Suppose a family of weight at least $`N^{2-o(1)}`$ has limiting exponents

```math
\mu=[D]\ge\widehat b-2^{-13},
  \qquad\alpha=[h],\qquad t=1-\alpha,\qquad L=2\alpha+1-\mu.
```

We prove

```math
\mu\le\widehat b,\qquad
t\le\frac{6(\widehat b-\mu)}{C+\rho_8-8}
  \le 1.861(\widehat b-\mu). \tag{1}
```

## 1. The comparison and preparations

The [general weighted reduction](../height-frontier/frontier.md#1-varying-the-number-of-rows) requires only $`\mu>5/2`$. Use it as in the [branch proof](../branches/main.md#1-weighted-reduction), with the cofactor of $`C`$ there chosen of minimal exponent. The capital $`C`$ in (1) is a numerical constant separate from that signed coefficient. We have $`0\le2t\le3-\mu`$. The comparison is [the same as before](../branches/main.md#5-comparison). On $`m`$ row labels we need a record of normalized slope residues made without using one missing label, which gives only boundedly many possibilities for that missing slope up to normalization once all labels are supplied. If $`S`$ is the sum of numbers of recorded residues times the exponent increments of the successive auxiliary primes, we must have

```math
mt+S\ge1. \tag{2}
```

Prepare all lists and apply the packing exclusions as in [the fourth-stage procedure](../fourth-stage/recovery.md#2-the-record-and-the-missing-position). Start on a sufficiently large fixed number of ordered row positions with a common column, with incidence weight the product of the scaled weights. Apply the packing exclusions on all prescribed subtuples before choosing any primes. At each prime, form every bounded choice of lists on the specified subtuples at their actual prior projective classes. This includes [gradient recoveries](../branches/extra.md#1-recovering-by-a-gradient), rank and support patterns, and all factor, resultant, specialization and active-reduction lists in [the three-omission proof](branches.md). No list requires labels beyond its indicated subtuple.

Require the anchor and all coefficient pairs in use to be units at the new prime. Require the same for nonzero derivative values needed for all the recoveries, including when repeating earlier equations or passing to normalized lists. By polynomial height each incidence excludes only a bounded number of primes of the prescribed positive exponent, so averaging permits retaining a constant fraction of the incidence weight. Use finite Ramsey on the bounded colors at each tuple size so the conclusions at all primes hold on a common sufficiently long homogeneous block. Include colors for whether a list succeeds, choosing a support if it does, and all pivot choices. A sufficiently long homogeneous failure block for a [three-omission success](branches.md#1-a-preliminary-rank-calculation) in the case requiring it would contradict that proof, including its auxiliary colors. Thus when we call for a success on $`2d`$ slots we can use it on **every** $`2d`$ of the block.

Keep the stated $`m`$ positions, fixing position and color choices by pigeonholing before forgetting all other positions. We retain total incidence weight at least $`N^{2+m\alpha-o(1)}`$ by the same power-mean and extension estimates as in [the preparation](../branches/main.md#3-incidences-and-lists). The palettes and required homogeneous lengths are bounded independently of the initial block length.

### Updating the two-omission thresholds

We use the [two-omission proof for six to eight positions](../fourth-stage/recovery.md#1-two-omitted-positions-on-six-rows) with the new thresholds $`c_k`$ above. Its [preliminary tests](../branches/prior.md#1-equations-on-all-projections) still apply. The limits $`2.948,\ 77842/27577,\ 296633/108417`$ used there for $`k=6,7,8`$ respectively are bounded above by the new $`c_k`$, and at application we have $`x_*>c_k\alpha`$.

In the [good-column case](../branches/branches.md#1-threshold), use sufficiently large even width $`D`$ in place of 160. With $`W_k=(k-1/b_k)/2`$ and $`U_k`$ from [the clipping calculation](clipping.md),

```math
\frac{k-(5/2)U_k}{W_k-U_k}\le c_k,\qquad W_k>U_k.
```

Hence $`J/(Dn)>U_k+\eta`$ on the good columns for some $`\eta>0`$ by taking the cutoff $`\delta<\alpha/2`$ sufficiently close to $`\alpha/2`$ and then $`D`$ large enough. The one-word bound on orders gives the opposite inequality $`J/(Dn)\le U_k+o_{D\to\infty}(1)`$ by central Riemann summation, unless there is a success on $`k`$ or $`k+1`$ labels. The removed-column argument is unchanged.

For $`k=7,8`$ the auxiliary test for a [consecutive support](../fourth-stage/recovery.md#4-the-consecutive-supports) also continues to hold, since

```math
\frac{(D+1)^{k-6}\sum_{j=1}^D j^5}{Dn}\longrightarrow\frac1{6b_k}<U_k.
```

Therefore the earlier nine-label procedure carries over in full whenever its first stage has $`\rho_8\alpha<\mu\le c_8\alpha`$.

## 2. Recovering supports

A support on $`s`$ slots with an active equation allows recovery of the projective class there with $`s-2`$ residues, by recording normalized ratios at all but one of the nonreference slots and solving for the omitted slope. A short-vector support allows the same rule by the gradient criterion. If the designated missing label is on the initial support, solve for it. Otherwise solve for any slot of the support. This is the [exterior-missing convention](../fourth-stage/recovery.md#2-the-record-and-the-missing-position). It permits any position ultimately recovered to serve as missing. By sliding over a common support pattern on all $`a`$-subsets of $`n`$ positions we recover the union, of size at least $`s+n-a`$, with at least one more position for a nonconsecutive pattern and $`n>a`$. The replacements introduce at most one unknown at each step.

We also use the following extension of the [rank-three rule](../branches/initial.md#2-three-independent-vectors-on-consecutive-slots). Suppose the support of a selected short vector on each $`a`$-subset of $`n`$ positions is the full set or all but the first or last slot. Let $`s`$ be the support size, and take $`n\ge a+1`$. In the boundary case keep the corresponding end position of the $`n`$ as a fixed filler, leaving $`n-1`$ core positions. In the full case use all $`n`$ as the core. Then $`s-3`$ recorded residues suffice to recover the whole core.

Indeed on each $`s+1`$ core positions use the vectors on their $`s`$-subsets, with the filler if needed. The rank is at least three by the cited argument, using the short-vector packing exclusions and the rank color on $`a+1`$ positions. Choose three pivot columns including any desired position. The chosen column is nonzero and can be extended to three independent columns. Gradient recovery determines all three from the other $`s-2`$ positions, costing $`s-3`$ normalized residues. Start with any $`s+1`$ including the intended missing label and use it as one pivot. Extend by taking $`s`$ known positions with any further position and making that new one a pivot. This proves the assertion.

## 3. The long schedule

Suppose $`\rho_8\alpha<\mu\le f_8\alpha`$. Use $`m=12`$ with four primes of cumulative exponents

```math
f_8\alpha-\mu,\qquad f_7\alpha-\mu,\qquad
c_6\alpha-\mu,\qquad L,
```

adding $`j\epsilon`$ to the $`j`$th exponent for a sufficiently small fixed $`\epsilon>0`$. The residue budgets are $`5,4,3,2`$. All increments are positive since $`\mu+L=1+2\alpha\ge3\alpha`$ and $`c_6<3`$.

At the first prime use the [initial eight-slot proof](../branches/initial.md), valid since $`\mu>\rho_8\alpha`$ and $`\mu<3\alpha`$. At the second prime use [three omissions](branches.md) with $`d=6`$ on twelve labels, and at the third use it with $`d=5`$ on ten. The combined exponents $`x_*`$ exceed $`f_8\alpha,f_7\alpha`$ respectively, and are below $`3\alpha`$. At the fourth prime, on seven labels use [two omissions at six](../fourth-stage/recovery.md#1-two-omitted-positions-on-six-rows) since $`x_*>c_6\alpha`$. This gives an active support of size at most four, costing two residues at most.

A support of size at most four at any earlier prime may always be reused for all remaining primes. When three residues suffice to recover at least seven positions we may repeat this same recovery through prime three and then proceed to prime four. Similarly four residues recovering at least ten positions at prime one allow repeating at prime two and proceeding directly to prime three. All repetitions use the original lists and only the projective classes from before the first use of those lists.

### First prime

For a full eight-slot short support use Section 2 to recover all twelve at cost five. A nonconsecutive seven-slot support recovers all twelve by sliding, also at cost five. A consecutive seven-slot support recovers eleven positions with four residues by Section 2. A six-slot support recovers at least ten with four residues by sliding. A five-slot support recovers at least nine with three. This gives the required outcomes.

### Second and third primes

Apply these rules with $`d=6`$ and then $`5`$ to the indicated $`n=2d`$ positions. Write $`p=d+2,\ k=d+3`$. We need at least ten recovered positions at cost four for $`d=6`$, or seven recovered at cost three for $`d=5`$, with the earlier stopping rules still available.

Start with the preliminary short vectors on $`p`$ positions. A consecutive support of size $`p-1`$ recovers $`n-1`$ at cost $`d-2`$ by Section 2. A support of size $`d`$ recovers at least $`2d-2`$ at the same cost by sliding. For size $`d-1`$, if $`d=6`$ recover at least nine at cost three by sliding. All smaller cases are covered by the stopping rules.

It remains to consider a full preliminary support or a nonconsecutive support of size $`p-1`$. Both include the two ends. We distinguish two cases as in [the preliminary rank step](branches.md#1-a-preliminary-rank-calculation).

* **A preliminary success on $`k`$ labels.** For support of size $`d`$, sliding recovers at least $`2d-3`$ slots with $`d-2`$ residues. This suffices unless $`d=6`$ and we recover just nine positions. In that case the support is consecutive and its union on the twelve is an interval of nine positions. Adjoin any exterior position to seven of the recovered positions. The short vector on this eight-subset includes both ends and thus the exterior position. The gradient criterion recovers it without a further residue. For a five-slot success with $`d=6`$, sliding gives at least eight positions with three residues. All remaining cases use at most two residues.
* **No preliminary success.** Use the successful equation on at most $`d`$ slots supplied on $`2d`$ labels by [three omissions](branches.md). Use $`d-2`$ recorded residues to recover $`d`$ positions, padding the support by directly recording other normalized slopes as necessary. There are enough positions to keep the missing label out of the padding. We also have full-support active equations on every $`d+1`$ among any $`k`$ positions. Each further position thus follows from the $`d`$ recovered ones, using any two remaining fillers in the same $`2d`$ labels. We recover the entire block.

In every outcome any position of the recovered set can be made missing. Thus choose the missing and reference positions on the last support. At each earlier prime the record uses only labels other than the missing one, and after recovery we can change normalization to the chosen reference. Every new list uses previous classes on recovered coordinates only. The Chinese remainder theorem gives the bounded list of normalized missing slopes modulo the product, as required in (2). Taking the margins down to zero gives

```math
\begin{aligned}
  1&\le12t+2L+C\alpha-3\mu\\
  &=1+5(b'-\mu)-(C-8)t.
\end{aligned}
```

This contradicts $`C>8`$ and $`b'<\widehat b-2^{-13}`$.

## 4. An earlier prime

Suppose now $`\mu\le\rho_8\alpha`$. Prepend a prime of cumulative exponent $`\rho_8\alpha-\mu`$ with residue budget six to the schedule of Section 3, again adding $`j\epsilon`$ at the $`j`$th cumulative exponent. Thus the first of the four stages there now uses an earlier modulus, with $`x_*=\rho_8\alpha+\epsilon`$. Its no-good and short-vector argument works unchanged, since $`\rho_8\alpha<x_*<3\alpha`$. We use the same short-vector and rank rules for the prepended stage, but on nine positions. Indeed $`9Dn/w\to\rho_9=4675014/1764067<\mu/\alpha`$, so again one can take $`\mu-2\alpha<\delta<\alpha`$ and rule out good columns.

If the nine-slot short vectors have full support, use twelve labels. The rank-three rule recovers all twelve with six residues. Apply the schedule of Section 3 on them. This gives

```math
\begin{aligned}
  1 &\le 12t+2L+(C+\rho_8)\alpha-4\mu\\
  &=1+6(\widehat b-\mu)-(C+\rho_8-8)t,
\end{aligned}
```

which is (1). The same rule works with a nonconsecutive eight-slot support, since sliding already recovers all twelve for six residues.

Otherwise use thirteen labels. In this case the prepended prime needs **at most five** residues.

* A consecutive eight-slot support recovers twelve positions for five residues by the rank-three rule. A nonconsecutive seven-slot support recovers at least twelve at this cost by sliding. Proceed with Section 3.
* A consecutive seven-slot support recovers eleven positions for four residues. Use two fixed exterior fillers and apply the rank-three rule on the core. A six-slot support recovers at least ten positions for four residues by sliding. Repeat through the cumulative exponent $`f_7\alpha-\mu`$, then use the three-omission argument for $`d=5`$ on ten positions.
* A five-slot support recovers at least nine positions for three residues. Repeat through $`c_6\alpha-\mu`$, then proceed to the last prime. Smaller supports can be reused through the end.

Thus in this case the added stage does not increase the limiting residue cost. Its budget equals the next one. By $`0\le t\le 1-\mu/\rho_8`$ we would need

```math
\begin{aligned}
  1&\le 13t+2L+C\alpha-3\mu\\
  &\le 1+5(b'-\mu)+(9-C)(1-\mu/\rho_8)<1.
\end{aligned}
```

The strict inequality holds at $`\mu=\widehat b-2^{-13}`$ and the upper bound decreases from there.

## 5. Larger ratios of exponents

Assume $`f_8\alpha<\mu\le c_8\alpha`$. Use the original [four-prime record on nine labels](../fourth-stage/recovery.md#3-the-four-stages), since $`\mu>\rho_8\alpha`$. Its proof and score in this range require only $`\mu>5/2`$ and the displayed determinant thresholds. In particular the initial determinant applies throughout. With $`C_0=c_6+c_7+c_8`$ and $`b=(5+C_0)/5`$ this would require

```math
1\le9t+2L+C_0\alpha-3\mu
  =1+5(b-\mu)-(C_0-5)t.
```

But $`t>1-\mu/f_8`$ and $`5(b-\mu)-(C_0-5)(1-\mu/f_8)<0`$ for all $`\mu\ge\widehat b-2^{-13}`$, by checking the lower endpoint and slope.

For the remaining ranges use the following table. Take cumulative exponents before the same increasing margins.

| Range of $`\mu/\alpha`$ | Cumulative exponents | Residues | $`m`$ |
| --- | --- | --- | ---: |
| $`(c_8,c_7]`$ | $`c_7\alpha-\mu,\ c_6\alpha-\mu,\ L`$ | $`4,3,2`$ | 9 |
| $`(c_7,c_6]`$ | $`c_6\alpha-\mu,\ L`$ | $`3,2`$ | 8 |
| $`(c_6,\infty)`$ | $`L`$ | 3 | 6 |

In the first two rows start directly at stage two or stage three of the old four-prime argument, respectively. Its two-omission procedures at eight or seven need just nine or eight labels, with the earlier class taken modulo one. The required thresholds hold by the indicated ranges. In the last row use the [ordinary derivative estimate on six labels](../branches/main.md#4-recovering-one-missing-position) since $`c_6>374/127`$.

The three limiting scores $`mt+S`$ are bounded by

```math
\begin{aligned}
  9t+2L+(c_6+c_7)\alpha-2\mu
  &\le 6+c_6+c_7-4\mu,\\
  8t+2L+c_6\alpha-\mu
  &\le 6+c_6-3\mu+(4-c_6)(1-\mu/c_6),\\
  6t+3L&=9-3\mu.
\end{aligned}
```

Each is strictly below one for $`\mu\ge\widehat b-2^{-13}`$, by checking the lower endpoint. This completes (1). The power saving for weighted triples above $`\widehat b+\xi`$ for any fixed $`\xi>0`$ follows by the same dyadic subsequence argument as in the four-prime proof.
