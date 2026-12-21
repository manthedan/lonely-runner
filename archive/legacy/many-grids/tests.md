# Two tests on individual labels

[The many-grid theorem](README.md) · [The grid inverse theorem](../grid-inverse/README.md)

## 1. Testing which labels cover the time circle

Let $`V`$ be an almost cover with the notation of [the statement](README.md#1-statement). Fix any integer $`k\ge3`$. There exist $`\beta>0`$ and $`c_1>0`$ such that the following two tests are each equivalent to (1) for every $`H_N\to\infty`$.

* For each speed $`v`$ take the conditional moment
  $`B(v)=\mathbb E[X_V(t)^2\mid\|vt\|\le1/N]`$.
  Put $`F_B=\{v\in V:B(v)\ge N^{1-\beta}\}`$.
  The first test is $`\limsup_N p_N(F_B)<c_1`$.
* For each speed $`v`$ count ordered tuples $`(v,v_2,\ldots,v_k)`$ of distinct elements of $`V`$ admitting a nonzero integer relation with all coefficients of magnitude at most $`N^{(1+\beta)/(k-1)}`$. Let $`F_k`$ be the set of $`v`$ with at least $`N^{k-1-\beta}`$ such tuples.
  The second test is $`\limsup_N p_N(F_k)<c_1`$.

In fact the same equivalence holds for $`F_B\cup F_k`$. On success, both individual miss probabilities tend to zero. The thresholds test which labels supply the coverage. A lower bound on the total third moment alone does not enter as a sufficient hypothesis here.

## 2. Necessity

Take an almost-covering sublist $`J`$ on $`g[N\log N]`$, with more than $`.51N`$ labels for large $`N`$ as in [the proof](README.md#5-the-same-grid-for-every-sublist). All its labels hit when $`\|gt\|\le1/(N^2\log N)`$. For each $`v\in J`$ this event has conditional probability at least $`1/(N\log N)`$ given its own hit. Hence $`B(v)\ge .51^2 N/\log N`$.

For any $`k`$ labels in $`J`$ the quotients by $`g`$ are at most $`N\log N`$. Put $`T=\lfloor N^{(1+\beta)/(k-1)}\rfloor`$. There are $`(T+1)^k>1+kTN\log N`$ sums counted with their coefficient vectors in $`[0,T]^k\cap\mathbb Z^k`$, for large $`N`$. Two equal sums give the required relation. Each label in $`J`$ has at least a positive constant times $`N^{k-1}`$ such tuples of distinct labels. This proves necessity, with both miss probabilities tending to zero.

## 3. The exceptional labels outside the degree list

Let $`D=D_\xi(V)`$ from [Theorem 2](README.md#2-a-criterion-in-measure) and $`R=V\setminus D`$.
Choose

```math
0<\theta<\min(\xi,1/(k-1)),\qquad
\epsilon=\theta^3/256,\qquad \beta=\epsilon/24.
```

No grid of length $`N^{1+0.8\theta}`$ contains $`N^{1-0.3\theta^2}`$ labels from $`R`$ for large $`N`$. Otherwise every one of those labels has more than $`N^{1-\xi}`$ other neighbors of the required height, by the two strict exponent inequalities. Thus [the quantitative grid inverse estimates](../grid-inverse/README.md#proof-and-quantitative-bounds) apply to $`R`$ with this $`\theta`$.

First they give $`\mathbb E X_R^3\le N^{1-\epsilon/2+o(1)}`$, whereas $`\mathbb E X_V^3\le N^{1+o(1)}`$ universally. Consequently

```math
\frac2N\sum_{v\in R} B(v)
  =\mathbb E[X_R X_V^2]\le
  (\mathbb E X_R^3)^{1/3}(\mathbb E X_V^3)^{2/3}
  \le N^{1-\epsilon/6+o(1)}.
```

In particular $`|F_B\setminus D|\le N^{1-\epsilon/8+o(1)}`$.

For the second test put $`\lambda=(1+\beta)/(k-1)`$ so $`T=\lfloor N^\lambda\rfloor`$. For $`U=R,V`$ let $`r_U`$ count signed products $`av`$ with $`v\in U`$ and $`1\le |a|\le T`$. Write $`M=2NT`$. We have
$`\|r_U\|_1\le M`$ and $`\|r_U\|_2^2\le M N^{o(1)}`$ in counting measure. For $`f_U(t)=\sum_x r_U(x)e^{2\pi i x t}`$ the [same energy estimates](../grid-inverse/energy.md) give

```math
\int |f_R|^4\le M^3 N^{-\epsilon},\qquad
\int |f_V|^4\le M^3 N^{o(1)}
```

since $`\lambda\ge\theta`$. We count tuples with first label in $`R`$ and all others in $`V`$. For relations of full support the total, even counting coefficient choices, is bounded for $`k=3`$ by

```math
\int |f_R|\,|f_V|^2\le
  \|f_R\|_4\|f_V\|_4\|f_V\|_2
  \le M^2 N^{-\epsilon/4+o(1)}.
```

For $`k\ge4`$ use the fourth norms for the first four factors and $`\|f_V\|_\infty\le M`$ for the rest to obtain
$`M^{k-1} N^{-\epsilon/4+o(1)}`$.
For any smaller support of size $`2\le j<k`$, using the whole list, two second norms and $`j-2`$ suprema give
$`N^{k-j}M^{j-1}N^{o(1)}`$, including the free labels. This last bound does not require that the first coefficient be nonzero.

Since $`1-(k-2)\lambda>\epsilon/4`$, the total number of qualifying tuples starting in $`R`$ is at most $`N^{k+\beta-\epsilon/4+o(1)}`$. In particular $`|F_k\setminus D|\le N^{1+2\beta-\epsilon/4+o(1)}`$.

## 4. Sufficiency

Take $`c_1=c/2`$ for the absolute $`c`$ of Theorem 2. Even for the combined test,

```math
p_N(D)\le p_N(F_B\cup F_k)+\frac2N |(F_B\cup F_k)\setminus D|
  \le p_N(F_B\cup F_k)+o(1).
```

Apply Theorem 2. Conversely, on a subsequence where (1) fails with miss bounded away from zero for some $`H_N\to\infty`$, the degree list must have miss at least $`c`$ eventually by (2)–(3) of that theorem. At a set of times of measure at least $`c-o(1)`$, at least one speed returns and **every** returning speed is outside all three sets $`D,F_B,F_k`$.
