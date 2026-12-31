# A triple helps at one missing speed because it blocks another

[Report](blueprint.md) · [Exact program](example42.py) · [Expected output](example42.txt)

This example was prepared after the three closing assignments. It uses the original 41 positive speeds $`1,\ldots,41`$ and one runner at rest. All four changed intervals below are given up to their endpoints. Length is unchanged by those endpoints. A strict time means that every speed $`v`$ satisfies $`\|vt\|>1/42`$.

## 1. Two lists of omissions

Starting from the original 41, remove the five numbers on the left and insert the five on the right. In each experiment, replace only the first number on the right by the indicated alternative.

| Removed | Inserted initially | Switch | Change of strict length |
|---|---|---|---|
| $`41,40,39,38,37`$ | $`82,80,78,76,74`$ | $`82\to123`$ | $`+34523/33131280`$ |
| $`40,38,36,34,32`$ | $`80,76,72,68,64`$ | $`80\to120`$ | $`-89/257040`$ |

For each pattern the program separately minimizes over the 32 assignments using either the double or the triple of each omitted speed. There is a unique minimizer, all doubles for the first pattern and the switched list for the second. This does not bound the optimum for other insertions.

## 2. Locate every possible change in the second pattern

For a time at which the unchanged speeds all clear, some omitted speed $`q`$ fails by spacing $`0,t,\ldots,41t`$. Up to reflection write

```math
t=(h+z/42)/q,\qquad 0<z<1,\quad (h,q)=1.
```

A nonreduced $`h/q`$ would force its smaller, retained denominator to fail. Put $`d=42-q`$ and take $`F\in[d,42)`$ with $`hF\equiv-1\pmod q`$.

Any different original failure $`v`$ must have $`vh-qj=-1`$ for some integer $`j`$ and $`vz\ge d`$. Indeed, the hit inequality is $`|42(vh-qj)+vz|\le q`$. The residual zero is impossible for a different original speed since $`2q>41`$. Only $`v=F`$ could satisfy both tests because $`F-q<d`$. But $`F`$ is odd and retained. Thus exactly one original speed fails on a candidate interval and $`0<z<d/F`$. Each reflected pair has time length $`2/(42q)`$ times its width in $`z`$.

**At $`q=40`$.** The old 80 blocks $`z\le1/2`$. The new 120 blocks $`z\le1/3`$. On the difference we need $`2\le F<6`$ with $`(F,40)=1`$, so $`F=3,\ h=13`$. The unchanged insertions $`64,68,72,76`$ have least absolute residues of $`vh`$ modulo 40 at least 4 here. Hence the gained time consists exactly of

```math
t=(13+z/42)/40,\quad 1/3<z<1/2,
  \qquad\text{and its reflection.}
```

Its total length is $`2(1/2-1/3)/(42\cdot40)=1/5040`$.

**At the other four omitted speeds.** Write $`q=40-2l`$, $`1\le l\le4`$. Its own double requires $`z>1/2`$. Thus $`d\le F<2d`$ with $`(F,q)=1`$. For either $`v=80`$ or $`120`$ to hit, the integer $`f=vh-qj`$ must satisfy $`|42f+vz|\le q`$. It is even, negative because $`vz>40>q`$, and cannot be $`-4`$ or smaller because $`vz<120`$. Hence $`f=-2`$. Multiplying by $`F`$ gives $`2F\equiv v\pmod q`$.

For 80 this means $`F\equiv 2l\pmod{q/2}`$, and for 120 it means $`F\equiv3l\pmod{q/2}`$. Here are all possible units in the indicated short ranges.

| $`l`$ | $`q`$ | $`d\le F<2d,\ (F,q)=1`$ | Candidates for 80 | Candidates for 120 |
|---|---|---|---|---|
| 1 | 38 | 5, 7 | none | none |
| 2 | 36 | 7, 11 | none | none |
| 3 | 34 | 9, 11, 13, 15 | none | 9 |
| 4 | 32 | 11, 13, 15, 17, 19 | none | none |

For $`q=34,\ F=9`$, we have $`h=15`$. The other three unchanged insertions $`64,72,76`$ have least absolute residues of $`vh`$ modulo 34 at least 8. The index's own double 68 clears $`z>1/2`$. The new 120 satisfies $`120\cdot15=53\cdot34-2`$, so $`|120z-84|\le34`$ throughout $`1/2<z<8/9`$. The lost time consists exactly of

```math
t=(15+z/42)/34,\quad 1/2<z<8/9,
  \qquad\text{and its reflection.}
```

Its total length is $`2(8/9-1/2)/(42\cdot34)=1/1836`$. Subtracting gives $`-89/257040`$. The new opening near 40 is smaller than the time it removes near 34.

## 3. Check the calculation without the reduction

From the replication replay directory run

~~~sh
python3 -OB ../../check_verifier_ast.py --strict example42.py
python3 -OB -S example42.py | cmp - example42.txt
~~~

The first computation sorts all rational interval boundaries of the original speeds and the ten possible insertions. It keeps the active speeds on each intervening open interval, evaluates each assignment, and checks the exact changed intervals after merging adjacent pieces. The second calls the [project oracle](../../oracle.py) on each whole list and takes the complement of a union of forbidden intervals. Both use integer and rational arithmetic. Neither uses the asymptotic threshold, the graph reduction or an assumed upper bound on relevant times.
