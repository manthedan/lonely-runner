# Small consecutive frequencies

[Main results and proof index](README.md)

## 1. Reduction to fractions

Keep the legs left by [the three deletions](legs.md#4-deleting-exceptional-legs). We use the following bound at **each** lifted row $`m`$.

**Lemma 2.** Take two legs from $`m`$, with data $`q,h,u,C`$ and $`q',h',u',C'`$ as in (2), and require $`q\ne q'`$. Sum over all such ordered pairs the number of integer pairs

```math
|n|,|n'|\lesssim P^A,\qquad
\|n u-n'u'\|\lesssim P^{-4}. \tag{6}
```

Then the total is $`\lesssim P^{2J}`$.

Here and below fix common subpower allowances in the windows. To prove the lemma, take $`l`$ the nearest integer in (6). Put

```math
B=n q h'-n'q'h,\qquad E=n C h'-n'C'h+l h h'.
```

By (2),

```math
|B|\lesssim P^{2+A},\qquad |Bm-E|\lesssim P^{-2}. \tag{7}
```

Indeed $`P^{A+1}/X\asymp_* P^{-2}`$. If $`B=0`$ then $`E=0`$. Otherwise up to simultaneous sign write $`(B,E)=D(b,c)`$ in lowest terms, $`D>0`$ integral. Take a dyadic band $`D\asymp_*P^\delta`$, passing to limits of exponents. The primitive pair obeys (5). In particular

```math
\delta\le\Delta_* =3/2-g/2+t<2. \tag{8}
```

Suppose first $`h\ne h'`$. Then $`q h'`$ and $`q'h`$ are coprime, even if $`q=h'`$ or $`q'=h`$. Thus $`B`$ determines $`n,n'`$ uniquely for these legs in the stated range since $`A<2`$. This takes care of $`B=0`$ as well, at a cost $`\lesssim P^{2J}`$.

For $`B\ne0`$ the fraction $`c/b`$ matches the first leg if $`h\nmid D`$. This follows from $`q E\equiv C B\bmod h`$ and primitivity. The same holds with primes interchanged for the second leg. By (8) at most one of the two primes divides $`D`$, so the second deletion in [Legs §4](legs.md#4-deleting-exceptional-legs) requires $`\delta\le A/2`$. As $`A/2<1`$, neither prime divides $`D`$, and both legs match $`c/b`$.

## 2. The primitive count

Write $`H(b,c)`$ for the number of remaining legs at $`m`$ matching this primitive pair. The cost from the chosen dyadic band with $`h\ne h'`$ is at most

```math
\lesssim P^\delta\sum_{b,c} H(b,c)^2, \tag{9}
```

where we allow all primitive pairs in (5).

If $`\delta\le1/3`$, use [Cycle Digits (9)](../cycle-digits/degrees.md#1-the-planar-variance-estimate), keeping the factor $`P+V/P`$ in the first inequality there. Now $`V\asymp_*P^{A-2\delta}`$ is the area of an ellipse containing (5) with common slack. We have $`P+V/P\lesssim P`$ since $`A\le5/3`$, and the small groups give $`\kappa=1/3`$ with $`\sigma=J`$.

Thus including also the squared mean,

```math
\sum_{b,c} H(b,c)^2
  \lesssim P^{1+J+1/3}+P^{A-2\delta+2(J-1)}.
```

Since $`\delta\le1/3`$, $`J=5/3`$ and $`A<2`$, both terms suffice in (9).

If $`1/3<\delta\le A/2`$, the first deletion gives $`H(b,c)\lesssim P`$. Triangulation in rank two and primitivity otherwise give $`\lesssim P^{A-2\delta}`$ primitive pairs. Hence (9) is $`\lesssim P^{A-\delta+2}\lesssim P^{2J}`$.

## 3. Equal end labels

Now let $`h=h'`$. Write $`z=C/q\bmod h`$ and $`z'=C'/q'\bmod h`$. If $`B=E=0`$, then $`n=q' t_0,n'=q t_0`$ with $`|t_0|\lesssim P^{A-1}`$. The equation for $`E`$ implies $`h\mid t_0(z-z')`$. Thus with $`z\ne z'`$ only $`n=n'=0`$ occurs for large $`P`$. For $`z=z'`$ the small group bound gives total cost $`\lesssim P^{J+1/3+A-1}`$, within the target.

For $`B\ne0`$, necessarily $`h\mid D`$. Now $`\delta\ge1>A/2`$, and $`D/h`$ is prime to $`h`$ by (8). The two equations give

```math
n q-n'q'=B/h,\qquad n q z-n'q'z'\equiv E/h\bmod h.
```

If $`z=z'`$ we get $`c\equiv z b\bmod h`$, impossible by the second deletion.
If $`z\ne z'`$, these equations fix $`n,n'`$ modulo $`h`$. Together with the exact first equation, they determine the two integers uniquely since differences must be $`q'h t_0,q h t_0`$ and $`A<2`$.

There is at most one choice of $`b,c`$ at this $`m`$ since $`\delta>A/2`$. At fixed $`h`$ the choice of $`D`$ costs at most $`\lesssim P^{\Delta_*-1}`$. Each first leg allows $`\lesssim P^{j+t}`$ second legs, by choosing their first edge and then using the bound $`P^t`$ up to subpowers at a right vertex for fixed label $`h`$. Thus the count is

```math
\lesssim P^{J+j+t+\Delta_*-1}\lesssim P^{2J},
```

since $`j+t+\Delta_*-1=3/2-g/2`$. This completes Lemma 2. All uses of limiting exponents apply uniformly by considering a worst row and dyadic band on a subsequence if any fixed power excess occurs.
