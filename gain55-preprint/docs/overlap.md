# A second proof of the retained-overlap bound

This is the argument formalized in [Projection.lean](../lean/Gain55/Projection.lean), [Overlap.lean](../lean/Gain55/Overlap.lean) and [Statistic.lean](../lean/Gain55/Statistic.lean). It gives (13) of the [preprint](../gain55.md) directly, without needing the sharper intermediate term in (12).

Use the notation of §4. For $`Q=p^h`$, let $`A=X_{\mathcal A}`$ count hits of multiples of $`Q`$ and $`W=X_{\mathcal W}`$ hits of nonmultiples. Write $`X=A+W`$, $`q=\int A`$, $`a=\int W`$ and $`C=\int A\mathbf{1}_{X\ge2}`$. Define

```math
U=\mathbf{1}_{A>0},\qquad F=U\mathbf{1}_{W>0},\qquad
D=4\mathbf{1}_{X>0}+2\mathbf{1}_{X\ge2}-3-A-A\mathbf{1}_{X\ge2}.
```

Here $`D`$ denotes a pointwise function only in this note. Since $`|\{X\ge2\}|=\eta+\delta-J'`$, $`a+q=1+\eta`$ and $`J'\le J+\delta`$,

```math
\int D=a+\eta-C-2J'-2\delta
       \ge a+\eta-C-2J-4\delta.
```

## A pointwise estimate

Fix a translation by $`j/Q`$. Use primes for the values at the translated point. We have $`A'=A`$ and

```math
2WW'\ \ge\ D+D'-F-F'+2FF'.
```

On $`A>0`$, we have $`D\le F`$. Indeed $`D=F`$ for $`A=1`$, while $`D\le0`$ for $`A\ge2`$. Also $`F\le W`$. On $`A=0`$ both overlap indicators vanish. The values of $`D`$ are $`-3,1,3`$ according as $`W=0, W=1, W\ge2`$. These three cases give the displayed inequality directly, including the case in which either count is zero.

Integrating gives $`\int WW'\ge\int D-(\int F-\int FF')`$. For every shift the loss in parentheses is nonnegative and at most $`\int F\le C`$.

## An independent bound on the same loss

For a real simple function $`H`$ write $`H_j(t)=H(t+j/Q)`$. Reindexing the finite sum and translating the integral gives

```math
\sum_{j=0}^{Q-1}\int H H_j
=\frac1Q\int\left(\sum_{j=0}^{Q-1}H_j\right)^2\ge0.
```

Apply this to $`H=2F-U`$. Since $`U_j=U`$, $`U^2=U`$ and $`UF=F`$, expansion yields

```math
\sum_{j=0}^{Q-1}\left(\int F-\int FF_j\right)
\le \frac{Q}{4}\int U\le \frac{Qq}{4}.
```

Discarding nonunit shifts can only decrease the left side. Dividing by the number $`Q(p-1)/p`$ of unit shifts bounds their average loss by $`pq/(4(p-1))`$. Combining this with the bound $`C`$ proves

```math
S_Q\ge a+\eta-\min\left(2C+2J,\ C+2J+\frac{pq}{4(p-1)}\right)-4\delta,
```

as required.
