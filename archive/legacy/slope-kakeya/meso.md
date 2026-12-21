# Integer steps into the surrounding square

[Main results and proof index](README.md)

Use the [neighboring triples](adjacent.md#3-two-sets-with-small-difference-sets) in one retained square with a fixed $`0<\delta\le1/1000`$. Thus $`\lesssim`$ and $`\gtrsim`$ allow subpower factors in $`X`$. We write $`\alpha E`$ for scalar dilation. Put $`c=s_3/(s_2-s_3)`$ and $`t=s_2`$ there, and keep the integer point sets $`A,B`$ of size $`\asymp X^2`$. They satisfy

```math
|A-A|,\ |B-B|,\ |A+c B|\lesssim X^2. \tag{1}
```

In particular $`c`$ is nonzero of polynomial height, where the height of a rational number is the larger absolute entry in its reduced numerator-denominator pair.

**Claim.** There are $`\gtrsim X^\delta`$ distinct rational numbers $`q\notin\{0,1\}`$ with a common positive reduced denominator $`D_1\mid t`$ and

```math
q=R/D_1,\qquad |R|,D_1\lesssim X^{40\delta},
  \qquad |A+\gamma_q B|\lesssim X^{2+21\delta},
  \qquad \gamma_q=\frac q{1-q}. \tag{2}
```

The estimates are uniform in the retained squares.

## 1. A sumset for a frequent step

Each of the $`\gtrsim X^4`$ retained pairs $`x,y`$ has $`y-x=tj`$ for a primitive vector $`j`$ of length $`\asymp X^{7/6}`$. There are $`\gtrsim X^\delta`$ other marked points on this line in the surrounding square. Each is of the form

```math
x+i j=(1-q)x+q y,\qquad q=i/t,\qquad
|i|\lesssim X^{1/3+\delta},
```

by primitivity and the side bound in [the square construction](adjacent.md#1-two-square-counts). The surrounding square contains at most $`\lesssim X^{2+2\delta}`$ points.

Group the $`\gtrsim X^{4+\delta}`$ choices of $`(x,y,q)`$ by reduced denominator $`D_1\mid t`$ and the three dyadic ranges of $`|R|`$, the number of pairs at that step, and the height of $`\lambda_q=\gamma_q/c`$. Take a group retaining this same lower bound. Indeed $`t`$ has subpower many divisors and all heights are polynomial in $`X`$. Along a subsequence write $`X^{\alpha+o(1)}`$ for the common height scale and $`X^{\beta+o(1)}`$ for the number of steps $`q`$ in the group. Then

```math
\delta\le\beta\le\min(\alpha,1/3+\delta). \tag{3}
```

The lower bound follows from the pair count and the second upper bound from the range of $`i`$. To see $`\beta\le\alpha`$, write $`c=v/u`$ in lowest terms. In

```math
\lambda_q=\frac{uR}{v(D_1-R)}
```

the factor $`|R|/\gcd(|R|,|v|)`$ divides the absolute reduced numerator because $`(R,D_1)=1`$. There are subpower many divisors of $`|v|`$. This proves the estimate.

By the dyadic choice every one of these $`\asymp X^\beta`$ steps has $`\gtrsim X^{4+\delta-\beta}`$ pairs. For each retained $`q`$ some single value of $`x+\gamma_q y`$ has $`\gtrsim X^{2-\delta-\beta}`$ representations because the surrounding square is fixed. Therefore

```math
|A+\gamma_q B|\lesssim X^{2+\delta+\beta}. \tag{4}
```

Indeed choose one pair per value of the sum on $`A\times B`$. Take its two differences against any representation of the frequent value. From those differences recover the chosen sum and thus its chosen representation, then the other representation. This gives (4) by (1).

## 2. Bounding the rational heights

For finite nonempty sets the triangle inequality

```math
|E-G|\le |E-F|\,|F-G|/|F|
```

follows by fixing one representation of each difference and inserting any intermediate element of $`F`$. Apply it with $`E=A`$, $`G=\lambda_q A`$ and $`F=-\gamma_q B`$. Since $`\gamma_q/\lambda_q=c`$, (1) and (4) give

```math
|A-\lambda_q A|\lesssim X^{2+\delta+\beta}.
```

Iterating the triangle inequality with successive dilates gives for every fixed positive integer $`k`$

```math
|A-\lambda_q^k A|\lesssim X^{2+k(\delta+\beta)}.
```

Take $`k=\lfloor (3/2)/\alpha\rfloor+1`$. The height of $`\lambda_q^k`$ exceeds $`X^{3/2}`$ by a fixed power. Thus all differences in the last display have unique representations. Indeed an equality would make one of the two componentwise integer differences divisible by the larger entry of the reduced pair, whereas the diameter of $`A`$ is $`\lesssim X^{3/2}`$. It follows that

```math
2\le k(\delta+\beta).
```

If $`\alpha>31/100`$ then $`k\le5`$, contradicting (3) since $`5(1/3+2\delta)<2`$. If $`20\delta\le\alpha\le31/100`$, then

```math
k(\delta+\beta)\le(3/2+\alpha)(1+\delta/\alpha)
  \le1.81\cdot1.05<2.
```

Consequently $`\alpha\le20\delta`$. In particular (4) gives the desired sumset estimate.

## 3. Removing the fixed scalar

Take any two distinct retained numerators $`R_1,R_2`$. Their corresponding ratio of the $`\lambda_q`$ is

```math
\frac{R_1(D_1-R_2)}{R_2(D_1-R_1)}
```

of height $`\lesssim X^{40\delta}`$. The gcd of the two displayed entries divides $`R_1-R_2`$, since it divides $`D_1(R_1-R_2)`$ and is coprime to $`D_1`$. Subtracting the reduced entries gives $`D_1\lesssim X^{40\delta}`$. The smaller absolute numerator is at least $`M_1/2`$ for $`M_1=\max_i|R_i|`$ by the dyadic choice. If $`M_1\ge4D_1`$, the larger unreduced entry has size at least $`M_1^2/4`$. Division by the common divisor of size at most $`2M_1`$ gives $`M_1\lesssim X^{40\delta}`$ in this case.

There are $`\gtrsim X^\delta`$ steps by (3), so this argument applies to all of them. It gives (2) without requiring any subpower bound on the height of $`c`$. All limiting inequalities hold along every subsequence where the two logarithmic exponents converge. This gives the asserted uniform subpower allowances by passing to a further subsequence if necessary.
