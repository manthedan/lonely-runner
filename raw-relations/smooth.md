# A large prime in every coefficient

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#1-statements). Let

```math
A=(\mu-1)/2>3/4,\qquad E(V)\le N^{3-\kappa}.
```

## 1. Two smooth coefficients suffice for a contradiction

We record explicitly the version of [the smooth estimate](../smooth-slopes/README.md#2-modular-slopes) used here. Under the present hypotheses, for any fixed $`\pi\in(0,A)`$ there is no family of records of count exponent $`2+h`$, with

```math
[H]=[b]=[c]=h\in[0,1],\qquad
P^+(b),P^+(c)\le N^{\pi+o(1)}. \tag{16}
```

The records need not be primitive. For $`\mu\le3`$ this follows also by briefly returning to the modular version of that estimate, as follows.

Write $`m=(b,c)`$, $`B=b/m`$, $`C=c/m`$, $`d=(m,x)`$, $`Q=x/d`$. Take exponents $`D=[d]`$, $`u=[B]=[C]`$, so that $`u+D\le h`$. The congruence (8) holds, with the same gcd bounds, since $`(m/d,Q)=1`$. At fixed $`x,d,y,z`$ the ratio $`B/C`$ is unique. Indeed the determinant of two choices is divisible by $`Q/(Q,y)`$ and $`2u<\mu-D`$. The common gcd is one, so only a sign is free. There are at most $`N^{h-u-D+o(1)}`$ possible $`m`$ and $`a`$ is forced. Thus there are at least $`N^{2+u+D-o(1)}`$ distinct quadruples $`x,d,y,z`$.

For $`u+D>0`$ and $`\mu\le3`$, this contradicts [Theorem 2 for modular slopes](../smooth-slopes/README.md#2-modular-slopes) with limiting coefficient exponent $`u`$. Both lists there are $`V`$, which obeys the minimum reduced height condition by (1). We may increase $`\pi`$ slightly for the stated smoothness test.

If $`\mu>3`$, we need only the [short-product part of that proof](../smooth-slopes/short.md). Here $`u\le1<A`$. Its $`D=0`$ case uses [the short-slope energy theorem](../slope-energy/README.md#2-no-prescribed-coefficient), which applies without an upper bound on the fixed $`\mu`$ and with any fixed polynomial height bound. For $`D>0`$ the repeated-residue argument is unchanged, and the two inequalities used in the walk argument are $`2u<\mu-1`$ and $`\mu>5/2`$. Thus the short-product estimate still applies, with no smoothness assumption in this case.

For $`u+D=0`$, the nonzero equation

```math
d B y+d C z=a' x
```

has subpower coefficients by (1) and the choice of $`u,D`$. Fix all coefficients at subpower cost in the quadruple count, including fixing $`d`$. This is impossible by the elementary bound $`\sqrt{N E(V)}`$ for any fixed nonzero coefficient tuple. Indeed Cauchy–Schwarz against the third label gives the square bound $`N`$ times a count of equal weighted two-term sums. This last count is at most $`E(V)`$ by Cauchy on the two difference multiplicities.

## 2. The three possible positions

Theorem 1 bounds the excess by zero. Suppose (4), including its strengthened version in the statement, fails, or that the asserted saving for $`\mu>3`$ fails. As in [Rows §1](rows.md#1-maximal-excess) take a dyadic height range with excess zero. In the strengthened statement, take one of the defects carrying this count exponent. In the original (4), smoothness of one coefficient implies the corresponding defect on the primitive coefficient.

Pass to the primitive records. If the removed gcd has exponent $`g`$, at the new height exponent $`h=[H_{\mathrm{primitive}}]`$ there are still at least $`N^{2+h-o(1)}`$ records. Indeed at most $`N^{g+o(1)}`$ original records project to each one, and the original height exponent was $`h+g`$. The common scaling does not affect the relative size defect.

The exponent $`h`$ must be positive by the energy estimate in §1. Take the three row exponents as in [Rows §2](rows.md#2-rows-of-completions). The three height exponents equal $`h`$. If any $`r_i`$ is positive, this is (7), applicable since we have maximal excess zero on this sequence. If all $`r_i=0`$, use (5). This rules out any relative size defect. Also $`\mu>3`$ is now impossible by §1 even without smoothness.

Assume $`\mu\le3`$. By renaming positions we may take the remaining defect to be $`P^+(b)\le N^{A-\epsilon}`$. We can assume $`\epsilon<A`$ by decreasing $`\epsilon`$.

* If all $`r_i`$ are zero, apply [Theorem 2 on prime factors](../prime-floor/README.md#1-statements) with weights $`1/H`$ on the primitive records. In its notation $`[D]=\mu`$ by (1). At fixed $`x,y`$, at most subpower many choices occur for each $`c`$. Thus the sum of weights with $`n\mid c`$ is at most $`N^{o(1)}/n`$ by summing $`1/|c|`$ over multiples of $`n`$. The total weight is $`N^{2-o(1)}`$. Its [consequences](../prime-floor/README.md#2-consequences) give a subpower factor times a product of primes each of exponent at least $`\mu-1-h`$, in every coefficient on a surviving family. Since $`h\le1`$ and $`\mu>5/2`$, we have $`2(\mu-1-h)>h`$. Thus just one prime carries the full exponent $`h\ge A`$ in each coefficient, a contradiction.
* Otherwise $`r_c>0`$ by [Rows §3](rows.md#3-a-projection). Use (6) at this row, obtaining records of exponent $`2+h`$ with the two coefficients $`J b_2,-J b_1`$ of full exponent $`h`$ and both smooth as in (16). This contradicts §1.

These contradictions prove Theorem 2.
