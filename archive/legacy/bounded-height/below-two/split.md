# A choice between doubling and tripling

[Main results and proof index](README.md)

This supplement to the [basic lower count](rows.md) retains the whole $`B(s)`$ and can use actual upper occupancy on the short intervals that remain. The geometry gives two possible successor rows. The [weighted proof](split-weights.md) shows that the choice is valid with the same active-prime rates as in the main count.

## 1. Two tests

Keep $`Q=2-s`$, $`0<s<c=1/3`$, $`C=2+c`$, and the notation of the [main theorem](README.md). The denominator is in $`U_6`$. Define open intervals of possible real indices $`x=h/N`$ of the original high position $`q+h`$,

```math
\begin{aligned}
  I_s&=(c,c+s)\cap\big((2-3s)/5,\ 5/12-s/2\big),\\
  J_s&=(c,c+s)\cap(1-2s,\infty),\\
  K_s&=(c,c+s)\cap\big(5/12-s/4,\ (1-s)/2\big),\\
  T_s&=(c,c+s)\cap\big(5/12-s/4,\ \min(1/2,1-2s)\big).
\end{aligned}
```

The intervals $`I_s,J_s,T_s`$ are pairwise disjoint and $`K_s\subseteq T_s`$. For $`A=K_s`$ or $`T_s`$ put

```math
\Lambda_s(A)=
  \int_{(c,c+s)\setminus(I_s\cup J_s\cup A)} H'(x-s)\,dx.
```

Then

```math
\boxed{\begin{aligned}
  \tfrac32s&\ge D+B(s)+E(s)-\Lambda_s(K_s),\\
  \tfrac32s&\ge D+B(s)+E(s)-E_1(s)-E_2(s)-\Lambda_s(T_s).
\end{aligned}} \tag{1}
```

The latter estimate spends only the following parts of the even strip,

```math
\begin{aligned}
  e_1&=\max(0,\min(s,6s-2/3,2-6s)),\\
  e_2&=\max(0,2/3-4s,8s-2),\\
  E_1(s)&=3M(2-e_1,2;\ y\equiv 2q\bmod8,\ 3\nmid y),\\
  E_2(s)&=3M(2-s,2-e_2;\ y\equiv0\bmod8,\ 3\nmid y+q).
\end{aligned} \tag{2}
```

An interval of nonpositive length is empty. In a weighted application $`q`$ is fixed on the inactive coordinates, which include two and three. Each of the two additional ranges in §3 can be used separately with its own even cost.

Since $`H`$ is $`1`$-Lipschitz, a bound independent of upper occupancy is obtained by using lengths. With $`u_+=\max(0,u)`$,

```math
\begin{aligned}
  |I_s|&=\big(\min(8s/5-1/15,\ 1/60+s/10,\ 1/12-s/2)\big)_+,\\
  |J_s|&=(3s-2/3)_+,\\
  |K_s|&=\big(\min(5s/4-1/12,\ 1/12-s/4)\big)_+,\\
  |T_s|&=\big(\min(5s/4-1/12,\ 1/12+s/4,\ 7/12-7s/4)\big)_+.
\end{aligned}
```

Thus $`\Lambda_s(A)\le s-|I_s|-|J_s|-|A|`$.

## 2. The two successors

Use the first change of [the lower rows](rows.md#2-two-changes-to-the-rows) on all of $`J_s`$, and keep the original extra wherever no other change is specified. On $`I_s,K_s`$ change only rows with $`q+h\in U_6`$, so $`h`$ is even. Here $`c<x<(1-s)/2`$. The pure triple $`h,2h,3h`$ holds by $`C+3x<4`$, and absence of both ordinary positions forces $`q-2h`$ given absence at $`q`$, as proved in the basic count.

For the other successor take the mixed test at the primitive pair $`2h,q-3h`$. It is primitive since $`q`$ is odd and $`(h,q)=1`$. Put $`X=2x,Y=Q-3x`$. We have

```math
2X+3Y=3Q-5x<4,\qquad X+Y=Q-x>1.
```

The line $`YR+XS=1`$ meets the open segment from $`(3/4,1/2)`$ to $`(1,1)`$. Perturb into $`2R-S>1`$ with $`S>1/2`$. Since $`2X+2Y>C`$ and $`X+3Y>C`$, the possible positions are

```math
2h,\qquad q-3h,\qquad q-h,\qquad 2q-4h. \tag{3}
```

The fourth lies above height on $`I_s`$, and between two and $`C-s`$ on $`K_s`$.

A vacancy at $`h,q-h`$ can therefore be charged as follows. If $`2h`$ is present, the ordinary pair $`2h,q-2h`$ has both positions present. Otherwise $`3h`$ is present by the pure test, and (3) forces either $`q-3h`$ or the fourth position. This uses the excess at the tripled row $`3h,q-3h`$ or the fourth position.

The doubled target has smaller position $`2h`$ with $`2c<2x<Q/2`$. The tripled target has odd smaller position $`q-3h`$, with $`c+s<Q-3x<Q/2`$. Both are direct, with no earlier reservation. The fourth positions on $`K_s`$ are even and distinct, below all ordinary high extras. Equality with a changed extra $`2(q-h')`$ of $`J_s`$ would require $`h'=2h`$ above the allowed range.

## 3. The two extra ranges

For the second test in (1) also change the rows in $`T_s\setminus K_s`$ with $`q+h\in U_6`$. Then

```math
(1-s)/2<x<\min(1/2,1-2s),\qquad x<c+s.
```

Again the doubled row is direct with $`q-2h`$ forced by a vacancy.

**When $`x<Q/4`$.** The same choice between the doubled and tripled targets works, including (3). Use the open segment from $`(4/5,3/5)`$ to $`(1,1)`$ and perturb into $`2R-S>1`$ and $`3S-R>1`$. The mixed line meets the segment since $`4Y+3X=4Q-6x<5`$ and $`Y+X=Q-x>1`$. Here $`2X+2Y>C`$. These conditions leave only (3). The fourth speed is above $`Q`$ and below two. Its label is $`2q\bmod8`$ and a unit at three, and its depth $`2-(2Q-4x)`$ is below each of $`s,6s-2/3,2-6s`$. Thus it belongs to $`E_1`$.

The smaller position $`q-3h`$ in the tripled target is odd and above $`Q/4>c`$. It need not exceed $`c+s`$, so keep its original extra $`2q-3h`$ if within height, using $`6h`$ instead if the index lies in $`J_s`$. This target has no ordinary incoming or outgoing edge.

**When $`x>Q/4`$.** Here $`7/9<2x<1`$, so $`2h,4h`$ are a pure pair. The fourth multiple lies above $`Q`$ and below two, with compact label zero modulo eight and $`3\nmid 4h+q`$. The upper bounds on $`x`$ put it below $`2-e_2`$. This spends part of $`E_2`$. After paying for the doubled row from the pure pair, the occupancy at $`q-2h`$ is available for the source.

## 4. Disjointness and summation

Each target has just one even member. For doubled targets it is $`2h`$ below one, and for tripled targets $`3h`$ above one. Thus targets are distinct and the types do not meet. No doubled target has an earlier incoming edge since its smaller position is either above $`2c`$ or odd. The tripled targets have odd smaller position above $`c`$. None of the targets can be a changed source other than a row retaining its $`J_s`$ extra. The new costs in (2) are disjoint below two, and the fourth positions above two have already been checked in §2. All maps preserve primitivity to $`q`$ and product measure on their images, by the compact indices and real derivatives.

For the unweighted count the integer payments therefore supply at least one speed per ordinary row on average. More explicitly, a vacancy below $`c`$ uses the excess at the ordinary doubled row as usual. A vacancy in a changed source uses the two-successor rule or the fourth speed. A terminal vacancy in any other row uses its retained extra. All these payments are disjoint. The argument passes to the ordinary density by conditional marks given denominator absence, since the integer tests hold almost surely and each individual position retains its marginal. The [weighted proof](split-weights.md) handles the same changes by thresholds and projections.

Thus the lower count costs $`Q/2`$ before the unused intervals are added. In $`(Q,2)`$ these unused terms supply $`B+E`$ less the applicable even costs, in units normalized by three. Above two the only charged positions in $`U_6`$ are the original $`q+h`$ on the complement of $`I_s,J_s`$ and the selected third interval. Their displacement above two is $`x-s`$ and their full cost is $`\Lambda_s(A)`$. This proves (1).

The [residual bounds](residual.md) further reduce the upper cost using primitive partners. The [odd substitution](odd.md) is another option in the first test of (1).
