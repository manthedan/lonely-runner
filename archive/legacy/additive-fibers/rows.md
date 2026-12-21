# Changing the anchor

[Main results and proof index](README.md)

Use [the setting of (1) and (2)](README.md#1-the-count).

## 1. Extremal exponents

Suppose Theorem 1 fails, or that Theorem 2 fails in one of its two cases. Take the relevant hypotheses throughout, allowing subsequences. Keep the same lists $`W`$ and allow **all** choices of $`Z`$ obeying the hypotheses. In the progression case keep a fixed bound on centered rank as obtained from the failure. In particular if $`Z`$ is admissible, so is any list of nonzero absolute values of sums of at most $`k`$ signed elements of $`Z`$ for any fixed $`k`$. For centered progressions simply multiply the widths by $`k`$.

Among families of (2) with $`[H]=h\in[0,1]`$, maximize the excess $`e`$ in the count

```math
N^{2+h+e+o(1)},
```

then minimize $`h`$ at this excess. The maxima and minima exist by diagonal selection. Take a sufficiently late instance from each member of an approaching sequence with all exponent errors tending to zero, testing (1) through successively larger finite values of $`k`$. Counts are bounded by a fixed power of $`N`$. The exponent $`e`$ is strictly positive for failure of Theorem 1 and nonnegative for failure of Theorem 2. Indeed take a dyadic range of actual heights with at least the corresponding count exponent. For Theorem 2 we take a sequence of putative power savings decreasing to zero in this argument.

Always $`h>0`$. For $`h=0`$ fix the coefficients at subpower cost. Two labels force the third, excluding positive excess. Under (4) the count even has a saving, by Cauchy–Schwarz against the $`Z`$ label and

```math
\#\{a x+b y=a x'+b y':\ x,y,x',y'\in W\}\le E(W).
```

This last inequality is Cauchy–Schwarz on the difference multiplicities.

We may take primitive records. Indeed if the gcd has exponent $`f`$ on a restriction preserving the count exponent (a **full restriction**), division loses at most $`f`$ in count exponent, so $`f=0`$ by minimality. Fix signs. On a label triple a primitive equation at these heights is unique up to sign since two independent ones have cross product a nonzero multiple of the primitive label vector, of size at least $`N^{\mu-o(1)}`$ by $`(x,y)`$ subpower. Also $`z\ne x,y`$ at such heights.

We can impose

```math
(x,z),(y,z)\le N^{o(1)}. \tag{5}
```

Indeed, at fixed $`z`$, if $`(x,z)\ge N^\epsilon`$ for some fixed $`\epsilon>0`$, these gcds have at most subpower many choices by the divisor bound. Each gcd comes from at most one $`x`$ by (1). This gives at most $`N^{2+o(1)}`$ label triples, negligible since $`h>0`$. Apply the same argument to $`y`$ and take the cutoff slowly to zero.

## 2. A larger coefficient on the third list

We will use an extension of the upper bound defining $`e`$. Suppose $`x,y,z`$ range over the three positions of (2), all coefficients are nonzero with $`|b|\le N^{\mu-1-\epsilon}`$ for some fixed $`\epsilon>0`$, and $`H\le N^{u+o(1)}`$ for some fixed $`u\ge0`$. Then the count is at most

```math
N^{2+u+e+o(1)}. \tag{6}
```

In particular the coefficient of $`z`$ may have exponent above one.

To see this pass to limiting exponents of actual heights and gcds on full restrictions, and divide by the common factor, say of exponent $`g`$. It suffices to prove the bound with $`u`$ the actual height exponent and to count primitive equations with $`[H]=u-g=v`$. For $`v\le1`$ use maximality. For $`v>1`$, write $`[c]=s\le v`$ and $`[b]=t\le\mu-1-\epsilon`$, fixing these exponents on a full restriction of primitive equations. Two different ratios $`b/c`$ at a fixed label triple have cross determinant divisible by $`x/(x,y)`$, since

```math
b y+c z\equiv0\pmod x.
```

The spacing is at least $`N^{\mu-2s-o(1)}`$ inside an interval of length $`N^{t-s+o(1)}`$. Each ratio fixes the primitive equation up to sign. Thus the count exponent is at most

```math
3+(s+t-\mu)_+<2+v
```

by $`v>1,\ s\le v`$ and $`t<\mu-1`$. This proves (6).

## 3. The three degrees

A row fixes two labels with the opposite coefficient. Thus a row of type $`b`$ fixes $`x,z,b`$ and varies $`y`$. We use the same [row regularization](../raw-relations/rows.md#2-rows-of-completions) as for comparable labels. On a full restriction every occupied row of type $`i=a,b,c`$ has size $`N^{r_i+o(1)}`$, and

```math
r_i\ge h+e-h_i,\qquad h_i=[i]. \tag{7}
```

Here $`h_a=[a]`$ and similarly for the other positions. This follows by the count of possible rows. More explicitly one keeps dyadic ranges of the original three degrees and coefficient sizes retaining the count exponent. For any fixed $`\epsilon>0`$ pruning rows of current size below $`N^{r_i-\epsilon}`$ then costs at most $`N^{2+h+e-\epsilon+o(1)}`$ since each row is removed at most once. Send the cutoff slowly to zero. These exponents persist on regularizing full restrictions by the bounds on row sizes and numbers of occupied rows.

Suppose $`r_b>0`$. In a row $`x,z,b`$ write the equations of two distinct completions as

```math
a_i x+b y_i+c_i z=0,\qquad i=1,2.
```

There are $`N^{2+h+e+r_b+o(1)}`$ such ordered pairs. Put $`J=(x,z)`$. Eliminate $`x`$ to get

```math
J a_2 y_1-J a_1 y_2+C z=0,\qquad
C=J(a_2 c_1-a_1 c_2)/b. \tag{8}
```

The quotient is integral since $`b`$ divides the determinant times either $`x`$ or $`z`$. The labels $`y_i`$ are distinct elements of $`W`$, so $`C\ne0`$ by their reduced ratio height and $`h_a\le1`$. Also $`|C|\le N^{h+h_a-h_b+o(1)}`$.

Equation (8) with labels recovers $`a_1`$ up to subpowers since $`J`$ is subpower by (5). The first record therefore has at most $`N^{r_a+o(1)}`$ choices by its row $`y_1,z,a_1`$. The second record is then determined by its labels. By (6), with $`u=\max(h_a,h+h_a-h_b)=h+h_a-h_b`$,

```math
r_a\ge r_b+h_b-h_a. \tag{9}
```

Indeed the projected records have count exponent at least $`2+h+e+r_b-r_a`$.

If $`r_a=0`$, then (7) forces $`h_a=h`$ and $`e=0`$. We will show in §4 that $`r_b>0`$ is impossible in this case as well. First take both exponents positive. Reversal of (9) gives equality. If $`h_b>h_a`$ then (8) gives at least $`N^{2+u+e-o(1)}`$ records at $`u<h`$, contrary to minimality. Interchanging $`a,b`$ thus gives

```math
h_a=h_b,\qquad r_a=r_b=r>0. \tag{10}
```

In this case any collection retaining the exponent of the ordered pairs projects in (8) to an extremal family of records with the same $`h,e`$.

## 4. A zero degree

If either $`r_a`$ or $`r_b`$ is zero, then $`e=0`$ and the corresponding coefficient has exponent $`h`$ by (7). Suppose $`r_a=0`$. Give each record weight $`1/H`$. At fixed $`y,z`$ and each integer $`n>0`$, at most $`2N^{h+o(1)}/n`$ values of $`a`$ are multiples of $`n`$, each giving subpower many records. Thus

```math
\sum_{x:\ n\mid a} \frac1H \le N^{o(1)}/n.
```

Use $`\max(N,|W\cup Z|)`$ as the size parameter whenever needed without changing any exponent. All the polynomial hypotheses for [one opposite estimate](../prime-floor/README.md#1-statements) hold with $`a`$ in its last position. In particular $`(y,z)`$ is subpower by (5), $`[H]=[a]=h>0`$ and the label vector divided by its gcd has height exponent $`\mu`$.

The [separation conclusion](../prime-floor/separation.md#3-all-three-divisor-estimates) gives weights at most the original ones, of total $`N^{2+o(1)}`$, obeying the analogous estimates for all positions and with all three coefficient exponents $`h`$. So $`r_b=r_c=0`$. Indeed there are at most $`N^{2+h-r_b+o(1)}`$ original rows of type $`b`$, each carrying weight at most $`N^{-h+o(1)}`$ by using the estimate with $`n=|b|`$. Use the same argument at $`c`$. Interchanging $`a,b`$ handles the other case.

Thus any positive $`r_a`$ or $`r_b`$ gives (10).

## 5. A prime and its multiplicity

Suppose now (10) holds, and fix

```math
0<\lambda<\min(r,h,\mu-2).
```

In forming (8) we can retain the exponent of ordered pairs and arrange that for some prime $`p\in[N^\lambda,2N^\lambda]`$ we have

```math
p\mid C,\qquad p\nmid J a_1 a_2 y_1 y_2.
```

Indeed for each such prime omit records where $`p\mid J a b y`$. All but boundedly many primes retain at least half the records since each record loses boundedly many primes. In each retained row pair by $`c/a\bmod p`$. Since the number of rows has exponent $`2+h+e-r`$, Cauchy–Schwarz gives at least $`N^{2+h+e+r-\lambda-o(1)}`$ ordered pairs per prime, with equal pairs negligible by $`\lambda<r`$. For each pair $`C`$ is divisible by $`p`$. Each pair is used only boundedly often since $`C`$ is nonzero of polynomial size. Summing over $`N^{\lambda+o(1)}`$ primes by the prime number theorem gives the assertion.

By §3 the output of (8) is extremal at $`h,e`$. We may pass to primitive records with subpower cost, since positive content exponent would contradict minimality. Thus the prime survives. We can also arrange that after primitive division and regularization the degree exponent at the label $`y_2`$ is at least $`r`$.

To see this last assertion, for any fixed first record $`y_1,z,J a_1`$ are fixed. The row of type $`y_2`$ after division has subpower many possibilities, and the second completions all have different $`y_2`$. Thus for fixed $`\epsilon>0`$ at most $`N^{r-\epsilon+o(1)}`$ partners give an output in a row of size below $`N^{r-\epsilon}`$ among all primitive outputs. Drop these, sending $`\epsilon`$ slowly to zero. The paired count still has the full exponent and so does its image, by the reversal of (8). The row cutoff retains whole rows in the primitive image. Fix signs at the outset in (8), taking a single convention for the overall sign to avoid duplications. Regularization now gives the desired degree lower bound.

Use $`x,y,z,a,b,c`$ for this new family, with $`x,y`$ the two labels from $`W`$. By (7)–(10) the common degree exponent $`r'`$ at $`x,y`$ is at least $`r`$. A second comparison gives

```math
r_c\ge r'+h+e-h_c. \tag{11}
```

Indeed now pair in the new family at $`x,z,b`$ but eliminate **$`z`$**, giving

```math
J c_2 y_1-J c_1 y_2+K x=0,\qquad
K=J(c_2 a_1-c_1 a_2)/b,\qquad J=(x,z).
```

Again (5) holds on full restriction. Here $`K`$ is integral as before, nonzero by the height of $`y_1/y_2`$ and of size at most $`N^{h_c+o(1)}`$ by comparability of $`x,y_1,y_2`$.

The [raw count on $`W`$](../raw-relations/README.md#1-statements) bounds the number of outputs by $`N^{2+h_c+o(1)}`$, using $`\max(N,|W|)`$ as its size parameter if necessary. Each output recovers $`c_1`$ up to subpowers. The first record has at most $`N^{r_c+o(1)}`$ choices at $`x,y_1,c_1`$, and then the second is determined. Comparison with the pair count exponent $`2+h+e+r'`$ proves (11).

In short, the new extremal family can be taken with a prime assigned to each record satisfying

```math
[p]=\lambda,\quad p\mid c,\quad p\nmid abxy,\quad
r_c\ge r>\lambda. \tag{12}
```

Neither a lower size bound nor a pair gcd hypothesis on the list $`Z`$ was used.
