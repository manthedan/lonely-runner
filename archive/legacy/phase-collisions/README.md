# A pair of speeds and the possible third labels

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At a fixed pair of speeds, consider a weighted list of possible third speeds in short integer relations. Suppose the opposite coefficient rarely has any prescribed divisor. We prove a bound for the concentration of the third speeds on a generalized arithmetic progression of any fixed rank. The progression can be translated and need not contain the fixed pair. We use two frequencies at which a rounded relation takes the same integer value.

## 1. A progression bound

Take fixed positive integers $`x,y`$, varying with $`N\to\infty`$. Put

```math
g=(x,y),\qquad X=x/g,\qquad Y=y/g
```

with parentheses denoting gcd. Order the pair with $`X\ge Y`$. Consider a finite list of records with third label $`z`$ a positive integer and

```math
a x+b y+c z=0,\qquad
a,b,c\in\mathbb Z,\qquad (a,b,c)=1,\qquad c\ne0.
```

For each record set $`G=(x,y,z)`$ and $`u=g/G`$. Then $`u\mid c`$. Use $`\lesssim`$ for an inequality up to a uniform $`N^{o(1)}`$ factor and $`\asymp_*`$ for two such inequalities. Take

```math
N^\kappa\le H\le N^C,\qquad |a|,|b|,|c|\le H,\qquad
|c|/u\asymp_* H \tag{1}
```

for fixed $`C,\kappa>0`$. Give each record a nonnegative weight $`w`$ and assume just the opposite divisor bound

```math
\sum_{d\mid c/u} w\lesssim 1/d\qquad(d=1,2,\ldots), \tag{2}
```

where the sum runs over records satisfying the indicated divisibility. We allow arbitrary absolute and reduced speed heights.

**Theorem 1.** Fix $`\delta>0`$ and a nonnegative integer $`d`$. At this pair prescribe any progression

```math
\mathcal P=\left\{p_0+\sum_{i=1}^d n_i p_i:
n_i\in\mathbb Z,\ |n_i|\le L_i\right\},
  \qquad L_i\ge1,\qquad V=\prod_{i=1}^d L_i\le N^C.
```

The $`p_i`$ may be real. If $`X\ge N^\delta H V`$, then

```math
\sum_{z\in\mathcal P} w\lesssim N^{-\min(\kappa,\,\delta/(d+2))}. \tag{3}
```

The sum is again over records. The conclusion applies also to any list of $`N^{o(1)}`$ such progressions. No properness, side balance or height condition on the generators is needed.

For comparison, [the kernel count in Three Large Primes](../high-primes/progressions.md) tests progressions containing the fixed pair, with a cost that can involve higher powers of $`H`$. Here we impose (1) and measure the available height by $`X`$. In particular, at every fixed rank the threshold for $`V`$ in (3) is $`X/H`$ up to a power margin.

[Phase collisions](collisions.md) gives a finite bound and proves Theorem 1. [Applications](applications.md) treats weighted triples, conditional concentration and the excess in the triple score bound.

## 2. Checks and background

Run [the finite checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The tests check the arithmetic implication for pairs of frequencies and the finite estimates on small examples. The asymptotic claims use the proofs.

Related geometry concerns [covering lattice points by proper linear subspaces](https://arxiv.org/abs/math/0102030), studied by Bárány, Harcos, Pach and Tardos. The argument here works directly with integer residues. It needs the restriction on the opposite coefficient to bound the weight of each equality.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
