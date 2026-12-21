# Counting only the core directions

[Main results and proof index](README.md)

Under condition (1) of [Small near groups](variance.md) alone, the conclusion holds with at most $`(13/28+o(1))N`$ outside speeds.

Use [the $`17/36`$ argument](scalar.md) with $`b=13/14`$, retaining only the first four relations in (4). These hold by the proof of [Small near groups §2](variance.md#2-mixed-moments) under (1) even when all outside directions are distinct. Use $`\beta\ge7/8`$ by the proof of the first case of Small near groups. Thus $`c\le9/8`$, $`s\ge(2/3)(7/8)>.58`$ and $`s\le b`$. We still have

```math
v\le V(s,c)=\frac{(1-s-2d/3)^2}{2d},\qquad d=\max(1-b,c-1).
```

Use the polynomial

```math
R(n)=A+B_1n+C(n)_2+D(n)_3,\qquad L(n)=1-A+Hn+J(n)_2.
```

The rows below use exact decimals.

| $`s`$ | $`A`$ | $`B_1`$ | $`C`$ | $`D`$ | $`H`$ | $`J`$ |
|---|---|---|---|---|---|---|
| $`[.58,.71]`$ | $`16.85684`$ | $`-16.85734`$ | $`6.95682`$ | $`-1.3713`$ | $`13.70379`$ | $`-4.0598`$ |
| $`[.71,.755]`$ | $`7.5949`$ | $`-7.5954`$ | $`2.70202`$ | $`-.40165`$ | $`6.57161`$ | $`-1.79401`$ |
| $`[.755,.82]`$ | $`5.32124`$ | $`-5.36739`$ | $`1.88526`$ | $`-.26987`$ | $`4.74857`$ | $`-1.30654`$ |
| $`[.82,.88]`$ | $`2.95226`$ | $`-3.17334`$ | $`1.03595`$ | $`-.13012`$ | $`2.89158`$ | $`-.76588`$ |
| $`[.88,13/14]`$ | $`1`$ | $`-1.50485`$ | $`.43002`$ | $`-.04062`$ | $`1.42035`$ | $`-.34860`$ |

For $`1\le n\le9`$ check $`4R(n)+L(n)_+^2\le0`$ directly, and beyond nine both polynomials are negative and decreasing by first and second differences. At $`n=0`$, $`R(n)+L(n)Z-Z^2=(1-Z)(A+Z)`$. Hence by (1) in the scalar argument the expected positive part tends to zero. This gives

```math
0\ge A+B_1 c+C c^2+D c^3+(1-A+Hc+Jc^2)s-s^2-V(s,c).
```

As there, use concavity in $`s`$ and upper chords of $`V`$ on $`[0,2-b]`$ and $`[2-b,9/8]`$ in $`c`$. The [exact arithmetic check](check_core_count.py) verifies the integer tests and the positivity of all 80 Bernstein coefficients. The smallest coefficient is $`195450617/49392000000`$. This gives a contradiction.
