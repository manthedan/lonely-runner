# The prime of least exponent

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-the-minimum-height). On every critical family we can impose

```math
[a]=[b]=[c]=h,\qquad (a,b),(b,c),(c,a),(bc,x)\le N^{o(1)} \tag{5}
```

on a full restriction, also permuting the positions, by [the coefficient restrictions](../raw-walks/prepare.md#1-restrictions). Take uniform largest prime exponents by further full restrictions. In particular they are at least $`A>3/4`$. Regularization after further full restrictions preserves a given degree exponent, by [the degree argument](../marked-rows/symmetry.md#1-preparation).

## 1. A prime retained on division

We will use the following observation. Suppose a collection of distinct, possibly nonprimitive equations on distinct labels attains exponent $`2+t`$ at height at most $`N^{t+o(1)}`$ with $`0\le t\le1`$. Let a largest prime in one coefficient have exponent $`\theta\ge A`$.

Pass to common limiting exponents $`b\le t`$ of the actual heights and $`f`$ of the contents, the gcds of the three coefficients, retaining the count exponent. The raw bound forces $`b=t`$. Division by the contents gives a primitive family of size at least

```math
N^{2+t-f-o(1)}
```

by counting possible multipliers. This is critical at height $`t-f`$. So $`t-f\ge A`$, whence $`f\le1-A<A`$. The designated prime necessarily survives, at the same exponent. This applies also to finitely many designated positions simultaneously.

## 2. A cofactor determined by two labels and the prime

Fix $`\theta`$ and take $`h`$ minimal for that $`\theta=[P_c]`$. Work on a regular critical family at these exponents, using (5). A factor is **specified** by given data if it belongs to a list of subpower size determined by those data.

If $`r=0`$ then the number of distinct rows $`x,y,c`$ is $`N^{2+h+o(1)}`$. The [prime bound for distinct rows](../prime-floor/README.md#2-consequences) gives $`h=\theta`$, since $`\mu-1-h>h/2`$ and the polynomial speeds hypothesis there holds. So assume $`h>\theta`$, which forces $`r>0`$.

Now no positive-exponent divisor $`F`$ of $`c`$ can be specified by the row $`x,z,b`$ on a full restriction. To prove this, suppose it can. Keep one value of $`F`$ at each such row and regularize. Take ordered pairs of distinct completions to $`x,z,b`$. Eliminating $`z`$ as in [the integral projection](../raw-walks/minimal.md#1-a-divisor-fixed-by-a-row) gives

```math
a' x+J c_2 y_1-J c_1 y_2=0,\qquad
a'=J(a_1 c_2-a_2 c_1)/b,\qquad J=(x,z). \tag{6}
```

There are $`N^{2+h+r+o(1)}`$ pairs and the displayed equations have height at most $`N^{h+o(1)}`$. Each equation with labels determines $`c_1`$ up to subpowers by factoring the last coefficient. The row $`x,y_1,c_1`$ admits at most $`N^{r+o(1)}`$ first records. The second record is then determined since the primitive equation on a triple is unique up to sign by $`2h<\mu`$ and (1).

Thus (6) has $`N^{2+h+o(1)}`$ distinct outputs. The coefficient $`a'`$ is nonzero by the reduced height of $`y_1/y_2`$. All three coefficients are divisible by $`F/(F,b)`$, of the same positive exponent as $`F`$ by (5). The two copied coefficients retain the designated prime exponent $`\theta`$ since $`J`$ is subpower. Section 1 gives a critical family at a strictly smaller height retaining $`\theta`$, a contradiction.

Apply [the odd path theorem](../raw-walks/README.md#2-the-path-theorem) with assignments $`c_L=P_c`$, $`b_R=|b|`$, $`b_L=c_R=1`$. The only unassigned part is

```math
s_c=|c|/P_c,\qquad [s_c]=h-\theta<\mu-2.
```

It therefore factors into two parts specified by $`x,y,P_c`$ and $`x,z,b`$ respectively on a full restriction. The second part is subpower by the exclusion just proved. Thus $`s_c`$ is specified by $`x,y,P_c`$. Since fixing $`c`$ as well leaves degree exponent $`r`$ and the number of settings $`x,y,P_c`$ is at most $`N^{2+\theta+o(1)}`$, we have

```math
r\ge h-\theta. \tag{7}
```

## 3. Shortening the coefficient

Choose any $`W\mid |c|`$ containing $`P_c`$ with $`t=[W]<h`$. In particular $`t\ge\theta`$. On the restriction of §2 the settings $`x,y,W`$ have degree exponent $`r`$ after regularization. Indeed they determine $`P_c`$ by taking the largest prime, hence $`c`$ up to subpowers, and conversely a row $`x,y,c`$ yields at most subpower choices of $`W`$.

If $`r>h-t`$, use [the residue calculation](../marked-rows/keys.md#3-the-projection) with $`U=T=1`$. Its height condition holds since $`2h-t\le2-A<\mu-1`$. We obtain $`N^{2+t+o(1)}`$ distinct equations

```math
W_2 y_1-W_1 y_2=k x,\qquad k\ne0 \tag{8}
```

on distinct labels. Both $`W_i`$ retain the designated largest prime exponent. Section 1 contradicts minimality of $`h`$. Therefore $`r\le h-t`$ for every such $`t`$.

Taking $`W=P_c`$ proves $`r=h-\theta`$ by (7). There can be no divisor of $`s_c`$ of exponent strictly between zero and $`r`$, since multiplying $`P_c`$ by this divisor gives $`t>\theta`$ above. Thus $`s_c`$ is a prime times a subpower integer. Indeed on a further full restriction take the exponent of its largest prime. If the exponent is zero, multiply the prime factors successively up to the first crossing of $`N^{r/2}`$, obtaining a forbidden divisor of exponent $`r/2`$. The only possibility is exponent $`r`$. This proves (4).

## 4. The minimum among all primes

We have $`\Pi\le H_0`$. Fix $`\theta=\Pi`$ and take $`h`$ minimal for this $`\theta`$. Suppose $`h>\Pi`$. By (4) the row exponent $`r=h-\Pi`$ is positive. Pair in the row $`x,z,b`$ as in (6). We may prescribe in $`a'`$ two distinct primes of exponent $`r/2`$ while retaining the pairing exponent $`2+h+r`$.

Here is the argument for any fixed number of distinct primes of prescribed positive exponents with sum $`r`$. First shrink all exponents by a fixed factor $`1-\epsilon\in(0,1)`$, giving sum $`u<r`$. Take products $`d`$ of one prime in the corresponding dyadic range for each exponent, using disjoint constant-factor subintervals for equal exponents. There are $`N^{u+o(1)}`$ such products by the prime number theorem. For each product omit records with $`(d,bc)>1`$. Each record loses a proportion tending uniformly to zero since it has boundedly many prime divisors in these ranges. Hence all but a vanishing proportion of products keep at least half the records.

For each remaining product pair by the value $`a/c\bmod d`$ within the row. The number of rows has exponent $`2+h-r`$, so Cauchy–Schwarz gives at least $`N^{2+h+r-u-o(1)}`$ ordered pairs. Equal records cost only $`N^{2+h+o(1)}`$. For the other pairs $`d\mid a'`$ in (6), and each pair is used at most subpower times by the divisor bound. Summing gives the full pairing exponent. Let $`\epsilon`$ tend to zero sufficiently slowly. This gives the asserted prescription.

Use two equal exponents. As in §2 there are $`N^{2+h+o(1)}`$ distinct outputs. The content exponent in §1 must be zero by minimality of $`h`$ for $`\Pi`$, since a copied coefficient retains that largest prime exponent. Thus both prescribed primes survive. In this new critical family the largest prime of the first coefficient must have exponent at least $`\Pi`$, and there is only room for exponent at most $`h-r=\Pi`$ in addition to the two prescribed primes. Its exponent is therefore $`\Pi`$. But its cofactor contains the two primes of exponent $`r/2`$, contradicting §3 applied at that position. This contradiction proves (3).

At height $`H_0`$ all largest prime exponents must be $`H_0`$ by (3). If $`r>0`$, use the same projection from an occupied regular family with a single prescribed prime of exponent $`r`$. The primitive output has no positive content exponent by minimality of $`H_0`$. Its first coefficient would retain that prime and have to contain a prime of exponent at least $`H_0`$, impossible since $`r\le h-A<A`$ by [the multiplicity bound](../critical-rows/README.md#1-statements). This proves $`r=0`$.

Finally, use [the marked setting proof](../marked-rows/prime.md#2-the-size-bound) with $`H_0`$ in place of $`A`$. The only required input at the larger threshold is that no family of $`N^{2+t+o(1)}`$ distinct raw equations of height at most $`N^{t+o(1)}`$, $`t\le1`$, can have one coefficient with all primes of exponent at most $`H_0-\epsilon`$ for fixed $`\epsilon>0`$. Passing to primitives as in §1 would give a critical family keeping this restriction, contrary to (3). The power-saving versions follow by the same subsequence argument. This finishes Theorem 1.
