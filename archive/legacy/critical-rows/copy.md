# Copying a common divisor

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#1-statements), assuming $`\mu>2`$. A **critical** family has

```math
[H]=h\in[0,1],\qquad
\#\text{records}=N^{2+h+o(1)}.
```

It attains maximal excess zero by (3). A **full** restriction retains this count exponent, allowing subsequences.

Call a label $`x`$ in a record **marked** by $`d_x`$ when $`d_x`$ is a positive integer dividing $`x`$ and both opposite coefficients $`b,c`$. Use the analogous convention at the other two positions. We require all marks to have a common fixed exponent $`D>0`$. The mark may initially vary with the record, since it divides its label. By retaining a most productive divisor at each label, we can fix its value per label and position at subpower cost.

## 1. Primitive normalization

If a critical family has one or more marked positions, passing to primitive records gives another critical family with marks of the same exponent at the same positions. Its height exponent can decrease.

Indeed take a full restriction fixing $`t=[g]`$ for $`g=\gcd(a,b,c)`$. The normalized equations have count at least $`N^{2+h-t-o(1)}`$ and height exponent $`h-t`$, so are critical by (3). For any given mark one has

```math
\gcd(g,d_x)\le N^{o(1)}
```

on a further full restriction. Otherwise a positive exponent $`\rho`$ for this gcd would occur on a full restriction. Given the normalized record the gcd can be listed from the divisors of $`x`$, leaving at most $`N^{t-\rho+o(1)}`$ choices for $`g`$. This would exceed (3) at height exponent $`h-t`$. Thus any fixed positive cutoff in the gcd exponent removes only a power-saving part, and we can take cutoffs decreasing slowly to zero for all marks.

Replace $`d_x`$ by $`d_x/\gcd(d_x,g)`$, and likewise at the other marked positions. These still mark the normalized equations. Choose one sign per triple and one witnessing set of marks, then fix each mark by its label as above. Here uniqueness of the primitive equation up to sign follows since $`2h\le2<\mu`$, by the determinant argument in [Count §1](count.md#1-spacing-and-the-extremal-family).

## 2. One projection adds a marked position

Suppose a primitive critical family has $`x`$ marked and perhaps $`y`$ marked too. Assume the marks fixed at each label in each position. We claim there is another primitive critical family with positions $`x_1,x_2`$ marked, and with $`y`$ still marked if it was marked initially. We allow the height exponent to change.

Use the [regularization of completion rows](../raw-relations/rows.md#2-rows-of-completions), taking a full restriction. At fixed $`x,y`$, the possible $`c`$ are multiples of $`d_x`$, thus numbering at most $`N^{h-D+o(1)}`$. Consequently a nonempty row $`x,y,c`$ has degree exponent at least $`D>0`$ after regularization. By the [projection comparison](../raw-relations/rows.md#3-a-projection) at maximal excess zero all three row degrees have a common exponent $`r\ge D`$ and all coefficients have exponent $`h`$.

Pair two different completions at each row $`y,z,a`$,

```math
a x_i+b_i y+c_i z=0,\qquad i=1,2.
```

Eliminate $`z`$ to obtain the records

```math
J c_2 x_1-J c_1 x_2+
  \frac{J(b_1 c_2-b_2 c_1)}{a}\, y=0,
  \qquad J=\gcd(y,z). \tag{7}
```

These are precisely the integral projections of the cited comparison, of count exponent $`2+h`$ and height exponent $`h`$. In particular there is no degree cost in passing to the distinct records.

The original mark $`d_{x_i}`$ divides both $`b_i,c_i`$ and is coprime to $`a`$ by primitivity. Thus it divides the determinant coefficient of $`y`$ in (7) as well as the coefficient of the other $`x`$-label. This marks both $`x_i`$ in (7). If $`y`$ was already marked, its fixed $`d_y`$ divides both $`c_1,c_2`$, preserving the mark at $`y`$. Use §1 on (7) to complete the claim.

## 3. Reducing the labels

Suppose (4) fails. As in the [excess argument](../raw-relations/rows.md#1-maximal-excess), pass to a dyadic height range and a subsequence giving critical count among the offending records. In detail, a violating count has exponent $`2+[L]`$ by (3) along a subsequence, and a full dyadic band necessarily has $`h=[L]`$. Removing the coefficient gcd in a full band of its own leaves a primitive critical family as in §1. By (4)'s defect condition, on passing to a subsequence the normalized coefficients have a pair gcd of exponent $`D\ge\epsilon`$. It divides the remaining label by primitivity. Thus we have a marked position.

Apply §2 twice, first making two positions marked and then copying one of them while preserving the other. We now have a primitive critical family of some height exponent $`h\le1`$ with all three positions marked at exponent $`D`$. Write these marks as $`d_x,d_y,d_z`$. They are pairwise coprime on each record, since any common prime of two would divide all three coefficients. In particular $`2D\le h`$.

By coloring $`V`$ independently with three colors we may keep a fixed positive fraction of the records using one prescribed distinct color in each position. Indeed the expected retained fraction is $`1/27`$. Now replace labels and coefficients by

```math
x'=x/d_x,\quad y'=y/d_y,\quad z'=z/d_z,\qquad
a'=\frac a{d_y d_z},\quad b'=\frac b{d_x d_z},\quad
c'=\frac c{d_x d_y}.
```

The coefficients are integral, and (2) divided by $`d_xd_yd_z`$ gives the new equation. Each reduced label has exponent $`\mu-D>1`$. Distinct old labels have distinct images by (1) and subpower gcds are preserved. Because the marks are fixed by label, we thus obtain distinct records, with count exponent $`2+h`$ and height exponent $`h-2D`$.

But (3) gives the upper exponent

```math
2+h-2D+(2-\mu+D)_+<2+h
```

since $`\mu>2`$ and $`D>0`$. This contradiction proves (4).
