# Reducing the intermediate range to multiplicative characters

[Theorems](README.md) · [Geometry](geometry.md) · [Character estimates](characters.md)

## 1. The shape and its support

It remains to handle

```math
J=M/N,\qquad N^{1/50}\le J\le N^{.97}.
```

Use the parameters and reductions of [Geometry](geometry.md), including (8). On the range in use, $`gq\le M`$ implies $`g\le R_0^{O(1)}J`$. Also

```math
B\le R_0^{O(1)}J,\qquad M/R_1^{O(1)}\le X\le M.
```

For $`|u|\le1/2`$ a summand of $`P(u)`$ in (9) requires

```math
i+u=(B/N)s-(X/(NQ))e.
```

Thus $`i=0`$ and $`|u|\le R_0^{O(1)}J/N`$, which is less than $`1/2`$ for large $`N`$. Integrating in $`s`$ instead gives

```math
P(u)=\frac{NQ}{X}\int_{\mathbb R}
\Psi(s,e_*,\alpha e_*-N\ell/Q)\,ds,\quad
e_*=\frac{BQ s-NQ u}{X},\qquad \alpha=h/q. \tag{13}
```

Consequently

```math
\sup |P|+\operatorname{Var}(P)\le R_1^{O(1)}N/J,
  \qquad \sup|P'|\le R_1^{O(1)}(N/J)^2. \tag{14}
```

Here $`\operatorname{Var}`$ denotes total variation, bounded by integrating the derivative on the support. Also, for fixed $`B,Q,\ell`$ and rounded interval tests, the derivatives with respect to $`\alpha`$ and $`X/M`$ have supremum at most $`R_1^{O(1)}N/J`$ on the same range, since $`\partial e_*/\partial(X/M)=-(M/X)e_*`$ and on the support $`|e_*|\ll 1+K`$. All these estimates persist up to the boundaries $`\alpha=0,1`$.

## 2. Divisors and exceptional pairs

Before majorizing the score retain only

```math
(g,q)\le R_1,\qquad q/\operatorname{rad}q\le R_1,
  \qquad (v_x,q)\le R_1. \tag{15}
```

Parentheses between integers denote gcd, and $`\operatorname{rad}q`$ is the product of distinct prime divisors. For fixed $`x`$ the first and third deletions each exclude at most $`R_0^{O(1)}N/R_1`$ possible $`q`$, by counting multiples of divisors of the polynomially bounded integers $`g,v_x`$. For the second, $`q`$ contains the square of an integer at least $`\sqrt{q/\operatorname{rad}q}`$, so the excluded number is $`O(L/\sqrt{R_1})`$. The pair cap gives total cost $`o(1/R_0)`$.

For each $`x,q,c,\ell`$ that remains, let $`j`$ be the signed representative in $`(-Q/2,Q/2]`$ of $`-\ell X\bar H\bmod Q`$. The phase point in (9) is $`j/Q`$ modulo one. A contributing term requires

```math
|j|\le J R_0^{O(1)},\qquad (j,Q)=(\ell X,Q)=b\le R_1^{O(1)}.
\tag{16}
```

In particular $`j=0`$ is impossible. Each such $`j`$ allows at most $`b`$ residues $`H`$ via

```math
jH\equiv-\ell X\bmod Q,
```

and at most one index $`z`$ per residue since $`0<H<Q`$. As $`b\mid j`$, there are at most $`JR_0^{O(1)}`$ indices $`z`$ in total. This count also applies on any enlarged support given by the first bound of (16) with a larger fixed exponent.

After taking the full majorant we may now discard $`(Z,Q)>R_2`$. Indeed $`(j-\ell B)H\equiv-\ell Z\bmod Q`$, so these terms have $`(j-\ell B,Q)>R_2`$. Counting multiples of divisors of $`Q`$, there are at most

```math
R_0^{O(1)}(J/R_2+1)
```

possibilities for $`j`$, including $`j=\ell B`$. With at most $`b`$ lifts each, (14) and (9) make the total contribution

```math
O\big(R_1^{O(1)}(1/R_2+1/J)\big)=o(1/R_0).
```

Indeed the number of $`x,q,c,\ell`$ and sublist choices is at most $`N^2 R_1^{O(1)}`$ and $`1/(N^2Q)\le R_0^{O(1)}/N^3`$. We need (10) only for the surviving triples.

## 3. Holding the density fixed

Take cells for $`x/N`$ and $`z/N`$ of width $`1/R_3`$. For each $`q`$ use only cell products on which $`0<z-x<q`$ holds throughout. Omitted ordered triples would have $`z-x`$ or $`y-z`$ at most $`2N/R_3`$, so this is a deletion we make before majorization at pair cap cost $`o(1/R_0)`$. Cell choices are independent of $`c,\ell`$.

At fixed $`q,c,d,\ell`$, sublist choices and cell product, replace the shape $`P`$ in (13) by one fixed representative from the product, keeping the actual phase $`\theta`$. We may do this after any further splitting. In fact the ranges of $`X/M`$ and $`\alpha`$ within a cell product have length at most $`R_0^{O(1)}/R_3`$ by $`g\le R_0^{O(1)}J`$ and (8). Hence the pointwise error is at most $`R_1^{O(1)}N/(JR_3)`$ and confined to the enlarged support of (16). The row count in §2 makes the total cost $`O(R_1^{O(1)}/R_3)=o(1/R_0)`$. The continuous means have error at most $`R_1^{O(1)}/R_3`$ per shape by integration on the support, sufficient by summing over at most $`N^3R_1^{O(1)}`$ triples and parameters with the same prefactor. These estimates use total counts before the splitting.

For the fixed shape replace its continuous mean by its average over the $`Q`$ mesh points. The error is at most $`\operatorname{Var}(P)/Q\le R_1^{O(1)}/J`$, again negligible. By partial summation and (14), to control the discrepancy at each $`q`$ it suffices to use

```math
1_{\{j\in I\}}-\frac{|I|}{Q} \tag{17}
```

in place of $`P(\theta)`$ minus the mesh average, multiplying the largest absolute sum over $`I`$ by $`R_1^{O(1)}N/J`$. Here $`I`$ is any integer interval in the support range $`[-JR_0^{C_0},JR_0^{C_0}]`$ with a sufficiently large fixed $`C_0`$, and $`|I|`$ counts its integers. This range lies strictly inside $`(-Q/2,Q/2)`$.

## 4. The fixed list of middle indices

For the remaining terms factor $`Q=Q_0 Q'`$ with $`(Q_0,Q')=1`$, where $`Q_0`$ contains exactly the full prime powers in $`Q`$ whose primes divide

```math
c\ell B X Z.
```

The product of distinct such primes is at most $`(c\ell B X Z,Q)`$, and the excess is at most $`q/\operatorname{rad}q`$. Hence $`Q_0\le R_2^{O(1)}`$ by (15), the $`Z`$ restriction and (8), and $`Q'=N^{1+o(1)}`$.

Split by $`c,d,\ell,Q_0`$ and by residues of $`x,z`$ modulo $`cQ_0`$, in addition to the sublists, order and cells. All these choices together number $`N^{o(1)}`$. Continue summing over $`q`$, with $`Q'=q/(cQ_0)`$ varying. In each group the following assertions hold.

* The residues determine $`c\mid z-x`$, the value $`d=(v_x,c)`$, and $`H,X,Z`$ modulo $`Q_0`$. Thus they decide whether $`(H,Q_0)=1`$, whether all primes in $`Q_0`$ divide $`c\ell B X Z`$, and whether $`(Z,Q_0)\le R_2`$. When retained, $`j`$ is fixed modulo $`Q_0`$, say at $`j_0`$.
* Restrict $`q`$ so $`(Q',c\ell B Q_0)=1`$. The additional conditions on the two positions are now $`(X,Q')=(Z,Q')=1`$ and $`(H,Q')=1`$. The first two of these enforce the remaining prime exclusions and make $`(Z,Q)=(Z,Q_0)`$. With $`\nu=Z/X\bmod Q'`$ the last one says that $`\nu-1`$ is a unit. In that case

```math
j\equiv a/(\nu-1)\bmod Q',\qquad
a=-\ell B,\quad 0<|a|\le JR_0^{O(1)} .\tag{18}
```

* All other restrictions are a weight $`u_{q,x}`$ and a weight $`b_z`$, of absolute value at most one. The first can incorporate both the sublists at $`x,y=x+q`$ and (15). The second uses the sublist, cell and residue of $`z`$. In particular $`b_z`$ is independent of $`q`$. The test on whole cells in §3 may remove some $`q`$ in the group but does not change $`b_z`$.

For a multiplicative character $`\chi`$ modulo $`Q'`$ write $`\chi(s)=0`$ on nonunits. The kernel in (17), taken as zero if $`\nu-1`$ is a nonunit, is a function on the units $`\nu\bmod Q'`$. The map $`\nu\mapsto j\bmod Q'`$ in (18) bijects the allowed units with residues $`j`$ for which $`j,j+a`$ are units. Combining with $`j_0\bmod Q_0`$, its coefficients for expansion in $`\bar\chi(\nu)`$ are $`S_\chi(I)/\varphi(Q')`$, where

```math
\begin{aligned}
  S_\chi(I)
  &=\sum_{\substack{j\in I\\ j\equiv j_0\bmod Q_0}}
    \chi(j+a)\overline{\chi(j)}
    -\frac{|I|}{Q}\sum_{j\bmod Q'}\chi(j+a)\overline{\chi(j)}.
\end{aligned} \tag{19}
```

This includes the principal character. Use $`\bar\chi(\nu)=\chi(X)\bar\chi(Z)`$ on units. With

```math
U_{q,\chi}=\sum_x u_{q,x}\chi(X),\qquad
V_{q,\chi}=\sum_z b_z\overline{\chi(Z)},
```

it suffices to prove, per group and for some absolute $`\kappa>0`$,

```math
\sum_q\frac1{\varphi(Q')}\sum_{\chi\bmod Q'}
\max_I |S_\chi(I)|\, |U_{q,\chi}V_{q,\chi}|
  \le N^{2-\kappa+o(1)}J. \tag{20}
```

Indeed multiply (20) by the variation bound $`N^{1+o(1)}/J`$ and the prefactor $`N^{-3+o(1)}`$, then sum over subpower many groups. This and the preceding errors contradict (7). The [character estimates](characters.md) prove (20).
