# A one-list displacement bound

[Main results and proof index](README.md)

Let $`U=U_N`$ be a list of at most $`N`$ distinct positive integer speeds bounded by $`N^C`$ for fixed $`C`$. Suppose for some $`\epsilon>0`$ all but $`o(N^2)`$ ordered pairs have $`\max(v,w)/\gcd(v,w)>N^{1+\epsilon}`$. For each speed use a fixed winner mask obtained by electing the least speed at each rational center in a list that contains this speed. The containing lists can differ between speeds, each consisting of $`O(N)`$ distinct polynomially bounded positive integer labels with the bounds uniform. A sublist can keep its old masks. Let $`Y`$ count its retained intervals of radius $`1/(Nv)`$ at uniform time, and suppose $`\mathbb E Y\to t`$. One may use the separate election in $`U`$. If $`t\ge1/2`$ then

```math
\liminf\Pr(Y=0)\ge\frac{1-t+1/4}{2}. \tag{1}
```

Equivalently $`\liminf\mathbb E(Y-1)_+\ge(t-3/4)/2`$. We need no scale assumption on the empirical speeds and no almost coverage.

## 1. Turnover

Work on the real line with all integral translates of each retained interval. Write $`\omega_v`$ for the proportion of centers retained at $`v`$. Set

```math
S(h)=\sum_{v\in U}\omega_v\min(vh,2/N), \qquad
S(h_0)=s<\min(1,t).
```

Take $`s>0`$ fixed. Here $`h_0`$ exists by continuity for $`N`$ large. For a shift $`h\in[h_0,(1+\delta)h_0]`$ with $`0<\delta<1`$, let $`B,C`$ count intervals covering only the first and only the second endpoint respectively. The comparison is by actual real center even across turns. Thus $`\mathbb E B=\mathbb E C=S(h)`$, and $`s\le S(h)\le(1+\delta)s`$. We claim that on averaging $`h`$ uniformly in that range,

```math
\mathbb E BC\le (1+\delta)^2s^2+o_\delta(1).
```

For a high pair the calculation in [Level pairs](../level-pairs/README.md#2-the-centered-counts-and-growing-unions) gives the product of means at the two speeds up to $`O(N^{-2-\epsilon+o(1)})`$. Each test is a translate of a subinterval of the basic window. A mask is a function of the gcd of the numerator and speed, so the total divisor coefficient bound $`N^{o(1)}`$ there applies even with different elections. The mesh error only uses the variation of a trapezoid over the circle, unchanged by translation. Thus the estimate holds independently of the shift.

For an exceptional pair $`v,w`$, including equality, let $`g=\gcd(v,w)`$ and $`L=\operatorname{lcm}(v,w)`$. The center difference lies in $`L^{-1}\mathbb Z`$, with $`g`$ possible pairs modulo joint integral translation for each specified difference. Zero difference is excluded even when several intervals are kept at that center by different elections. Such intervals are nested and cannot give opposite changes at the two endpoints.

If $`h_0\le1/(N\min(v,w))`$, there are $`O(L/(N\min(v,w)))`$ possible nonzero differences. Each gives at most $`2/(N\max(v,w))`$ for the overlap length of a single interval pair, so the total is $`O(N^{-2})`$. Otherwise there are $`O(Lh_0)`$ possible differences. The integral of the overlap length of a pair over all real shifts is $`4/(N^2vw)`$ by Fubini. The averaged bound is therefore $`O(gL/(\delta N^2vw))=O_\delta(N^{-2})`$. Summing proves the claim.

## 2. Conclusion

We have $`|Y(\theta)-Y(\theta+h)|=|B-C|\ge B+C-2BC`$. By stationarity and the triangle inequality,

```math
2\,\mathbb E|Y-1|\ge 2s-2(1+\delta)^2s^2-o_\delta(1).
```

Let $`N\to\infty`$, then $`\delta\to0`$, then $`s\uparrow1/2`$. The identity $`\mathbb E|Y-1|=\mathbb E Y-1+2\Pr(Y=0)`$ proves (1).
