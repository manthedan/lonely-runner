# A five-point configuration of units

Use the [finite weighting question](../README.md#a-finite-question) with $`G=\mathbf Z/(5n)`$ for a power $`n`$ of five, including one. Write $`f_i`$ for the fraction of class $`i\bmod5`$ missing from $`E`$, and $`F=f_1+f_2+f_3+f_4`$.

**Theorem.** The law putting mass $`3/11`$ on the multiples of five and $`8/11`$ on the units, uniform within each part, is feasible if

```math
z+\{-1,1,2,3,4\}h\subseteq E,\qquad
z\equiv0\bmod5,\quad 5\nmid h. \tag{1}
```

If $`E`$ meets all four unit classes and $`F<3/2`$, it contains (1).

Thus relative density **among units** greater than $`5/8`$ suffices when all four unit classes occur. In particular every set of overall density greater than $`3/5`$ avoiding the zero class qualifies, as it cannot miss a second class.

## Finding the repeated class

Choose the repeated unit digit $`j\equiv-h`$. For $`n=1`$ all the units are available and the conclusion is immediate. For larger $`n`$ the [projection criterion](transversal.md) with center $`z`$ and step digit $`-j`$ supplies (1) if

```math
\prod_{i=1}^4(X+iY)^{n f_i(1+\mathbf1_{i=j})}
\notin(X^n,Y^n)
```

in $`\mathbf F_5[X,Y]`$. Each unit digit occurs once and $`j`$ occurs one additional time.

In the descent there, four slopes let us replace the lower bound $`2R-3`$ by $`2R-2`$ for $`R>5`$. Indeed translate one of the four slopes to zero before applying the proof. This linear change preserves the ideal at every scale. Now $`\deg V=3`$ and $`\deg W\le2`$. For total degree at most $`2R-3`$, the low part $`J`$ has degree at most $`R-3`$ and thus $`VJ'-WJ`$ still has degree below $`R`$. The rest of the proof is unchanged. Our choices below keep each exponent strictly less than $`n`$.

Put $`a_i=\lfloor10 f_i\rfloor`$ on the four unit classes, so $`\sum a_i\le14`$. Choose $`j`$ minimizing $`a_j`$. Then $`a_j\le3`$, $`f_j<2/5`$ and $`F+f_j<19/10`$. No scale $`R\ge25`$ can obstruct the criterion since $`(19/10)R<2R-2`$. At scale five the four exponents are $`\lfloor a_i/2\rfloor`$ with the entry at $`j`$ replaced by $`a_j`$. Among the 2,780 possible words, one of the minimizing choices works except at

```math
3443,\qquad4334.
```

In these cases choose $`j`$ with smaller $`f_j`$ among the two entries marked 4. The scale-five exponents are $`1,1,2,4`$ in some order, which works by the [eight-orbit test](transversal.md). We have $`f_j<(3/2-2(3/10))/2=9/20`$ and hence $`F+f_j<39/20`$, excluding $`R\ge125`$. At $`R=25`$ write $`a,b,c,d`$ for the floors of $`50 f_i`$, first on the entries marked 3 and then on those marked 4 with $`j`$ first. Thus

```math
15\le a,b<20,\quad 20\le c\le d<25,\quad a+b+c+d<75.
```

Each of the 46 possibilities has $`\lfloor a/2\rfloor+\lfloor b/2\rfloor+c+\lfloor d/2\rfloor\le47`$, ruling out this last scale. This proves existence.

The exponent tests above are sufficient conditions. To put the density threshold in context, the example

```math
E=\{1,2,3,7,8,9,11,12,14,18,23,24\}
\ \subset\ \mathbf Z/25
```

meets all four unit classes and has relative density $`3/5`$ among units. It contains no configuration (1), as can be checked over the 100 choices of $`z,h`$. This example concerns the configuration alone. It gives no obstruction to the weight itself.

## Prices on the path

Apply the [path and context argument](history.md) with the following changes. Put $`q=z+2h`$. Scaling all group labels by a unit, which preserves the test and the law, take $`j=1`$. Then $`u=h\bmod5=4`$, $`q\equiv e h\bmod5`$ with $`e=2`$ and

```math
q+\{-3,-1,0,1,2\}h\subseteq E.
```

Use this single pair $`q,h`$ and write $`v_0=3/2`$, $`v_i=1`$ for the other four digits. In the context argument use word length four with sites $`-1,0,1,2`$, one past step and one future step, and shifts $`\delta=-1,0,1`$. Average by

```math
\langle T\rangle=\sum_{r=0}^4\int T(x)\,d\mu_{ur}(x).
```

Here the symbol $`z`$ in (1) is a group label, separate from the numerator of the weight ratio in the path argument.

In each arc inequality the two coefficients in the local loss are $`v_{ur}`$ and $`v_{u(e-r)}`$ and the added constant is zero. Thus $`\langle\ell\rangle=L`$. On a terminal arc the nonnegative prices $`d_{r,l}`$ on the difference indices have

```math
\sum_{r,l:\,u(e-2r-l)=i}d_{r,l}=v_i
  \qquad(i\bmod5).
```

Consequently $`\langle F_\ast\rangle\le M(D)`$.

For the two input words mark each pair of occupied sites $`i,j'`$ with $`i-j'\in\{-3,-1,0,1,2\}`$. The sum is a unit and hence primitive. Only use difference indices attained by at least one possible pair. Enlarge the doubles in pure bins as before. Omit a shift from both sides of the transfer if one output layer has no visible slots. The changes of centers, telescoping and path inequalities are otherwise unchanged.

The [checker](check_unit_history.py) verifies the digit calculations and all 61,440 inequalities on 22 contexts and 48 arcs. The [integer data](unit-single.gz) have the same order as in the path argument, with only one configuration. Run `python3 -IB check_unit_history.py`.
