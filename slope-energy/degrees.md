# Degrees after changing the anchor

[Main results and proof index](README.md)

Use the [notation of the theorems](README.md). We first prove a bound in the orientation $`x,y,z`$. We will also need it in the orientation $`y,x,z`$ for a new family of records. Use subsequences freely to take limiting exponents by simultaneous dyadic restrictions. On a further family of the same exponent any specified parameter can be fixed at each setting by keeping a choice with greatest count there.

## 1. Two conclusions from the short-slope argument

For this chapter assume (1), allowing also $`a=0`$.

**Lemma.** Suppose $`C`$ is specified by $`x,y`$ and the number of records is at least $`N^{2+h-o(1)}`$. Then on a further family of at least this exponent $`B`$ is specified by $`x,z`$. Moreover, for each fixed $`\epsilon>0`$ the number of original records for which the pair $`x,z`$ has more than $`N^{h+\epsilon}`$ completions is at most $`N^{2+h-\delta}`$ for some $`\delta>0`$ along the sequence.

For the first conclusion, retain a single $`C`$ per $`x,y`$. At a fixed pair $`x,y`$ there are subpower choices for $`G\mid x`$ and at most $`N^{h+o(1)}`$ choices of $`B`$. Each choice leaves subpower possibilities for $`Z`$ by the congruence modulo $`X`$, since $`(C,X)`$ is subpower and $`Z\le X N^{o(1)}`$. This also proves the upper bound $`N^{2+h+o(1)}`$ using the full lists.

Apply the selection in [Short slopes §§1–2](../prime-pairs/short-slopes.md#1-frequent-factors) with count exponent $`2+h`$. Here are the details of the range and the prescription. In its notation we take the record exponent parameter equal to $`h`$, as allowed in §3 there. Its degree bins, divisor selection and walk inequalities require only a polynomial height bound, the speed and gcd conditions in (1), and the congruence. We have a fast anchor and may use modulus $`X`$ itself. The lower numerical threshold on $`\mu`$ in that lemma is only used at the first crossing, which we check separately below.

The argument writes the absolute values

```math
|B|=F_l F_r b,\qquad |C|=E_l E_r c
```

on a further family of the same exponent, with $`F_l,E_l`$ specified by $`x,G,y`$, and $`F_r,E_r`$ by $`x,G,z`$. With $`f_i=[F_i E_i]`$ for $`i=l,r`$ and $`f=(f_l+f_r)/2\le h`$, the walk inequality for every positive integer $`k`$ is

```math
k(h-f)+f\le1+\big(2k(h-f)-\mu\big)_+. \tag{3}
```

Here $`t_+=\max(t,0)`$. In fact $`E_l=|C|`$, since at the left endpoint this entire value is known. Multiplying the selected divisor up to $`|C|`$ leaves its joint frequency unchanged. The left side undergoes no shortening in the selection. In particular $`f_l\ge h`$.

If $`f<h`$ take the first $`k`$ for which the left side of (3) exceeds one. Since $`h\le1`$ this has $`k\ge2`$. From (3) and the preceding left side,

```math
\mu\le1-f+k(h-f)\le2+h-3f\le 2-h/2,
```

a contradiction. Thus $`f=h`$ and both residuals $`b,c`$ have exponent zero.

Each surviving left endpoint has degree at least $`N^{h-o(1)}`$ in the selected graph of copies. Its own two factors and the residuals being available up to subpower lists, guessing the right factors costs $`N^{f_r+o(1)}`$ and recovers the next label by the same congruence test as above. The vertex copies cost subpowers. Thus $`f_r\ge h`$, and $`f_l=f_r=h`$. Hence $`[F_l]=0`$ and $`B`$ is specified by the right alone. This proves the first conclusion, since $`G\mid x`$ costs only subpowers.

If the second conclusion fails, select a subsequence of at least $`N^{2+h-o(1)}`$ records on pairs $`x,z`$ each with original degree exceeding $`N^{h+\epsilon}`$. There are at most $`N^{2-\epsilon+o(1)}`$ such pairs by the upper bound. The first conclusion gives the prescription at $`x,z`$ on a further family of the same exponent. Switching the roles, each pair there now permits at most $`N^{h+o(1)}`$ records. This contradicts the size of the family. This proves the lemma.

## 2. Starting without a prescription

Under $`\mu>5/2`$ and $`2h<\mu-1`$ the existence of both prescriptions at count exponent at least $`2+h`$ is exactly the [first alternative in the slope theorem](../one-anchor/saturation.md).

For $`\mu>2+h`$, assume a record count exponent $`2+d`$ with $`d\ge h`$. In place of (3) use the same inequality with $`k(d-f)+f`$ on the left. If $`d>f`$, the first crossing gives

```math
\mu\le1-f+k(2h-d-f)\le2+h-3f,
```

since the previous left side is at most one. This is impossible. Thus $`d=f=h`$ and both residual exponents are zero. The two degree tests in §1 give $`f_l=f_r=h`$. Apply [the elimination of a positive own factor](../one-anchor/saturation.md#2-eliminating-a-positive-own-factor-in-the-exceptional-case). That proof subtracts congruences at the same prescribed factor, makes a new graph at a positive multiplier exponent at most $`h`$, and rules it out by the exclusion of an own coefficient specified by an endpoint. The graph construction and its two divisor bounds use only the conditions of (1) and the factorization. The [coefficient recovery theorem](../coefficient-recovery/README.md#1-the-weighted-setting) gives the required exclusion at every $`\mu>2`$. All speeds here are fast. Thus again both prescriptions are available, proving the reduction of Theorem 2 to Theorem 1.
