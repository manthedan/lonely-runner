# 3. Central labels and the critical slope

1. Call an order index $`\gamma`$ **good** for a given test if it lies in the set below. Several fixed tests can be imposed at once. The useful property is this. A random $`\gamma`$ of any product law satisfying [Rows (5)](rows.md) with a fixed universal constant and unit at every prime through a sufficiently large $`P`$ has positive probability of being good. In particular this applies to additive Haar restricted to those units. It also applies to the conditional laws explicitly constructed below. Statements about profiles on these sets hold almost everywhere in additive Haar. We only use those conditional laws inside changes of variables that recover absolutely continuous measures on integrating the original $`J`$.

2. Choose a fixed $`B`$ and use Rows §§6–10. Suppose a positive mass of tail labels has **no** noncentral $`r`$ at $`x=1/2`$, for a set of $`z`$'s of positive length in a fixed open interval, at every admitted lift. More generally it suffices that a positive mass is lost on average in (3). Suppose either the interval lies below one and above $`1/2`$, or it is just above one, so short that the prefix noncentral cost at half is less than a quarter of the loss. In the former case the prefix noncentral cost at half is zero. Then, for some $`\delta>0`$, for almost every good $`\gamma`$ and $`1/2<x<1/2+\delta`$, the central sum must reach at least one provided the menu of possible central labels is the same throughout the $`z`$-interval. A fixed superset of the menu suffices. More precisely the sum of the $`f_b(jx,j\gamma)`$ over that superset is at least one.

3. To see this, fix the positive loss margin. Choose $`H`$ large enough that the tail cost in Rows (4), integrated over profiles with $`T>H`$, is less than one eighth of the margin with probability $`>9/10`$ under any of the laws of §1, on $`\psi>1/2`$, by Rows §9 and Markov. Require this cost bound as part of goodness. Choose $`P`$ large enough to make (3) valid through the fixed box and $`\psi`$ sufficiently close to one with probability $`>9/10`$, using $`\mathbb E\sum_{p>P,p\mid\gamma}1/p\ll\sum_{k>P}k^{-7/4}`$. Require the units through $`P`$ and that bound on $`\psi`$. The compact costs are continuous at $`x=1/2`$ by integration in $`U,z`$, giving a strict upper bound less than $`1/2`$ for all noncentral costs together on the indicated orders, after increasing $`H,P`$ if needed. Integration here is over $`y`$ of length $`x`$, primitive $`\alpha`$ normalized conditionally on $`\gamma`$, lifts and averaged $`z`$. Where the central menu has sum below one, Rows §5 and §10 require at least $`x`$, a contradiction. The estimates work as well just below half when $`z>1`$. For finitely many tests reduce the probability of each exception accordingly.

4. Here are the applications, always referring to the tail.
   * If $`f_1`$ has mass on $`(1/2,1)`$, use $`B=1,\ 1/2<z<1`$ near $`1/2`$, losing a positive mass of these labels. The only possible central label is $`q`$. Thus

```math
f_1(x,\gamma)=1\qquad (1/2<x<1/2+\delta,\ \gamma\text{ good}). \tag{7}
```

   * If some $`b>1`$ has mass at $`U<b/2`$, choose the least such $`B=b`$. Use $`z>1`$ sufficiently near one. A fixed positive mass at $`U<B/2`$ has no nonzero multiple of $`B`$ in its window. The prefix noncentral cost tends to zero as the interval shrinks. At $`x`$ just above half the central possibilities are $`j q`$ at denominator $`B`$, $`1\le j<B,\ (j,B)=1`$. Smaller divisors of $`B`$ would have numerator below half their denominator in scaled units, impossible by minimality. Thus

```math
\sum_{1\le j<B,\ (j,B)=1} f_B(jx,j\gamma)\ge1. \tag{8}
```

   * Suppose neither case occurs but some $`b>1`$ has mass at $`U<b`$. Take the least such $`B=b`$ and let $`s`$ be the essential lower edge of its $`U`$ support, $`B/2\le s<B`$. Choose a $`z`$-interval with

```math
2s<B/z<\lfloor 2s\rfloor+1
```

     if $`2s`$ is nonintegral, and with $`2s<B/z<2s+1`$ otherwise, staying inside $`(1/2,1)`$. This loses a positive mass near $`s`$. Smaller denominators have no eligible central term, by $`x<z`$ and the absence of the ordinary upper half. A central numerator $`j q`$ with $`j<2s`$ is impossible by size for $`x`$ sufficiently close to half. Thus $`j=2s`$ is integral, coprime to $`B`$, and

```math
f_B(jx,j\gamma)=1. \tag{9}
```

All assertions about $`x`$ are almost everywhere. The decisive step in all three tests is conditioning on the *absence* of a central hit before charging the other columns.

5. At $`x=1/2,z=1`$ use unit orders and unit lifts. Approach first $`z\downarrow1`$ at $`x<1/2`$, then $`x\uparrow1/2`$. The prefix contributes nothing in that limit. The central term $`q`$ is excluded on the approaching side. Apply Rows (1),(6). Each tail occurrence has at most one eligible nonzero $`r`$ since the permitted interval has length $`b`$. Consequently the tail mass is exactly $`1/2`$ and

```math
S_{\mathrm{tail}}=1\quad\text{almost everywhere}. \tag{10}
```

All positive columns have the same slope $`\lambda=m/r`$ at that point by the second inequality in (1). If all tail $`U\ge b/2`$, (10) applies to **any fixed lift $`A`$** since no tail central hit was possible on the approaching side. All statements are valid with $`y`$ on the entire real line, using countably many periods and the transformation $`y\mapsto y+x,\ \alpha\mapsto\alpha+\gamma,\ m\mapsto m-r`$. In particular

```math
\lambda(y+1/2,\alpha+\gamma,\gamma,A)=\lambda(y,\alpha,\gamma,A)-1. \tag{11}
```

6. When the slopes are bounded on compact $`y`$-intervals, $`\lambda`$ is nonincreasing in $`y`$ up to null sets at almost every choice of the other inputs. Indeed at $`x=1/2-t,\ z=1^+`$ the contributing columns are still eligible at $`1/2`$ and $`y-\lambda t`$, with identical arguments. For $`E_l=\{y:\lambda(y)=l\}`$ this gives

```math
\sum_l 1_{E_l}(y-lt)\ge1.
```

Use a sequence $`t\downarrow0`$, subtract the equality at zero, integrate against a nonnegative smooth compact test and divide by $`t`$. Changing variables yields $`\int\lambda\phi'\ge0`$, hence the claim by smoothing. One may first restrict slopes occurring in the estimate on the original compact support, and enlarge the right side to include any other fixed bounded range. Boundedness in both frames follows from $`l=(U/r-y)/x`$ when $`b`$ is bounded, or $`U\ge b`$, or $`A=0,\ U\ge b/2`$ (then $`r\ge b`$ and $`U/r\le3/2`$). We give a separate tail justification in [Angles §9](angles.md). This extends the argument of Half Interval §2 (repository file archive/legacy/half-interval/half.md) across cell boundaries.

# 4. A conditional residue calculation

7. For a fixed nonzero $`r`$ and a fixed $`m`$, the distribution of $`J=r\alpha+m\gamma`$ with $`\alpha`$ additive, $`\gamma`$ a uniform unit, has positive bounded density on $`(J,r)=(m,r)`$, zero elsewhere. Given $`J`$, $`\gamma`$ is uniform on units with $`m\gamma\equiv J\bmod r`$ and $`\alpha=(J-m\gamma)/r`$. This follows by direct finite residue counts, or changing variables for each $`\gamma`$. We need to make $`\alpha`$ good. After cancellation we have

```math
K=a\alpha+t\gamma,\quad (a,t)=(a,K)=1,
```

where $`a`$ is a nonzero integer and $`t\ne0`$. A sufficient condition is that no prime divides both $`K,t`$, and if $`a,t`$ are both odd, $`K`$ is even. Indeed at $`p\mid a`$ the law of $`\alpha_p`$ is additive Haar. At $`p\nmid a,\ p\mid t`$ it is always a unit. At the remaining primes it is additive Haar excluding the class $`K/a`$ modulo $`p`$. The conditions allow us to force units at every prime through any finite cutoff with positive probability. At larger primes the chance of divisibility by $`p^e`$ is at most $`p^{-e}/(1-1/p)`$. By independence this gives (5) with an absolute constant using $`d/\varphi(d)\ll d^{1/4}`$. Thus the chance of goodness is positive, by §1. This is used for positive-measure overlap, without a pointwise claim for exceptional $`J`$.
