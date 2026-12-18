# Counting return angles with a sample

[Main results and proof index](README.md)

We prove the remaining upper bound in [Theorem 2](README.md#1-results). Keep the notation and constants of [the common sublist](grid.md#2-a-common-sublist-for-sampling). Use

```math
H=\max(2,\lceil\rho/\rho_*\rceil),\qquad
R=3+M\rho/N.
```

We will cover the set by $`O(G(H\log R)^{O(1)})`$ arcs of radius $`O(\rho/B)`$. In fact

```math
H\ll_K (1+N\rho)(\log R)^K.
```

To see this put $`x=N\rho`$. Then $`L\le \log R+\log^+(1/x)`$ and $`x\log^K(1/x)`$ is bounded on $`(0,1]`$.

## 1. Congruence tests

Take a maximal family $`\mathcal T\subseteq\mathcal R_\rho(\beta)`$ modulo one separated by more than $`3\rho/(c_0B)`$. The corresponding arcs cover. By separation, $`O(G)`$ angles in this family lie within $`\max(K,1/c_0)\rho/B`$ of $`(KG)^{-1}\mathbb Z`$. Discard these. For each remaining angle $`\theta`$ put $`A(v)=\operatorname{round}(v\theta)`$ on $`U_\theta`$ using a fixed real lift.

By [the two tests on good speeds](../return-rank/pairs.md#1-two-tests-on-the-good-speeds), applied with [the fine grid estimate (3)](grid.md#2-a-common-sublist-for-sampling), the following assertions hold.

* For every positive integer $`h\nmid L_0`$ more than $`\epsilon N/2`$ speeds in $`U_\theta`$ fail $`h\mid u_v`$.
* For every $`g\mid L_0`$, integer $`h\ge H`$ and $`k\bmod h`$, more than $`\epsilon N/2`$ speeds in $`U_\theta`$ fail the joint condition

```math
g\mid u_v,\qquad A(v)\equiv k(u_v/g)\pmod h. \tag{1}
```

Indeed use (3) at $`t=0`$, $`x=1/h`$ for the first and $`t=\rho/h`$, $`x=(q\theta-k/g)/h`$ for the second. In the latter case $`qg\mid KG`$, so passing on all but $`\epsilon N/2`$ of $`U_\theta`$ would put $`\theta`$ among the discarded angles.

For a fixed first choice $`v_1\in U_\theta`$ with $`v_1\ge c_0B`$ more than $`\epsilon N/2`$ speeds $`v_2\in U_\theta`$ satisfy

```math
u_{v_1} A(v_2)-u_{v_2}A(v_1)\ne0. \tag{2}
```

Otherwise the reduced denominator of $`A(v_1)/u_{v_1}`$ would divide $`L_0`$ by the first test. The angle would again have been discarded. Thus two independent uniform choices from $`U_\theta`$ meet both requirements with probability bounded below.

## 2. A moment for prime-index conditions

Fix any two such choices. For a finite set of primes $`p`$ let $`\Lambda_p\subseteq\mathbb Z^2`$ be sublattices of index divisible by $`p`$, all containing the two fixed rows $`(u_v,A(v))`$. Write

```math
t_p=\Pr_{v\in U_\theta}((u_v,A(v))\in\Lambda_p).
```

We claim

```math
\sum_p t_p^2\ll\log R. \tag{3}
```

For any subset $`S`$ of these primes the intersection lattice has index divisible by $`\prod_{p\in S}p`$. The rows in this lattice span two dimensions by (2). Every determinant of two rows has size at most $`2D^2 M\rho`$, by subtracting $`q\theta`$ times the first column from the second. Choose two rows of maximum absolute determinant $`\Delta`$ among the rows in the intersection. By Cramer's rule all the others in the intersection have basis coordinates in $`[-1,1]`$. Rows in a common coset modulo this basis differ by integer coordinates, so each such coset contains at most nine distinct rows, and the rows are distinct by their first coordinates.
 The number of cosets within the intersection is at most $`\Delta/\prod_{p\in S}p`$. Since $`|U_\theta|\ge\delta N`$, the probability of passing all tests from $`S`$ is at most $`C_1R/\prod_{p\in S}p`$.

Take two new independent rows and let $`J`$ be the number of tests both pass. Counting the subsets they pass gives

```math
2^{\sum_p t_p^2}=2^{\mathbb E J}\le\mathbb E 2^J
  \le C_1^2 R^2\prod_p(1+p^{-2})\ll R^2.
```

Taking logarithms proves (3).

## 3. The sampled minors

Take $`s`$ further independent uniform speeds from $`U_\theta`$, with

```math
s=\lceil C_2(\log H+\log\log R)\rceil
```

for a sufficiently large fixed constant $`C_2`$. Use $`S`$ for the whole ordered sample including $`v_1,v_2`$. We show that with conditional probability at least $`1/2`$,

```math
\begin{aligned}
  g&=\gcd_{v\in S}u_v\mid L_0,\\
  d_\theta&=\gcd_{v,w\in S}|u_v A(w)-u_w A(v)|\le gH.
\end{aligned} \tag{4}
```

Write $`\xi=1-\epsilon/2`$. If $`g\nmid L_0`$, then $`p^{1+\nu_p(L_0)}\mid g`$ for some prime $`p`$ dividing both $`u_{v_1},u_{v_2}`$. Take the lattice test $`p^{1+\nu_p(L_0)}\mid u`$ for each such prime with both fixed rows passing. By the first test of §1 each success probability $`t_p`$ is at most $`\xi`$. Hence by (3) the failure of $`g\mid L_0`$ costs

```math
\sum_p t_p^s\ll\xi^{s-2}\log R.
```

Now fix $`g\mid L_0`$. Any $`h\mid d_\theta/g`$ gives a residue $`k\bmod h`$ for which (1) holds throughout $`S`$. Indeed the column of $`u_v/g`$ is primitive. Take a linear combination of its entries equal to one and apply the same coefficients to the rounded entries to obtain $`k`$, using vanishing of the divided minors modulo $`h`$.

If $`d_\theta/g>H`$, either it has a divisor $`h\in[H,H^2]`$, or it has a prime divisor $`p>H`$. For the first alternative sum over $`h,k`$, at cost $`O(H^4\xi^s)`$ by (1). In the second alternative $`p`$ divides the nonzero determinant in (2). Some sampled position has $`p\nmid u_v/g`$, so that position determines $`k\bmod p`$. Try each of the $`s+2`$ positions, conditioning first on its value if it was a new choice. For each possible prime this gives at most one test (1) with $`h=p`$. Use only those primes with both initial rows passing. The corresponding lattice in $`(u,A)`$ has index $`gp`$, as is seen from the basis $`(g,k),(0,p)`$. Again $`t_p\le\xi`$ by §1. There are at least $`s-1`$ independent choices left. By (3) the conditional probability of any such test succeeding on all of them is at most

```math
\sum_p t_p^{s-1}\ll\xi^{s-3}\log R.
```

This is uniform in the value of the chosen position. Taking the union over the positions and the bounded number of $`g\mid L_0`$ gives a total failure cost for (4) of at most

```math
C_3\big(H^4\xi^s+(s+2)\xi^{s-3}\log R\big)\le1/2
```

on choosing $`C_2`$ large enough, including for bounded $`H,R`$.

## 4. Counting the remaining angles

Choose the entire sample from $`W`$ instead. For each remaining angle the chance that all choices lie in $`U_\theta`$ is at least $`\delta^{s+2}`$. Averaging, we can fix one sample with $`v_1\ge c_0B`$ for which membership, (2) and (4) hold on a fraction $`\gg\delta^{s+2}`$ of the remaining angles.

We finish by [the direction count](../return-rank/pairs.md#3-a-bounded-number-of-directions). For each such angle the vector of minors

```math
(u_v A(w)-u_w A(v))_{v,w\in S}
```

is nonzero. If two angles have at least $`(\delta^2/2)N`$ good speeds in common, the speed column and their two rounded columns on that intersection are dependent by [the elementary rank bound](../return-rank/lattice.md#2-an-elementary-rank-bound), since $`M\rho^2\le cN`$ for sufficiently small $`c`$. Restricting to the sample shows their vectors of minors are proportional. Choosing one angle per line, any two have fewer than $`(\delta^2/2)N`$ good speeds in common while each has at least $`\delta N`$. Cauchy on the number of chosen angles at each speed yields at most $`2/\delta^2`$ lines.

On each line there are at most $`2L_0H`$ vectors by (4), since the absolute multiplier of the primitive vector is $`d_\theta`$. At one fixed vector the rounded columns differ by integer multiples of $`u/g`$ on the sample. At $`v_1`$ this leaves $`qg`$ possible residues modulo $`v_1`$. Each gives an arc of radius $`\rho/v_1`$ containing at most one angle by separation. Since $`qg\le KG`$, the restricted family has size $`O(GH)`$. Restoring the fraction lost and the discarded $`O(G)`$ angles proves the claimed arc bound and hence (2) of [Theorem 2](README.md#1-results).
