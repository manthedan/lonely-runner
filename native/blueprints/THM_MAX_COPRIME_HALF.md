# Full arity even under pairwise coprimality

[THM_MAX_COPRIME_HALF](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [OBJ_LOCKED_CHAIN].** For every $`k\ge46`$ and every prescribed integer $`M\ge1`$, there exist $`k`$ distinct pairwise coprime positive speeds with one even multiple of $`M`$ and all odds congruent to $`\pm1\bmod M`$, such that every proper restriction attains all phases strictly in $`(1/q,1/2)`$, $`q=k+1`$, but the full set never attains $`[1/q,1/2]`$. The all-plus sign occurs on an open chamber and unsigned clearance exceeds $`1/5`$. Thus the least independent local rejection arity can equal $`k`$ even on these inputs.

2. **Step 2 [1].** Write

```math
L=\lceil(k-1)/4\rceil,\quad s=4L+1-k\in\{0,1,2,3\},\quad
e=(L-s)\bmod2,\quad r=s+e,\quad 2m=L-r.
```

Then $`L\ge12`$, $`r\le4`$. Take variables $`X_i`$ for $`0\le i<m`$, $`E`$, and $`D_j`$ for $`0\le j<L`$. Define

```math
Y_{2i}=E-X_i,\quad Y_{2i+1}=X_i,\quad C_j=E+D_j.
```

Form the length-$`L`$ word $`W`$ by prepending $`r`$ extra copies of $`Y_0`$ to $`Y_0,\ldots,Y_{2m-1}`$. Take $`A_L=D_{L-1}`$ if $`e=0`$ and $`A_L`$ independent otherwise. Set $`A_j=A_{j+1}+C_j-W_j`$ backwards. Use the forms $`E`$, all $`Y_i`$, all $`D_j,C_j,A_j`$ for $`0\le j<L`$, and also $`A_L`$ if $`e=1`$. There are $`1+2m+3L+e=k`$ forms.

3. **Step 3 [2].** Measure phases in units $`1/q`$ modulo $`q=2h`$, $`h=2L+1-s/2`$. With all phases in $`[1,h]`$, equalities between sums of one or two forms on each side hold over the reals since these sums belong to $`(0,q]`$. Thus $`A_j-A_{j+1}=D_j+W'_j\ge2`$ where $`W'_j`$ denotes the mate of $`W_j`$ in its pair. Since $`A_L\ge1`$, we need $`h\ge2L+1`$, forcing equality and all $`Y_i=1`$ as phases. If the speeds of $`Y_0,Y_1`$ are coprime this forces $`qt`$ integral at the witnessing time $`t`$, impossible when they are $`-1,1\bmod q`$.

4. **Step 4 [2].** We give independent phase assignments for each deletion, using the same units. Put $`\eta=1/(100L)`$, $`u=1+\eta`$, $`b=h-\eta/4`$. Start with $`E=2u`$, all $`Y_i=D_j=u`$. Throughout take $`A_L=D_{L-1}`$ also when $`e=1`$, unless prescribed otherwise. Compute $`C,A`$ by Step 2, with reductions modulo $`q`$. The default $`A_j=(2(L-j)+1)u`$ lies in $`(1,h)`$ except at $`j=0`$, since $`(2L-1)u<h`$. Thus deletion of $`A_0`$ works. All assignments below have denominator dividing $`R=2400L`$.

5. **Step 5 [4].** Delete $`E`$ by setting $`E=-2\eta`$, all $`Y_i=D_j=h-\eta`$. Then $`C_j=h-3\eta`$ and $`A_j=h-(1+2(L-j))\eta`$.
For deletion of $`D_j`$ set it to $`-3/4`$, except that $`D_{L-1}=1/8`$ when deleting the identified form $`D_{L-1}=A_L`$ for $`e=0`$. For $`e=1`$ keep $`A_L=u`$ when deleting $`D_{L-1}`$, and delete $`A_L`$ by setting it to $`-3/4`$ alone. In each case the affected retained prefixes decrease from default by between $`7/4`$ and $`7/4+2\eta`$, staying above 1 and making $`A_0<h`$. Every $`C_j`$ stays safe.

6. **Step 6 [4].** To delete $`C_j`$, take $`D_j=b`$. For $`j<L-1`$ also set

```math
D_{L-1}=\tfrac12\bigl(b-(2L-2j-3)u\bigr),
```

which lies in $`(1,h-2u)`$. This makes $`A_{j+1}=b`$, with the later prefixes decreasing to $`A_L`$. For $`j=L-1`$ we already have $`A_{j+1}=b`$. Now $`A_j=u-\eta/2`$ modulo $`q`$, with earlier prefixes increasing by $`2u`$ per step back, at most $`(2L-1)u`$.

7. **Step 7 [4].** Delete $`A_j`$, $`0<j<L-1`$. If $`j=L-2`$ set $`D_{L-1}=2u`$. The resulting $`a=A_{j+1}`$ satisfies $`5u\le a<h`$. Set $`D_{j-1}=D_j=(q-u-a)/2`$, in $`(1,h-2u)`$. This gives $`A_{j-1}=u`$ modulo $`q`$, so both parts of the retained chain pass. For deletion of $`A_{L-1}`$ set $`D_{L-2}=D_{L-1}=(q-u)/3`$, again giving $`A_{L-2}=u`$ and all retained phases safe.

8. **Step 8 [4].** To delete a letter $`Y_i`$ set its mate to $`b`$, itself to $`2u-b`$, and $`D_j=b-2u`$ throughout this pair's block of positions. First suppose this is not the final pair. The increments $`A_j-A_{j+1}`$ within the block are 0 at the mate and $`-2u-\eta/2`$ modulo $`q`$ at the deleted letter. The later chain is unchanged. Its first value is at least $`5u`$, enough for one negative increment. For the initial pair it is $`(2(L-r-2)+1)u\ge13u`$, enough for up to five. Thus no retained phase goes below 1. The earlier prefixes stay below $`h`$, since at least two default steps have been removed.

9. **Step 9 [8].** For the final pair use the same rule but override $`D_{L-1}`$ by

```math
(h+2u-\eta/4)/2 \quad\text{if deleting }Y_{2m-2},\qquad
(h+2u+\eta/4)/2 \quad\text{if deleting }Y_{2m-1}.
```

These lie in $`(1,h-2u)`$. The resulting $`(A_{L-2},A_{L-1})`$ are respectively $`(2u-\eta/2,4u)`$ and $`(2u,2u)`$ modulo $`q`$, again permitting the full earlier chain. For a separate unsigned solution with no deletions take $`E=h`$, all $`Y_i=D_j=h/2`$. Every phase has distance at least $`h/2`$ from zero.

10. **Step 10 [2,3].** In order $`X_0,\ldots,X_{m-1},E,D_0,\ldots,D_{L-1}`$, then independent $`A_L`$ if present, assign $`c`$ successive powers of $`H=128qRL`$ starting at 1. For our forms $`f`$, the values $`n_f=f(c)`$ are distinct positive integers. Indeed the $`X_i`$ precede the $`E-X_i`$, then $`E`$, then successive $`D_j,C_j`$. Each $`A_j`$ for $`j<L`$ exceeds $`C_{L-1}`$ since $`A_{L-1}=A_L+D_{L-1}+W'_{L-1}`$, and these prefixes strictly decrease. An independent $`A_L`$ would lie between $`C_{L-1}`$ and $`A_{L-1}`$. Assign a second vector $`b_*`$ by $`X_i=1`$, $`E=0`$, each $`D_j=W_j`$ and $`A_L=1`$. Thus $`\beta_f=f(b_*)`$ equals $`\pm1`$ except $`\beta_E=0`$, as all $`A_j=1`$.

11. **Step 11 [3,10].** With $`d`$ independent variables choose $`g\ge H^d`$ divisible by $`2qM n_E`$ and all $`|n_f\beta_w-n_w\beta_f|`$ for distinct $`f,w\ne E`$. These determinants never vanish. Specialize at $`gc+b_*`$. The speeds $`v_f=g n_f+\beta_f`$ have the required residues and are positive distinct. A common divisor of two odd speeds divides $`n_fv_w-n_wv_f`$, hence divides $`g`$ and is 1. Every prime of $`v_E`$ divides $`g`$, so it too is coprime to all other speeds. Step 3 now excludes the full sign at threshold. Small positive times do realize all plus strictly before imposing clearance.

12. **Step 12 [4–11].** For target independent phases $`z_i`$ in our units choose $`t\in[0,1)`$ with successive base-$`H`$ digits $`\lfloor H\{z_i/q\}\rfloor`$, then zeros. Thus $`\|c_i t-z_i/q\|\le1/H`$. Every form has coefficient norm at most $`1+3L`$ in $`\ell_1`$, since each increment has norm at most 3. Therefore

```math
\|v_f t/g-f(z)/q\|\le(1+3L)/H+1/g<1/(qR).
```

This is less than the strict margins needed for every deletion and for the unsigned clearance $`1/5`$. The replay checks all 31,861 deletion targets for $`46\le k\le256`$, and 396 lifted deletions for $`46\le k\le53`$ with the offset bounded uniformly over permissible $`g`$.
