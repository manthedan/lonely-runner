# A strict bound for the exponential rate

[Main results and proof index](README.md)

Take $`\eta=1/100`$ in the coincidence test. With $`J_0=1+2r_0^2+(r_0^2+d)^2`$ we show that

```math
-\frac32-\log s-2\lambda\log u_0
  -\lambda(1-\log\lambda)
  +\sqrt{J_0(1+s^2+2(u_0-r_0)^2/d)}<-\frac1{50}. \tag{24}
```

At fixed positive $`r_0,d,s,u_0`$ this function is convex in $`\lambda\ge0`$, including the continuous endpoint at zero. The table gives parameters for each interval. The four parameter columns are **hundredths**, so the first row uses $`r_0=.15,d=.04,s=1.25,u_0=.16`$.

| $`\lambda`$ interval | $`100r_0`$ | $`100d`$ | $`100s`$ | $`100u_0`$ |
|---|---:|---:|---:|---:|
| $`[0,.1]`$ | 15 | 4 | 125 | 16 |
| $`[.1,.2]`$ | 25 | 14 | 123 | 34 |
| $`[.2,.3]`$ | 28 | 22 | 122 | 46 |
| $`[.3,.43]`$ | 30 | 31 | 123 | 59 |
| $`[.43,.6]`$ | 30 | 39 | 126 | 72 |
| $`[.6,.9]`$ | 28 | 48 | 130 | 89 |
| $`[.9,1.5]`$ | 26 | 58 | 138 | 115 |
| $`[1.5,3]`$ | 21 | 70 | 154 | 163 |
| $`[3,10]`$ | 14 | 82 | 186 | 273 |
| $`[10,21]`$ | 7 | 92 | 264 | 624 |

For an elementary verification of (24), at the twenty endpoints evaluate each logarithm by first reducing its argument by powers of two to $`[1,2]`$. For $`1\le y\le2`$ use

```math
2\sum_{j=0}^{11}\frac{v^{2j+1}}{2j+1}\ \le\ \log y
\ \le\ 2\sum_{j=0}^{11}\frac{v^{2j+1}}{2j+1}
  +\frac{2v^{25}}{25(1-v^2)},\qquad v=\frac{y-1}{y+1}.
```

Use upper bounds on positively weighted logs and lower bounds on negatively weighted ones. Moving the radical to the other side leaves a positive rational upper target whose square exceeds the radicand in every row. The [rational certificate](check_rate.py) gives the full loop.

For $`\lambda\ge21`$ take $`r_0=d=s=1`$ and $`u_0=\lambda`$. The radical is at most $`4\lambda`$, so the left side is at most $`-3/2+\lambda(3-\log\lambda)`$, smaller than $`-1/50`$. Here $`e^3<21`$ follows for example from the same logarithm bound. All parameters are bounded above and away from zero on bounded $`\lambda`$ intervals. This completes [the estimate (23)](trace.md#4-summation).
