# [THM_MIDPOINT_RETURN](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [sharp difference inequality]. If $`B\subset[0,T]`$ is measurable, write $`D`$ for the positive spacings $`d`$ for which a positive-measure set of $`t`$ has $`t,t+d,t+2d\in B`$. Then

```math
|D|\ge |B|-T/2. \tag{1}
```

Equality is possible for $`B=[0,T]`$ and $`B=[0,T/3]\cup[2T/3,T]`$.

Step 2 [weighted form]. Suppose $`0\le R,L\le1`$ and for a.e. $`a,b\in(0,T)`$

```math
R(a)<1\quad\Longrightarrow\quad 1-R(b)\le R((a+b)/2)+L(|a-b|/2).
```

Then

```math
\int_0^T R+\int_0^{T/2}L\ \ge T/2. \tag{2}
```

Let $`[\alpha,\beta]`$ be the essential hull of $`\{R<1\}`$, assuming positive measure. Approach each endpoint by good $`a`$ with $`R(a)<1`$. Integrate over $`b`$ in this hull. The midpoint terms in the two inequalities together tend to $`2\int_\alpha^\beta R`$. The difference terms tend to $`4\int_0^{(\beta-\alpha)/2} L`$ by change of variables. The left sides add to $`2\int_\alpha^\beta(1-R)`$. This proves (2) on the shorter interval, and $`R=1`$ outside that interval. Taking $`R=1-1_B,\ L=1_D`$ gives (1) by Fubini on $`(t,d)`$. For the two thirds example the only positive-measure spacings are in $`(0,T/6)`$ since a triple crossing the middle gap requires spacing greater than $`T/3`$.

Step 3 [uses 2, THM_ALL_RAYS Steps 8–9]. Take an actual almost cover of mass at most one, height $`2<C\le3`$, and a weak profile $`f(x,r)=f(x)`$ independent of the profinite coordinate. On any interval $`I\subset(C/2,2)`$ one has

```math
\int_I f+\int_0^{|I|/2} f\ge |I|/2. \tag{3}
```

Indeed use the unshifted test with denominator $`q=(u+v)/2`$ and input $`h=(u-v)/2`$ for $`u,v\in I`$. The only possible positive speeds are $`q,u,v,|h|`$, since $`2q-|h|\ge2\min(u,v)>C`$. All four coefficient rows in $`(q,h)`$ are pairwise nonparallel. Given omission of $`u`$ the probability of missing $`v`$ is at most $`f(q)+f(|h|)`$ by pair independence with $`u`$, as in LEM_MONOTONE_PAIRS Step 3. Scalarity allows the profinite labels to be forgotten here. Apply (2) to the restriction of $`f`$ to $`I`$ and $`L=f`$.

Step 4 [uses 3]. If $`f=1`$ a.e. on a two-sided neighborhood of 2 then

```math
f=1\quad\text{a.e. on }(1+C/4,2). \tag{4}
```

Otherwise let $`y>1+C/4`$ be the essential supremum of the omitted set $`\{f<1\}`$ below 2. Then $`y<2`$. Choose $`T>2-y`$ with $`T<\min(y-C/2,y/2)`$ so small that $`f=1`$ a.e. on $`(y,y+T)`$. At good omitted denominators $`q\uparrow y`$ there is no eligible multiple besides $`q`$ itself. Conditioning on omission of $`q`$ in the unshifted test gives $`\sum_{j\in\mathbb Z} f(|t+jq|)\ge1`$ for a.e. $`t`$. Pass to $`y`$ using continuity of translations in $`L^1`$ and bounded support. The integral of the resulting sum over $`(0,y/2)`$ equals the total mass. Its contribution above one on $`(0,T)`$ is at least $`\int_0^T f+\int_{y-T}^y f`$, because $`f(y+t)=1`$. By (3) the total mass is at least $`(y+T)/2>1`$, impossible.

Step 5 [check and scope]. The oracle ap_offsets tests 16,369 binary unions of intervals, 575 equalities on their essential hulls, 354,988 nonempty triple cells and 196,610 endpoint comparisons, using both interval endpoints. offset_cells verifies the frame lists on 1,622 parameter choices, 57,747 midpoint cells and 11,780 folded positions. Step 4 is a return from a free endpoint to a midpoint inequality. Below the stated interval $`2q-|h|`$ can enter the support, so (3) is not asserted there. No closure for arbitrary residue dependence follows.
