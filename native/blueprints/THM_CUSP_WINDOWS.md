# Bounded gaps at every finite height

[THM_CUSP_WINDOWS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_CUSP_WINDOWS].** Fix $`1\le C<\infty`$, $`Q\in\mathbb N`$ positive and finite unions of intervals $`I_j\subset(0,C]`$ for $`j\bmod Q`$, with arbitrary endpoint conventions. Put $`G_N=\{v\in\mathbb N:v/N\in I_{v\bmod Q}\}`$. Let $`D_N`$ be $`N^2`$ times the maximum time-distance to a hit $`\|vt\|\le1/N`$ at some $`v\in G_N`$, infinite for an empty set. At uniform time let $`p_N(T)`$ be the probability this scaled distance exceeds $`T`$. Define

```math
m_0(r)=\min\{m\ge1:I_{mr}\supset(0,\epsilon]\text{ for some }\epsilon>0\},
```

with empty minimum $`\infty`$ and $`1/\infty=0`$. Then $`D_N=O(1)`$ if and only if both tests below pass.

1. For each unit $`a\bmod Q`$ and almost every $`x\in(0,1)`$ some integer $`m\ge1`$ has $`mx\in I_{ma}`$.
2. For each $`r,s\bmod Q`$ with $`(r,s,Q)=1`$ and almost every $`y\in(1/m_0(r),1)`$ some integer $`1\le k\le C`$ and residue $`j\bmod Q`$ have $`k/y\in I_{jr-ks}`$.

If either fails, then $`\liminf_N p_N(T)>0`$ for every fixed $`T>0`$. The probability dichotomy survives $`o(N)`$ label changes at height $`O(N)`$.

**Step 2 [uses 1, THM_UNIT_WINDOWS].** Both tests involve only finite interval comparisons. The second is explicit since a finite $`m_0`$ is at most $`Q`$. For the first, some $`I_j`$ must contain a nondegenerate interval, else the test fails. If its length is $`\ell>0`$, all $`x<\ell/Q`$ work for every unit $`a`$, since the candidate multiples in that residue class have spacing $`Qx`$. Thus it suffices to check $`m\le CQ/\ell`$ on the remaining range. Under test 1 there are at most a bounded number $`K`$ of exceptional $`v\in[1,N]`$ coprime to $`Q`$ with no accepted multiple, since almost-everywhere coverage by a finite union leaves only finitely many points.

If test 1 fails, take an uncovered interval inside $`(0,1)`$ bounded away from zero. Such an interval exists by first restricting to $`[1/j,1)`$ with positive uncovered measure. There are then only finitely many relevant multipliers. Shrink it away from the endpoints of the finitely many windows. [Unit Windows Steps 4–5](THM_UNIT_WINDOWS.md) apply verbatim, since only the upper bound on speeds is used there. This proves the asserted lower limit.

**Step 3 [uses 1–2, THM_UNIT_WINDOWS].** Suppose both tests pass. Then $`m_0(r)<\infty`$ for every $`r`$, since otherwise test 2 at $`s=1`$ fails for $`0<y<1/C`$. Choose $`0<\epsilon<1/(2Q)`$ such that $`m_0(r)x\in I_{m_0(r)r}`$ whenever $`0<x\le\epsilon`$ for every $`r`$, and $`Q\epsilon`$ is less than the length of every nondegenerate component interval.

Place $`t`$ in a Farey interval of order $`N`$, denominators $`q\le q'`$. If $`q>\epsilon N`$, [Unit Windows Step 2](THM_UNIT_WINDOWS.md) applies with the exception bound $`K`$ of Step 2. Its Euclidean argument for this case only uses exact hits at fractions with accepted denominator multiples. Thus the scaled distance is bounded. Otherwise, by reflection write

```math
t=z/q+y/(Nq),\qquad 0\le y\le N/q'\le 1+2q/N,
```

using $`q+q'>N`$. Cap $`y`$ at one at cost at most two in scaled distance.

**Step 4 [uses 3].** Let $`b`$ be the inverse of $`z\bmod q`$, taking $`b=0`$ for $`q=1`$, and put $`r=q\bmod Q`$, $`s=b\bmod Q`$. This is a primitive pair. If $`y\le1/m_0(r)`$ then $`m_0(r)q`$ gives a hit. Otherwise test 2 implies $`k/y`$ is in the closure of a nondegenerate interval of $`I_{jr-ks}`$ for some $`k,j`$, by finiteness and one-sided approximation, also for $`y=1`$.

Choose $`w=mq-kb`$ with $`m\equiv j\bmod Q`$ and $`w/N`$ in that interval within $`Qq/N`$ of $`k/y`$. This is possible by the spacing $`Qq/N`$ and Step 3, and $`w/N\ge1/2`$. Then $`w\in G_N`$ and $`q\mid wz+k`$. The time $`z/q+k/(qw)`$ is an exact center and its scaled distance to the capped time is

```math
\frac{N}{q}\frac{y}{w/N}\left|w/N-k/y\right|\le2Q.
```

This proves boundedness.

**Step 5 [uses 1].** Suppose test 2 fails at $`r,s`$. As in Step 2 shrink to a closed interval $`J\subset(1/m_0(r),1)`$ of positive length and take $`c>0`$ such that

```math
|xy-k|\ge c\quad(y\in J,\ k\ge1,\ j\bmod Q,\ x\in I_{jr-ks}).
```

Indeed only finitely many positive $`k`$ can come within one. Fix $`T>0`$. Choose $`0<\eta<1/8`$ with $`2\eta<c`$, $`4(T+1)\eta<|J|`$, and with $`mx\notin I_{mr}`$ for all $`0<x\le2\eta`$ and $`1\le m\le1/\min J`$. This last condition is possible because these finitely many $`m`$ are smaller than $`m_0(r)`$.

Take $`q\in[\eta N,2\eta N]`$, $`1\le b\le\eta N/2`$ in residues $`r,s`$ respectively, with $`(q,b)=1`$. Let $`z`$ be the inverse of $`b\bmod q`$. For $`y\in J`$ consider the time $`z/q+y/(Nq)`$. A hit by $`w`$ with numerator $`n`$ gives

```math
k=qn-wz,\quad |(w/N)y-k|\le q/N,\quad w=mq-kb
```

for some integers $`k,m`$. Negative $`k`$ are impossible by positivity and positive $`k`$ by the choice of $`c`$. At zero $`w=mq`$ with $`1\le m\le1/y`$, also impossible.

**Step 6 [uses 5, THM_UNIT_WINDOWS].** The count of these pairs $`(q,b)`$ is

```math
\frac{\eta^2N^2}{2Q^2}\prod_{p\nmid Q}(1-p^{-2})+O_Q(N\log N)
```

by [Unit Windows Step 5](THM_UNIT_WINDOWS.md), since $`(r,s,Q)=1`$ excludes common factors at primes of $`Q`$. Distinct pairs give distinct reduced centers separated by at least $`1/(4\eta^2N^2)`$, and the arcs of Step 5 stay within $`1/(\eta N^2)`$ of their centers. After trimming $`T/N^2`$ at both ends each retains length at least $`2/N^2`$, proving the lower limit. At fixed $`T`$ each speed change at height $`O(N)`$ affects the probability by $`O_T(1/N)`$, proving stability.

**Step 7 [uses 1–6].** For $`C=Q=d`$ and only $`I_0=(0,d]`$ nonempty both tests pass. Indeed in test 2 take $`k=(r,d)`$, so $`m_0(r)=d/k`$ and $`jr\equiv ks\bmod d`$ is soluble. In contrast at $`C=Q=3`$ take

```math
I_0=(0,3/2]\cup(2,3],\qquad I_1=I_2=(1/2,2/3].
```

Test 1 passes using $`m=3`$ or $`1`$, but test 2 fails at $`r=1`$ throughout $`1/2<y<2/3`$. The checker `verify_cusp_windows` verifies both constructions and the inverse-arc exclusions.
