# FALSE_KAKUTANI_OWNER and FALSE_MIN_DROP

[FALSE_KAKUTANI_OWNER](../claims.jsonl) · AI-assisted proof for independent review.

1. For distinct positive integer speeds and simplex weights put
   $`E_p(t)=\sum p_i\|v_it-1/2\|^2/v_i^2`$, $`F=\min E_p`$.
   In each cell between knots $`a/v_i`$, the minimizing candidate is the weighted mean of the centers $`(a_i+1/2)/v_i`$, clipped to the cell. Thus a finite rational computation suffices for rational weights.
2. A common safe speed at all minimizing times for every positive weight system would imply LRC. On failure, map p to the convex hull of coordinate vectors for labels attaining minimum clearance at some minimizer. The graph is closed by compactness. Kakutani gives p supported on labels each attaining clearance below $`1/(n+1)`$ at some minimizer. Discard zero weights, which only increases the required clearance.
3. Let $`F_{-i}`$ delete i without renormalizing. At a global minimum t and any positive $`p_i<1`$, freeze all other centers and optimize again without i. This gives $`(1-p_i)(F-F_{-i})v_i^2/p_i\ge\|v_it-1/2\|^2`$. Thus the proposed deletion bound would give a common safe speed.
4. [EX_OWNER_TIE] At $`V=(1,2,3,4,5)`$, $`4356p=(220,622,1113,1176,1225)`$, Step 1 gives $`4356F=5219/144`$, with minimizing times precisely $`\pm\{131,229,341\}/792`$. Coordinatewise minimum clearances are $`(131,110,105,124,121)/792`$, all below $`1/6`$. The minimum left side in Step 3 is $`(265/792)^2>1/9`$. Both statements fail. Exact replay uses verify_owner.
5. Step 2 suggests restricting to labels actually attaining the minimum clearance among all speeds at a minimizing time. Only labels 1,3,2 do so here. This restriction fails separately by [FALSE_NEAREST_OWNER](FALSE_NEAREST_OWNER.md).
