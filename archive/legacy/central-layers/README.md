# Unbalanced equations and central layers in almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The [bounded-equation alternative](../dense-equations/README.md) gives many solutions to a three-term equation or many pairs of relatively small reduced height. We sharpen the equation. Its coefficients can be required to have **no nonempty subset summing to zero**. In particular the equation is not invariant under translation. More generally we obtain arbitrarily long fixed patterns with this property on every triple of entries.

The critical step is to force a positive fraction of the speeds into a progression centered at the origin, **all** of whose side lengths grow. Appending a translation as a side of length two would lose this property.

## 1. The alternative

Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for all }v\in V),
  \qquad H(v,w)=\max(v,w)/\gcd(v,w)
```

for uniform time $`\theta`$ modulo one and distance to the nearest integer. Let $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. For example, use $`\mu=2.7042`$.

**Theorem.** For every fixed integer $`k\ge3`$ there exist $`\delta>0`$, $`C<\infty`$ and $`N_0`$ such that the following holds for any $`N\ge N_0`$ and any set $`V`$ of at most $`N`$ distinct positive integers with $`p_N(V)<\delta`$. At least one of the following holds.

1. There are at least $`\delta N^2`$ ordered pairs of speeds with $`H(v,w)\le N^{\mu-\delta}`$, and some $`g\in\mathbb Z_{>0}`$ satisfies

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

Here $`g[1,L]`$ denotes the positive multiples of $`g`$ up to $`gL`$.
2. For some integers $`2\le q_1<\cdots<q_k\le C`$ in arithmetic progression there are at least $`\delta N^2`$ distinct integer pairs $`(X,Y)`$ such that

```math
v_i=q_i X+(q_i^2+1)Y\in V \qquad (1\le i\le k).
```

The $`v_i`$ are distinct and $`H(v_i,v_j)>N^{\mu-\delta}`$ for all $`i<j`$.

For the assertion on coefficients put

```math
D(a,b)=(b-a)(ab-1).
```

For any three parameters $`a<b<c`$ from the second conclusion the equation on the corresponding speeds has coefficient vector

```math
(D(b,c),-D(a,c),D(a,b)).
```

Indeed these are the signed minors of the two columns in the formula for $`v_i`$. Its sum is $`(b-a)(c-b)(c-a)>0`$. Neither positive term equals $`D(a,c)`$. We have $`D(a,c)>D(a,b)`$, and $`D(b,c)-D(a,c)=(b-a)(c(c-a-b)+1)\ne0`$. Thus there is no nonempty zero subsum, also after division by the common gcd. Two entries determine $`(X,Y)`$, so each such equation occurs on at least $`\delta N^2`$ triples. None of the alternative's conclusions by itself settles the Lonely Runner problem.

## 2. The structural assertion

For the proof we show the following sequential statement at polynomial height. Suppose $`|V|\le N`$, $`V\subset[1,N^A]`$ for fixed $`A`$, and

```math
p_N(V)\to0,\qquad
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
  \qquad (\eta_N\to0). \tag{1}
```

**Proposition.** Along a subsequence there are a fixed $`d\ge2`$, growing real side parameters $`L_i\to\infty`$ with $`\prod_i L_i\asymp N`$, and integer steps $`P_i`$ such that

```math
\Phi(x)=\sum_{i=1}^d P_i x_i,\qquad
x\in\mathbb Z^d,\qquad |x_i|\le L_i \tag{2}
```

gives $`\gg N`$ members of $`V`$. The map is injective on every fixed enlargement of this box for all sufficiently large $`N`$.

Here is the proof strategy. Decompose $`V`$ into a low-energy remainder and pieces in progressions. In the absence of (2), every positive-density piece has to use a genuine offset in the merged lattice presentations. Test on linear lattices having a very short vector in each of finitely many factors. This makes the probability of a hit from any fixed collection of these offset pieces arbitrarily small at any fixed finite set of nearby times. The [conditional moment theorem](../joint-moments/README.md) still applies to the remaining speeds.

* [Finding a scale and suppressing the offset pieces](offsets.md) gives the limiting problem on the line. There may be intervals of infinite length contributed by much slower speeds, and arbitrarily short intervals from the faster end of the distribution.
* [Covering the line](line.md) shows that the surviving part must have mean at least $`3/2`$. This contradicts the upper bound $`13/9`$ from [the two-displacement result](../coupled-mass/README.md#2-the-mass-bound).

In particular, in the proof of this proposition no assumption on the ratios within groups of speeds is needed. Testing just the ordinary linear lattice data suffices.

## 3. Quadratic patterns and arbitrary heights

Suppose the theorem fails. Take a sequence of failures with $`\delta=1/j`$, $`C=j`$ and $`N\to\infty`$ as $`j\to\infty`$. As in [the reduction to polynomial height](../structured-mass/README.md#3-arbitrary-heights-and-arbitrary-deletions), take a sublist still almost covering by [fixed height](../fixed-height/README.md) and divide by its gcd. This gives (1), with $`\eta_N=1/j`$ and even with a weak inequality in the pair test. Indeed a positive density of pairs at or below that threshold in the reduced list gives a label having $`\gg N`$ partners there. The divisor bound partitions these partners by their gcd with the label into $`\exp(O_A(\log N/\log\log N))`$ classes. The largest class gives the grid after restoring the scale, contradicting failure of the first conclusion.

In (2) let $`\mathcal A`$ be the set of index vectors giving members of this reduced list. Its size is at least $`c\prod_i L_i`$ along a subsequence with fixed $`c>0`$. Let $`Q\ge2`$ be a large integer, fixed before $`N`$ tends to infinity. Draw integer vectors $`x,y`$ uniformly and independently from the boxes

```math
|x_i|\le8L_i/Q,\qquad |y_i|\le L_i/Q^2.
```

For any fixed integer $`Q\le q<2Q`$ and any given $`z\in\mathcal A`$ we have

```math
\Pr(q x+(q^2+1)y=z)\gg_d(\prod_i L_i)^{-1}. \tag{3}
```

For each coordinate take $`y_i\equiv z_i\bmod q`$. There are $`\gg L_i/Q^3`$ choices for all large $`N`$, since every $`L_i`$ tends to infinity. The resulting $`x_i`$ satisfies $`|x_i|\le6 L_i/Q`$. The number of pairs per coordinate before restrictions is $`O(L_i^2/Q^3)`$. The constants are independent of $`Q`$.

By summation, with probability bounded below in terms of $`c,d`$ the set of parameters $`q`$ hitting $`\mathcal A`$ has density bounded below in $`[Q,2Q)`$ in terms of $`c,d`$. Choose $`Q`$ sufficiently large in terms of these bounds and $`k`$. By [Szemerédi's theorem, Theorem 9.1.1 in Zhao's notes](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=301) each such parameter set contains a $`k`$-term arithmetic progression with positive step. The same progression works on $`\gg N^2`$ pairs by pigeonholing, since $`Q`$ is fixed. The images $`X=\Phi(x),Y=\Phi(y)`$ give distinct pairs by injectivity on fixed enlargements. Two prescribed output entries determine $`X,Y`$ since $`D(a,b)\ne0`$ for distinct parameters $`a,b\ge2`$. Thus only $`o(N^2)`$ pairs are lost by requiring distinct entries and excluding all speed pairs of height at most $`N^{\mu-1/j}`$. Restoring the common scale preserves the patterns and their pair heights. This contradicts the assumed failures.

## 4. Exact checks

Run [the check script](check_layers.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_layers.py
```

The script checks the two column identities and all nonempty subsums for the $`9{,}139`$ triples from $`[2,40]`$. It also tests the coordinate congruence used for (3) and the charging inequality in [the line argument](line.md#2-an-integrated-bound). In each finite interval example it finds all changes of endpoint order and compares the two one-sided limits on every piece, using rational arithmetic. These checks illustrate finite parts of the proof.
