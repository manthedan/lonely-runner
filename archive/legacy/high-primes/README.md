# Three large primes in high Lonely Runner triples

**AI-assisted preprint for independent review, 17 December 2026.** A short relation among three speeds can have many small factors. We show that the high triples in the [almost-cover construction](../triple-heights/) follow a much narrower pattern. Each of the three coefficients must have its own large prime, apart from a set of negligible weight.

## 1. Which triples?

Take at most $`N`$ distinct positive integer speeds, with time uniform on the circle and $`\|t\|`$ the distance to the nearest integer. Suppose

```math
\Pr(\|vt\|>1/N\text{ for every speed }v)\to0,\qquad
\#\{(a,b,c,d)\in V^4:a+b=c+d\}\le N^{3-\kappa}
```

for a fixed $`0<\kappa<1`$, where $`V`$ is the speed set. Use the weighted triples of the [raw surplus proposition](../triple-heights/central.md) on the [polynomial normalization](../triple-heights/README.md). They have total weight at least $`c_0N^2`$ for an absolute $`c_0>0`$. For a triple $`x,y,z`$ and its chosen shortest relation $`ax+by+cz=0`$, put

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}=N^\mu,\qquad
h=\max(|a|,|b|,|c|)=N^\alpha.
```

Both heights are unchanged on restoring the common speed factor.

Fix $`\delta>0`$. Outside weight $`o(N^2)`$, every triple with $`D>N^{5/2+\delta}`$ satisfies

```math
|i|=p_i s_i,\quad
p_i\ge N^{\mu-1-\alpha-o(1)}\ge N^{1/2+\delta-o(1)},\quad
1\le s_i\le N^{2\alpha+1-\mu+o(1)}
  \qquad(i=a,b,c),
```

where the three primes are distinct. In particular $`2\alpha+1\ge\mu-o(1)`$.

The theorem does not require that this high range carry significant weight. It also leaves open the case of three prime coefficients and comparable speeds. It does not settle the Lonely Runner conjecture.

## 2. Proof map

* [Prime factors and weighted paths](main.md) proves a more general theorem with no covering assumption. Its main hypothesis bounds the weight at fixed $`x,y`$ for which $`d\mid c`$ by $`N^{o(1)}/d`$, and likewise for the other pairs. The proof follows alternating paths between labels to restrict possible divisors. A rectangle of congruences rules out the remaining composite pattern. [Section 9](main.md#9-central-hits) checks the hypotheses for the application and recovers the prime from an individual displacement at either of the two pairs with absolute bounds.
* [Cofactors](cofactors.md) shows that the three cofactor exponents differ by at most $`1-\alpha`$ in the limit on large families. It bounds how much of a cofactor can be predicted from other labels.
* [Progressions](progressions.md) uses just one opposite divisor bound. For example, even a list of $`N^{o(1)}`$ translated rank-two progressions containing $`x,y`$, chosen separately at each pair, captures only power-saving weight of high completions $`z`$ when the product of side bounds is at most $`N^{3/2}`$.
* [Upper tail](tail.md) sharpens the displacement count. For $`1/2<\theta<1`$ the weight above $`D=N^{2+\theta}`$ is at most $`(F(\theta)-B(\theta)+o(1))N^2`$, with $`F`$ defined in [equation (11)](main.md#9-central-hits) and $`B`$ a strictly positive correction. The proof excludes some multiples of the large prime because no remaining divisor can be the determinant multiplier.

## 3. Finite checks

Run with standard Python from this directory.

```sh
python3 -IB check_main.py
python3 -IB check_additional.py
python3 -IB check_tail.py
```

[Path and factor tests](check_main.py) include 150,340 exponent tuples, 3,000 path identities, 508 factor patterns and 1,500 rectangles. [Additional checks](check_additional.py) include 22,356 first crossings, 55,294 conditional upper bounds and 450 projected lattices. [Tail tests](check_tail.py) include 9,736 exponent configurations. The printed midpoint integrals are illustrative, with no certified quadrature error. These calculations test individual steps and do not establish the limiting arguments.
