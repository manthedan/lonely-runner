# Stability and normal covers for every fixed comparison prime

**AI-assisted preprint for independent review, 16 December 2026.** This note extends the [main theorem](README.md) to near equality and applies it to the normal covering problem for alternating groups.

## 1. Results

Keep the hypotheses on $`G`$, the subgroups $`H_p`$ and $`A`$ of the main theorem. Suppose that the least prime divisor of $`n`$ congruent to two modulo three exists, and denote it by $`\ell=3k+2`$. Thus $`T=(1+1/\ell)/3`$. Define

```math
\epsilon=T-|A|/n,\qquad
\epsilon_\ell=\min\left(10^{-8},\frac1{500\ell},\frac1{3\ell(\ell+1)}\right).
```

**Stability.** If $`\epsilon\le\epsilon_\ell`$, there is a surjection $`\pi:G\to\mathbf Z/\ell`$ such that the inverse image $`F`$ of $`[k+1,2k+1]`$ satisfies

```math
|A\triangle F|/n\le\frac{21}{20}\epsilon. \tag{1}
```

This includes the case of an arbitrary choice of tested primes at least twenty-nine. Other prime factors of $`n`$ need only satisfy the hypotheses in the main theorem.

**Application.** Fix $`\ell\equiv2\bmod3`$ prime, $`\ell\ge29`$. Let $`n`$ range over multiples of $`\ell`$ with no prime factor below twenty-nine and no prime factor congruent to two modulo three below $`\ell`$. For all sufficiently large such $`n`$ the smallest number $`\gamma(A_n)`$ of proper subgroups of the alternating group whose conjugates cover it is

```math
\gamma(A_n)=\frac{(2\ell-1)n}{6\ell}+\frac12. \tag{2}
```

For instance this gives $`(19n+29)/58`$ at $`\ell=29`$. The threshold in $`n`$ may depend on $`\ell`$.

Count up to conjugacy and take the intransitive members to be full subset stabilizers. Every minimum cover in that form contains one transitive member. Its omitted subset sizes $`x\in\{1,\ldots,n-1\}`$ are precisely the inverse image of a nonzero dilate of $`[k+1,2k+1]`$ modulo $`\ell`$. Every such pattern works with any proper subgroup whose conjugates cover all full cycles.

Indeed test all prime divisors in the cyclic group of order $`n`$. Then (1) gives the stability hypothesis of the [fixed-prime transfer](../coprime-eleven/alternating.md#6-transfer-at-other-fixed-primes) on every subsequence in the family. That proves (2) and the assertions about minimum covers. The transfer uses [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7) and [uniform removal for primitive triples](../coprime-finite-primes/primitive-removal.md).

## 2. Allowing a deficit in the triple estimate

Use the notation of [Sections 2 and 3 of the main proof](README.md#2-conditional-counts). Only the estimate on $`(\Delta_p)_+^2`$ needs to change. We have

```math
a_p=(p-1)\Delta_p-3p\epsilon.
```

For $`\Delta_p>4\epsilon`$ and $`p\ge29`$ this gives

```math
a_p\ge (p-1)(\Delta_p-4\epsilon),\qquad
a_p-5\Delta_p\ge(p-6)(\Delta_p-4\epsilon).
```

Thus the density penalty in (2) of the main proof gives

```math
(\Delta_p)_+\le 4\epsilon+\sqrt{50B_p/644}.
```

Using $`(u+v)^2\le251u^2+1.004v^2`$ we obtain

```math
(\Delta_p)_+^2\le0.078 B_p+4100\epsilon^2.
```

In the descending induction, if $`u_2>1/57000`$ and $`u_j\ge Z_j u_2`$, the extra cost in the second comparison in (7) of the main proof after division by $`u_j/Z_j`$ is at most

```math
57000\cdot (45/2) D\cdot4100\epsilon^2.
```

Here $`D`$ is from the row of the weight table used in that comparison. The [checker](check.py) verifies every strict comparison with this extra cost even for $`\epsilon=10^{-8}`$. Hence $`u_2\le1/57000`$. The last step, using the first row, gives

```math
\tau\le\frac{29}{28}\frac{(X+R)M^2}{57000}
  +M(45/2)D\cdot4100\epsilon^2 <9\cdot10^{-8}.
```

In particular $`\sqrt{10^7\tau}+10^4\epsilon<1`$. The [quantitative inverse theorem](../sum-free-stability/) supplies a cyclic quotient of order $`m>1`$ with at most $`n/50`$ vacancies in its middle third.

## 3. Identifying the quotient

Use the [local proof](local.md), writing $`r=1`$ or $`2`$ for $`m\bmod3`$. Use $`D`$ for the sum of vacancies in this middle third, $`L`$ for the sum of masses outside, and $`\delta=L-D`$. By cardinality,

```math
\delta=
\begin{cases}
  (1+m/\ell)/3-m\epsilon & r=1,\\
  (m/\ell-1)/3-m\epsilon & r=2.
\end{cases}
```

Thus $`\delta\ge1/3`$ for $`r=1`$. For $`r=2`$ we have $`m\ge\ell`$. When $`m>\ell`$ we have $`\delta\ge0`$ by $`\epsilon\le1/(3\ell(\ell+1))`$. In both these cases the entire local argument still applies. Indeed the cardinality hypothesis is used there only through the bounds on $`\delta`$ and the vacancy hypothesis. It excludes $`L>0`$. For $`L=0`$ we would have $`D=0`$, which already excludes $`r=1`$. In the other case equality $`\delta=0`$ would require $`m=\ell+1`$, impossible for two integers congruent to two modulo three.

We are left with $`m=\ell`$, $`r=2`$, $`\delta=-h`$ and $`h=\ell\epsilon\le1/500`$. If $`L=0`$ the claim follows. Otherwise [Sections 1 and 2 of the local proof](local.md#1-label-pairs) hold without change, in particular the contribution of all occupied lifts at positive distance that fail the product test is at most $`D/100`$.

If a good occupied lift at positive distance exists, let $`M`$ now denote the largest such distance, as in [Section 3](local.md#3-the-furthest-good-lift). We have $`D=L+h\le 2(M+1)+D/100+h`$. The upper bound $`M\le m/18`$ still holds. Thus (8) there has new right side

```math
(200/99)(M+1)+(100/99)h.
```

For $`g=1`$ the left side is at least $`0.8(3M+3)`$, already larger. For $`g>1`$ use $`0.8(3M+2)`$ and $`3M+2\ge29`$. Hence no such lift exists.

If neither endpoint is occupied then $`L\le D/100`$, so $`D+L\le (101/99)h`$ and (1) follows. Otherwise take $`\eta`$ maximal on the two endpoints. We have

```math
L\le2J(\eta)+D/100,\qquad D\le(2+h)100/99.
```

If $`\eta>0.8`$, the three disjoint vacancy estimates at $`M=0`$ from [Section 4](local.md#4-the-endpoints) apply. Indeed $`m=5`$ is excluded by $`D\ge\eta`$ and $`D\le m/50`$. These estimates give $`\delta\le D/100+2-3\eta<-h`$, a contradiction. If $`\eta\le0.8`$, then $`D\ge\eta`$ and

```math
L\le48\eta^{50}+D/100\le 0.011D.
```

Here $`48(0.8)^{49}<0.001`$. Since $`D-L=h`$, we have $`D+L\le(21/20)h`$. Dividing by $`\ell`$ gives (1).

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The rational checks cover the numerical estimates. The mathematical reductions require independent review.
