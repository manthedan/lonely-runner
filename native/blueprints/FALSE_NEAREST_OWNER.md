# [FALSE_NEAREST_OWNER](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses EX_NEAREST_TIE].** Take $`V=(1,3,4,5,9)`$, $`R=\sqrt{50034}`$ and
   $`w=(694-3R,3R-564,360,320,360)`$. Then $`223<R<224`$, so $`p=w/1170`$ is a strictly positive probability vector. Define $`E_p(t)=\sum_i p_i\|v_i t-1/2\|^2/v_i^2`$.
2. **Step 2 [uses 1].** By reflection it suffices to take $`0\le t\le1/2`$. The successive breakpoints in $`360t`$ are $`0,40,72,80,90,120,144,160,180`$. On a closed cell with left endpoint $`l`$ let $`c_i=(2\lfloor v_i l/360\rfloor+1)180/v_i`$. Then

```math
(1170\cdot360)^2 E_p(t)
  =(1170\cdot360t-w\cdot c)^2+
  1170\sum_i w_i c_i^2-(w\cdot c)^2.
```

   The constant after the square is $`590490000`$ on cells $`2,6,7,8`$ in order from one, and strictly larger elsewhere. On these four cells the square vanishes in the interior at times
   $`(390-R)/1170,436/1170,500/1170,540/1170`$ respectively. The minimum is $`9/2704`$.
3. **Step 3 [uses 2].** The corresponding nearest speed sets are $`\{1\},\{3\},\{5\},\{4,9\}`$ with distances $`(390-R)/1170,138/1170,160/1170,180/1170`$, all strictly below $`1/6`$. This exhausts the support even when each speed is required to be nearest at its witnessing minimizer. The unrestricted time $`1/6`$ gives clearance $`1/6`$.
4. **Step 4 [checks].** [The oracle](../oracle.py) function `verify_nearest_owner` checks all eight quadratic lower bounds, attaining times and nearest speed sets. It reduces $`R^2`$ exactly and certifies every strict sign of an affine expression by checking both integers $`223,224`$.
