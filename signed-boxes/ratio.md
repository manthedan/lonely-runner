# Pair counts in a proper box

[Main results and proof index](README.md)

The notation in this chapter is local. Write $`H(x,y)=\max(|x|,|y|)/\gcd(x,y)`$ for nonzero integers $`x,y`$. Fix $`d\ge2`$ and $`0<\delta\le1/(4d)`$. Put

```math
\tau=\frac{\delta}{20d},\qquad
\theta=\tau/5,\qquad
\epsilon=\theta^3/256,\qquad
\sigma=\tau\epsilon/1000,\qquad
\gamma=5\tau.
```

## 1. Estimates

Use integers $`n_i`$ and positive integer lengths $`L_i\ge N^\delta`$ satisfying

```math
N/4\le B=\prod_i L_i\le N^{1+\sigma},\qquad
M=\frac{\max_i L_i |n_i|}{\gcd(n_1,\ldots,n_d)}
  \ge N^{1+\delta}.
```

Assume $`n\cdot z\ne0`$ whenever $`z\ne0`$ is integral and $`|z_i|\le2L_i`$. Denote the resulting set of positive speeds by

```math
S=\{|n\cdot b|: b\in\mathbb Z^d,\quad 0<\max_i|b_i|/L_i\le1\}.
```

Each value has two representations counting both signs. Also $`|S|,|S+S|\ll_d B`$. We prove two estimates.

* For reduced positive $`u/v`$ with $`Y=\max(u,v)\le N^\gamma`$,

```math
\#\{(x,y)\in S^2:x/y=u/v\}\ll_d B/Y^2. \tag{1}
```

* Uniformly in $`N^\gamma\le Y\le N^2`$,

```math
\#\{(x,y)\in S^2:H(x,y)\le Y\}\le BYN^{-3\sigma}. \tag{2}
```

For later use let $`Z(q,r)`$ count pairs $`b,c`$ in the box with $`q\,n\cdot b+r\,n\cdot c=0`$, not both zero. Here $`q,r`$ are nonzero integers. For $`1\le T\le N^\gamma`$,

```math
\sum_{\substack{1\le |q|,|r|\le N\\ H(q,r)\ge T}} Z(q,r)
  \ll_d NB (1/T+N^{-2\sigma}). \tag{3}
```

Indeed the first estimate gives $`O_d(B)`$ pairs per dyadic range of height through $`N^\gamma`$, counting the $`O(Y^2)`$ possible ratios. For larger heights use (2). In each range $`Y/2<H\le Y`$ each speed ratio allows $`O(N/Y)`$ choices of $`q,r`$, with bounded multiplicities from signs and representations. Summing proves (3). A range crossing the boundary can be split there.

## 2. Small heights

Take $`b,c`$ in the box with $`n\cdot b=x,n\cdot c=y`$. For (1) every vector $`k=vb-uc`$ satisfies $`n\cdot k=0`$ and $`|k_i|\le2Y L_i`$. The span of these vectors has dimension at most $`d-2`$. Otherwise the maximal minors of $`d-1`$ independent rows give a nonzero multiple of the primitive representative of $`n`$, proving

```math
M\le (d-1)!(2Y)^{d-1}B<N^{1+\delta}.
```

Scale each coordinate by $`1/L_i`$. The resulting vectors are separated by at least one by the assumption on zero tests, and lie in a ball of radius $`2\sqrt d\,Y`$. Packing in their span gives $`O_d(Y^{d-2})`$ possibilities. If $`Y=v`$, fixing $`k`$ fixes each $`c_i`$ modulo $`v`$. There are $`O_d(B/Y^d)`$ choices of $`c`$ since $`L_i\ge Y`$, and $`b`$ is determined. Interchange $`b,c`$ if $`Y=u`$. This proves (1).

## 3. Large heights

The claim is trivial for $`Y\ge N^{1+5\sigma}`$ since $`|S|\ll_d B`$. We may round $`Y`$ down for the remaining assertion.

### Polynomial representatives

We can first replace $`n`$ by an integral vector of size $`N^{O_d(1)}`$ preserving all zero tests against integral vectors of maximum norm at most $`N^4`$, and still satisfying the condition on $`M`$. This preserves all equality and ratio tests in (2) since $`YN^{1+\sigma}=o(N^4)`$.

Take a maximal independent family of the zero tests true at $`n`$ and an integral basis $`e_1,\ldots,e_j`$ for its rational nullspace over $`\mathbb Q`$, each of maximum norm at most $`N^{5d}`$ by maximal minors. If $`j=1`$ use the primitive representative of $`n`$. Otherwise use

```math
\tilde n=e_1+U e_2+\cdots+U^{j-1}e_j,\qquad U=\lceil N^{100d^2}\rceil.
```

The highest nonzero power dominates in each tested scalar product. The common gcd divides a nonzero $`j`$-row minor of the matrix with columns $`e_i`$, by replacing the first column by $`\tilde n`$. That minor is at most $`N^{6d^2}`$, while $`\max|\tilde n_i|\ge U/2`$. This proves the reduction. Use the polynomial representatives throughout the proof of (2).

### Common steps

Suppose (2) fails along a sequence. Put $`c_h=|S\cap h[1,Y]|`$ for integral $`h>0`$, counting only integer multipliers. Counting at the pair gcd and applying the divisor bound gives

```math
BYN^{-3\sigma}<\sum_h c_h^2,\qquad
\sum_h c_h\le B N^{o(1)},\qquad c_h\le Y.
```

Consequently at least $`(B/Y)N^{-4\sigma}`$ steps $`h`$ have $`c_h\ge YN^{-4\sigma}`$. We will show there is some positive integer $`g`$ with

```math
|S\cap g[1,N^{1+2\tau}]|\ge BN^{-2\tau}. \tag{4}
```

If $`Y\ge N^{1-\tau}`$ a single such step suffices. Otherwise put $`P=\lfloor B/Y\rfloor\ge N^{\tau-o(1)}`$ and choose a set $`D`$ of at most $`P`$ and at least $`P N^{-5\sigma}`$ good steps. The product multiset

```math
r(x)=\#\{h\in D,\ a\in[1,Y]\cap\mathbb Z:ha=x\}
```

has mass at least $`BN^{-10\sigma}`$ on $`S`$. Cauchy's inequality on $`S+S`$ gives

```math
E(r)=\sum_s (r*r)(s)^2\ \gg_d\ B^3N^{-40\sigma}.
```

Take a subsequence where $`\log_P Y`$ tends to a constant $`\lambda\ge4\tau`$. Since $`40\sigma<\tau\epsilon`$, the [energy theorem](../grid-inverse/energy.md#1-weighted-statement) with size parameter $`P`$ and unit weights gives a positive integer $`g`$ and at least $`P^{1-0.3\theta^2}`$ steps from $`D`$ in $`g[1,P^{1+0.8\theta}]`$. Their products with multipliers through $`Y`$ give at least

```math
P^{1-0.3\theta^2}YN^{-4\sigma-o(1)}
```

distinct values in $`S`$, by the divisor bound. All of them belong to $`g[1,YP^{1+0.8\theta}]`$. Since $`N/4\le B\le N^{1+\sigma}`$ and $`P Y\sim B`$, this proves (4).

### Returning to the coordinates

For each $`i`$, fix all the other coordinates so that at least $`L_iN^{-2\tau-o(1)}`$ choices of $`b_i`$ have $`|n\cdot b|`$ in the set in (4). Such a fiber exists by counting. These choices belong to one residue class modulo $`g/\gcd(g,n_i)`$ and their span is at most $`2gN^{1+2\tau}/|n_i|`$. Since $`L_i\ge N^\delta`$, we obtain

```math
\frac{g}{\gcd(g,n_i)}\le N^{2\tau+o(1)},\qquad
  \frac{L_i|n_i|}{g}\le N^{1+4\tau+o(1)}.
```

Taking the least common multiple in the first inequality gives $`M\le N^{1+(2d+4)\tau+o(1)}`$, a contradiction. This proves (2).
