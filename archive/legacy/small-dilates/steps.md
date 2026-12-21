# The equality case and the lattice count

[Main results and proof index](README.md)

Use [the preceding chapter](groups.md), focusing on (5). We use a progression in $`X`$ twice, first to limit the dimension and then to impose a linear strip and a congruence simultaneously.

## 1. A lower bound on volumes

Suppose a generalized arithmetic progression of fixed rank contains $`N^{1-o(1)}`$ labels of the pruned $`X`$ of [Groups §1](groups.md#1-preparation). Its volume exponent is at least $`\mu-\alpha`$.

Indeed restricting to these labels leaves a large family. The two other positions include one of exponent $`\mu`$ on each record. Choose one such position, say $`Y`$, keeping a large family. Some fixed $`y,z`$ carry weight $`\gtrsim1`$, hence admit at least $`N^{\alpha-o(1)}`$ distinct $`|a|`$ by (1) with modulus $`|a|`$. Use

```math
a x\equiv -c z\pmod y.
```

Remove $`g=(z,y)`$, a subpower integer. Thus $`g\mid a x`$. Multiplying the congruence by the inverse of $`z/g`$ modulo $`y/g`$, after division by $`g`$, can be done without varying the progression with $`a`$. More explicitly, take $`L`$ inverse to $`z/g`$ modulo $`y/g`$. Then

```math
g c\equiv -a L x\pmod y.
```

Here $`(a,g c)`$ is subpower by [Groups §1](groups.md#1-preparation). After adjusting signs obtain distinct positive $`|a|`$ and numerators of exponent $`\alpha`$. Apply the [modular fractions theorem](../slope-sieve/README.md#1-statements) at modulus $`y`$ to the image of the progression under multiplication by $`L`$. It gives the stated lower bound on the volume exponent. As usual this means the lower limit, by passing to a subsequence if needed. Translates are allowed by using a fixed coordinate one.

## 2. Using all the rich steps

Take $`S=H N^{o(1)}`$ integral bounding the coefficients $`|a|`$. Call $`s=|x-x_0|`$ for $`x\in X_1`$ a rich step. For every fixed number $`j`$ of rich steps, allowing repetitions, put

```math
P=\sum_{i=1}^j s_i[-S,S]
```

with integral indices in the interval. Then

```math
|P|\le |D+P|\lesssim N H^t. \tag{7}
```

Indeed by (6) of [Groups §3](groups.md#3-comparison-and-the-common-multiples) the index interval in each term is covered by subpower many translates of the difference set of its successful indices. Use a maximal disjoint family of translates of the successful set with shifts in that interval, all lying in $`[-2S,2S]`$. Thus $`D+P`$ is covered by subpower many translates of a fixed signed sum of copies of $`D`$, proving (7) by (4) and (5).

Take the limiting exponent $`u_j`$ of the maximal size $`|P|`$ in (7), simultaneously for all $`j`$ after passage to a subsequence. Thus $`u_j`$ is nondecreasing, with

```math
u=\sup_j u_j\le 1+t\alpha\le1+2\alpha.
```

Use [the proof for many rich steps through (5)](../high-steps/dilates.md#maximal-progressions). We give the parameter changes since the number of rich steps is different here. Fix a small $`\eta>0`$. Take $`j`$ with $`u_{j+1}-u_j<\eta/j`$ by divergence of the harmonic series, and take a maximizing $`P`$ at this $`j`$. Put $`M=\lceil N^{2\eta/j}\rceil`$, so

```math
|P+s[-S,S]|\le M|P|
```

for every rich step.

By the proper progression and line argument in that proof there are at most $`j`$ generators $`b_i`$ and side lengths $`L_i`$ such that

```math
\begin{gathered}
\prod_i(2L_i+1)\ll_j M^j|P|,\\
k_s s=\sum_i m_{s,i} b_i,\qquad
1\le k_s\le4M,\qquad |m_{s,i}|\le8M L_i/S,
\end{gathered} \tag{8}
```

with integral coefficients and $`k_s`$ integral. Briefly, enlarge $`P`$ to be proper through scale $`1000M`$, then use a fiber of the sum with $`s[1,S]`$ of size at least $`S/M`$. Subtraction within the fiber gives the lattice vectors of [the one-dimensional section](../high-steps/dilates.md#a-one-dimensional-section), whose first coordinate is the index difference. They are collinear by the triangulation argument there. Their primitive direction gives the second line of (8).

Pass to $`\eta\to0`$ sufficiently slowly in this construction, with each $`j`$ fixed before taking $`N`$ large. In particular take the implicit constants, $`M`$ and $`M^j`$ to be subpower. Only generators with $`L_i\ge S/(8M)=N^{\alpha-o(1)}`$ can occur in (8), so their number $`r`$ remains bounded independently of $`\eta`$. Pass to a fixed such number $`r\ge1`$. Now use one common value of $`k_s`$ for $`N^{1-o(1)}`$ labels of $`X_1`$. The signed multiples $`k_s(x-x_0)`$ lie in one progression of volume at most

```math
\prod_{i:\ 8M L_i\ge S}(1+16M L_i/S)
  \le N^{u-r\alpha+o(1)}.
```

To divide by the common $`k_s`$, fix every active coordinate modulo $`k_s`$ at subpower cost. Division leaves an integral translate of a progression of no larger volume.

Put $`\beta=(\mu-1)/\alpha>1`$. By §1,

```math
1<1+(\beta-1)\alpha=\mu-\alpha
  \le u-r\alpha\le1+(t-r)\alpha\le1+(2-r)\alpha.
```

Thus $`r=1`$. We have obtained a subset $`X'`$ of size $`N^{1-o(1)}`$ of the pruned $`X`$ in a translate of

```math
g[-L,L],\qquad
L=N H^{\rho+o(1)},\qquad
\beta-1\le \rho=(u-1)/\alpha-1\le 1. \tag{9}
```

Here $`g>0`$ is polynomially bounded since the translate contains two distinct participating labels. Restriction to $`X'`$ leaves a large family by the pruning of [Groups §1](groups.md#1-preparation).

## 3. Simultaneous covers

Fix $`0<\epsilon<(\beta-1)/4`$. Repeat [Groups](groups.md) with $`X'`$ replacing $`X`$, preserving $`Y,Z`$ in the sumset estimates. Take (3) if the strict case occurs. Otherwise we have another equality case, with exponents $`k=t+1,\ \lambda=t`$. These can change on repetition. At each retained pair $`b,c`$ take one choice of (6). The rich steps for this choice are differences between labels in (9).

For every retained pair take a maximizing $`P`$ in (7) with one common $`j=j(N)\to\infty`$ sufficiently slowly to preserve (7) uniformly and have $`j=N^{o(1)}`$. We may suppose that

```math
|P|\ge N H^{1+\rho-\epsilon} \tag{10}
```

for **every** such pair. Indeed otherwise take a subsequence with one violating pair at each $`N`$. For that sequence all fixed $`j`$ have limiting maximal size exponents at most $`1+(1+\rho-\epsilon)\alpha`$ after subsequence extraction, by monotonicity. The proof of §2 for this sequence gives a new (9) with exponent at most $`\rho-\epsilon`$, permitting another repetition since the labels obtained are again in the pruned list of the current round. Such decreases can occur only finitely many times.

As each rich step in this construction is an integral multiple of $`g`$ of magnitude at most $`2gL`$, we have $`P\subset g[-2jLS,2jLS]`$. For $`D=b\cdot Y+c\cdot Z`$ take a maximal disjoint family of translates $`d+P`$, $`d\in D`$. The translates with the same shifts of $`P-P`$ cover $`D`$. By (7) and (10), for each retained pair we obtain a cover of $`D`$ by at most

```math
H^{t-1-\rho+\epsilon+o(1)} \tag{11}
```

translates of $`g[-4jLS,4jLS]`$. In particular the exponent of $`H`$ in (11) cannot be strictly negative.

## 4. Witnesses for the strip and congruence

Take $`x_*`$ to be the largest remaining label in the pruned first position of the final round. Write $`Y_0,Z_0`$ for the participating labels in that round, of sizes $`N^{1-o(1)}`$. Below we use the bounds

```math
|Y_0-Y_0+Y_0|,\ |Z_0-Z_0+Z_0|\lesssim N.
```

For each of the $`H^{t+1+o(1)}`$ coefficient triples in use fix any one actual solution $`(x_0,y_0,z_0)`$. We will find at least

```math
N^2 H^{1+\rho-t-\epsilon+o(1)} \tag{12}
```

different witnesses $`(y'',z'')`$ in the respective signed sumsets above such that

```math
\begin{gathered}
a x_*+b y''+c z''\equiv0\bmod g,\qquad
|a x_*+b y''+c z''|\lesssim g L H,\\
(g,x_*,y'')\le N^{o(1)},\qquad
\max(x_*,|y''|,|z''|)\gtrsim N^\mu.
\end{gathered} \tag{13}
```

Partition $`Y_0\times Z_0`$ by assigning $`by+cz`$ to a translate from (11). Refine further at each prime $`p\mid g`$. Write $`e=1+\nu_p(y_0)`$ and choose an integer multiplier $`m`$ with

```math
\|m y_0/p^e\|_{\mathbb R/\mathbb Z}\ge 1/3;
```

this is possible since $`y_0/p^e`$ has reduced denominator $`p`$. Partition the fractional parts of $`my/p^e`$ into four intervals of length $`1/4`$. Hence for $`y,y'`$ in the same part,

```math
p^e\nmid y_0+y-y'.
```

The total refinement factor is subpower by the divisor bound on $`g`$, since $`4^{\#\{p:p\mid g\}}`$ is at most the square of its divisor count.

In a largest part take $`(y',z')`$ of smallest $`y'`$ if $`y_0`$ is a largest label of the solution, and of smallest $`z'`$ otherwise. For every $`(y,z)`$ in this part use

```math
y''=y_0+y-y',\quad z''=z_0+z-z'.
```

These are distinct pairs, and the size of the part is at least (12). If $`x_0`$ is largest then $`x_*\ge x_0`$ suffices for the size bound in (13). In all other cases at least one largest label has been preserved or increased. Since $`x_*\equiv x_0\bmod g`$, the gcd in (13) divides $`(x_0,y_0)`$ by the refinements. Finally $`a(x_*-x_0)`$ and $`(by+cz)-(by'+cz')`$ are both multiples of $`g`$ bounded in magnitude by $`\lesssim g L H`$ by (9) and the chosen translate in (11). Adding these two terms proves the first line of (13).

## 5. Counting coefficients

By (12) and the number of coefficient triples some fixed $`y'',z''`$ witness at least

```math
H^{2+\rho-\epsilon+o(1)} \tag{14}
```

different triples. Their congruence in (13) defines a sublattice of $`\mathbb Z^3`$ of determinant $`g/(g,x_*,y'',z'')\gtrsim g`$. They are in a symmetric convex body given by the coefficient cube of radius $`S`$ and the absolute value bound in (13), using a common subpower factor. By slicing along the coordinate of a largest label, its volume is

```math
\lesssim H^3 g L/N^\mu.
```

If the triples span a space of dimension at most two, projection to two coordinates bounds their number by $`\lesssim H^2`$. Otherwise choose three independent triples. The half-open parallelepiped they span lies in three times the body. Its translates by all the triples lie in four times the body and cover any point at most as many times as the index of the lattice generated by the three vectors in the congruence lattice. Indeed within each coset they are disjoint. The volume of the parallelepiped is exactly this index times the congruence determinant. Hence in this case the number of triples is

```math
\lesssim H^3 L/N^\mu = H^{3+\rho-\beta+o(1)}.
```

Both bounds contradict (14) since $`\rho\ge\beta-1>\epsilon`$.

This proves (3) on a further subsequence of every subsequence for each pair. The interval enlargement for $`u,v`$ may use one common subpower factor from the initial pruning of coefficient gcds, which is preserved through every restriction. If no fixed $`\delta>0`$ worked in (2), take a failing subsequence with the gain in the exponent tending to zero for one pair. Applying (3) to it gives a contradiction and proves [Theorem 1](README.md#1-statement).
