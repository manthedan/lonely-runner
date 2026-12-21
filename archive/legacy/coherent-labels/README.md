# Agreement of rational values along unrestricted edges

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A prime $`r`$ acts on a row $`x`$ sending it near $`y`$. A second prime $`p`$ selected at $`x`$ can provide rational values at $`x`$ and $`y`$ which satisfy the same relation exactly. We show how to remove the dependence of the value at $`x`$ on $`p`$. On passing from one assignment to the difference of two assignments, all the additive terms disappear. A path with distinct prime labels then forces the difference to vanish.

## 1. Unrestricted common neighbors

Use [Rational Assignments §§1–2](../rational-tags/README.md#1-two-levels-of-bins) through its (2), with all its conventions. In particular

```math
\begin{gathered}
8/3\le k\le3,\qquad 1/4\le t\le1/3,\qquad
K\asymp_*P^k,\qquad \ell\asymp_*P^{1-t},\qquad R=K(\ell/P)^2,\\
Q\asymp_*P^{k-1/3},\quad Y=P Q,\quad X=P Y,\quad T=P X,\\
t\le c\le c'\le c+1/3-t,\qquad 0\le e\le D,\qquad \rho=t+c+D.
\end{gathered}
```

Estimates with $`\lesssim,\gtrsim,\asymp_*`$ allow uniform factors $`P^{o(1)}`$. A positive count keeps its exponent if it retains at least a $`P^{-o(1)}`$ fraction. We may pass to subsequences and use common slack in the subpower factors.

**Theorem 1.** The following two inequalities cannot both hold.

```math
c+3t+2D-e>4/3,\qquad \rho>t+1/2. \tag{1}
```

In particular

```math
c\le\max\{4/3-3t,1/2\},\qquad
c'\le\max\{5/3-4t,5/6-t\}. \tag{2}
```

Indeed if $`c`$ exceeds the maximum in (2), both inequalities in (1) hold. The improvement in the bound on $`c`$ over [Rational Assignments (4)](../rational-tags/README.md#2-a-restriction-on-the-exponents) is strict for $`11/42<t<1/3`$. For instance at $`t=3/10`$ we obtain $`c\le1/2`$, improving $`47/90`$.

**Proposition 2.** Under just the first inequality in (1), we can retain $`\gtrsim K\ell`$ original edges $`(x,p,b)`$, each satisfying

```math
p f_x-I=f,\qquad I\text{ the branch of }p x-b, \tag{3}
```

with one rational $`f_x`$ per retained row. At fixed $`b`$ all $`f`$ used in (3) belong to a list of $`\lesssim P^{1+t-\rho}`$ rationals. The heights are at most $`P^{30}`$ and both denominators are units modulo $`p`$. Here the height is the maximum of the absolute numerator and the positive denominator in lowest terms.

The [transport argument](agreement.md) proves Proposition 2. To deduce Theorem 1, prune rows of low degree in (3), keeping $`\gtrsim K`$ rows each with $`\gtrsim\ell`$ edges. Apply [Rational Assignments, Closure §§1–2](../rational-tags/closure.md#1-a-new-family) to exactly these edges. In that proof the integer identity on a pair of labels uses only (3) and the unit conditions. The class count uses the list size above, and the height bound lies within the $`P^{1000}`$ allowed in the pair selection. The saving for small classes uses $`\rho>t+1/2`$. This proves Theorem 1.

At $`t=1/3`$, Proposition 2 applies if $`c>1/3`$ or $`D>0`$, since $`e\le D`$. The second condition in (1) is still needed for the stated contradiction. No conclusion here excludes the case $`t=c=c'=1/3`$ and $`D=e=0`$.

## 2. Finite checks

Run [the checks](check_agreement.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_agreement.py
```

* On grids of denominators $`23,29,31`$ the script tests $`2{,}960`$ assignments and $`2{,}781`$ groups at $`480`$ keys with multiple groups. There are $`382`$ ordered pairs of distinct witnesses in common groups. Keeping a largest group per key gives $`659`$ witnesses, with $`167`$ keys retaining multiple witnesses.
* On $`180`$ links using $`534`$ labels, the sum of squared label counts is $`1{,}764`$. The script checks the difference identity for $`1{,}154`$ ordered pairs of distinct labels giving equal assignments and $`76`$ giving unequal assignments. In the grid admitting disagreements the right degrees are one.
* There are $`2{,}880`$ six-edge walks giving $`12{,}960`$ changes of the difference. On $`1{,}368`$ walks the starting denominator is coprime to the odd product. The script tests both divisibilities for all walks.
* On a mesh of denominator $`60`$ with $`\rho\le2`$, the script tests $`2{,}103{,}948`$ settings. Of these $`2{,}094{,}309`$ pass the first inequality in (1), $`2{,}089{,}263`$ pass both, and $`137{,}478`$ pass both while failing the previous budget condition. This tests the parameter inequalities alone, without assuming the existence of graphs at the tested exponents.

These diagnostics test finite arithmetic. The proofs above give the asymptotic assertions.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
