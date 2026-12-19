module

public import TwoGroups.Masks

/-! Small closed reductions, checked by the kernel. Each mask records
the omitted residues, with bit zero the least significant. -/
public section
namespace TwoGroups.Mask

set_option maxRecDepth 100000
set_option maxHeartbeats 20000000

theorem example_counts :
    (run 16389 4).length = 500 ∧ (run 16389 4).dedup.length = 46 := by decide +kernel

theorem four_counts :
    (run 273 4).length = 960 ∧ (run 273 4).dedup.length = 83 := by decide +kernel

theorem twelve_counts :
    (run 4353 4).length = 960 ∧ (run 4353 4).dedup.length = 83 := by decide +kernel

end TwoGroups.Mask
