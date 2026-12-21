# Working at one prime and at several

[Main results and proof index](README.md)

We rule out [the prime assignment (12)](rows.md#5-a-prime-and-its-multiplicity) on an extremal family. The idea is to compare two ways of combining records in which the first two labels are fixed. Two records with the same coefficient of $`z`$ sometimes yield a shorter equation on their difference. If there are too few such differences, taking sums using different coefficients produces a larger family than (6) permits.

## 1. Regular groups

Write $`R=r_c>\lambda`$. There are $`N^{2+h+e-R+o(1)}`$ rows $`x,y,c`$, each with $`N^{R+o(1)}`$ completing labels $`z`$. At each row keep one value of $`p`$ from (12) with the most records. This loses bounded factors as the prime divides $`c`$ and has fixed positive exponent. Take $`c>0`$ by the choice of sign. Write

```math
c=F p,\qquad F>0.
```

Group rows by the data $`x,y,F`$ and take a dyadic range for the number of rows of each group, keeping the count exponent and passing to a subsequence. Within each group the primes are distinct. For some $`l\in[0,\lambda]`$ we now have

```math
N^{l+o(1)}\text{ rows per group},\qquad
N^{2+h+e-R-l+o(1)}\text{ groups}. \tag{13}
```

At each row form classes of records according to $`a\bmod p`$. This also fixes $`b\bmod p`$ since $`ax+by\equiv0\bmod p`$ and $`p\nmid y`$. We may arrange, for some $`t\in[0,R]`$, that each row has $`N^{R-t+o(1)}`$ classes of size $`N^{t+o(1)}`$. Indeed keep a common dyadic range of class sizes carrying the full record exponent. Restrict to common dyadic ranges of the number of classes per row and of the surviving rows per group, keeping the full exponent throughout. The original bounds on group counts, row counts per group and total records per row force each of the exponents in (13) to persist and give the class count. Necessarily $`R-t\le\lambda`$, so

```math
t\ge R-\lambda>0. \tag{14}
```

All statements use only retained records.

## 2. Sums across different primes

We claim that

```math
l+R-t\le\lambda. \tag{15}
```

For $`l=0`$ this is (14). Otherwise choose an integer $`k\ge2`$ so that

```math
1<u=h+(k-1)\lambda<\mu-1.
```

Indeed the least $`k`$ giving the strict lower inequality works by $`\lambda<\mu-2`$.

Within one group choose $`k`$ distinct rows with primes $`p_i`$ and put $`m=\prod_{i=1}^k p_i`$. For one record from each row use the equation

```math
\begin{aligned}
  A x+B y+F m z_* &=0,\qquad z_*=\sum_i z_i,\\
  A &=\sum_i (m/p_i)a_i,\qquad
    B =\sum_i (m/p_i)b_i.
\end{aligned} \tag{16}
```

The new list $`kZ`$ is admissible by [the choice of lists](rows.md#1-extremal-exponents). All three coefficients have size at most $`N^{u+o(1)}`$. Modulo $`p_i`$, the summands in $`A,B`$ with index $`i`$ survive as units and all other summands vanish. Thus $`A B\ne0`$.

An output (16) with labels determines $`F`$ and the ordered list of primes up to subpower choices by factoring the last coefficient. It therefore recovers the group and rows up to these choices. Then $`A`$ modulo each $`p_i`$ determines the class used in that row. For a fixed choice of rows and classes, varying the label in just one class gives $`N^{t+o(1)}`$ distinct sums, even with all other labels fixed. Thus the number of different outputs has exponent at least

```math
2+h+e-R-l+k l+k(R-t)+t
  =2+h+e+(k-1)(l+R-t).
```

By the [extended upper bound (6)](rows.md#2-a-larger-coefficient-on-the-third-list) this is at most $`2+u+e`$, since $`u<\mu-1`$. This proves (15).

## 3. Differences at one prime

In each group take any one row and any one class there. Fix one of its records. Subtract this from each of the other records in the class to get

```math
A x+B y+F z_*=0,\qquad
A=(a_i-a_j)/p,\quad B=(b_i-b_j)/p,\quad z_*=z_i-z_j.
\tag{17}
```

Here the two coefficients $`A,B`$ are integral, and all three coefficients have magnitude at most $`N^{h-\lambda+o(1)}`$. The differences are nonzero since primitive records on a fixed label triple were unique up to sign. We can use the admissible list of their absolute values, changing both $`A,B`$ in sign when necessary to keep $`F>0`$.

With

```math
H(v,w)=\frac{\max(v,w)}{(v,w)}
```

for positive integers, discard differences satisfying

```math
\min\big(H(|z_*|,x),H(|z_*|,y)\big)\le N^\eta
```

where $`0<2\eta<t`$. At fixed $`x,y`$ this discards at most $`O(N^{2\eta})`$ distinct absolute differences by enumerating reduced ratios. The chosen class yields $`N^{t+o(1)}`$ distinct absolute differences even after this deletion, since each value has at most two preimages given the fixed record. Also (17) recovers the group exactly through $`x,y,F`$. The total count exponent is at least

```math
2+h+e-R-l+t\ge 2+h-\lambda+e \tag{18}
```

by (15).

We check that a zero coefficient is negligible. If $`A=0`$, then

```math
N^\eta < H(|z_*|,y)\le N^{h-\lambda+o(1)}.
```

At fixed $`|z_*|`$ this allows subpower many $`y`$. Indeed $`(|z_*|,y)`$ divides $`|z_*|`$ and is at least $`N^{\mu-h+\lambda-o(1)}`$ by the upper bound on the ratio height. Each such divisor occurs for at most one $`y`$ by (1). The ratio now leaves at most $`N^{h-\lambda-\eta+o(1)}`$ choices of $`B,F`$ by the lower bound on its height. With $`N^{1+o(1)}`$ choices each for $`x,|z_*|`$, this case costs a power saving in (18). The same argument with $`x`$ treats $`B=0`$.

The remaining (17) give excess at least $`e`$ at a height exponent at most $`h-\lambda<h`$, contradicting the extremal choices.

We have excluded (12). Thus $`r_a=r_b=0`$, and [the zero-degree argument](rows.md#4-a-zero-degree) gives $`e=0`$, $`r_c=0`$ and $`[a]=[b]=[c]=h`$. In particular this proves [Theorem 1](README.md#1-the-count).
