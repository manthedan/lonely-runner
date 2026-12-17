module

public import OddCubes.Sharp
public import OddCubes.Reduction

/-! The unconditional sharpness result. The two other challenge declarations
are intentionally absent until the hypotheses of `liminf_of_inputs` are proved.
The signature check detects both omissions. -/

public section
namespace OddCubes

theorem sharp (n : ℕ) (hn : 0 < n) (h3 : 3 ∣ n) :
    ∃ A : Finset ℕ, Symmetric n A ∧ 3 * A.card = 2 * n ∧ cubes n A = ∅ :=
  sharp_example n hn h3

end OddCubes
