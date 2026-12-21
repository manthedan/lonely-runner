module

public import TwoGrids.Spacing
public import TwoGrids.Primitive

/-! Equal-length half-open intervals ending at lifted rational centers. -/
@[expose] public section

namespace TwoGrids.Mass

noncomputable section

def length (e : ℝ) (N L : ℕ) := e / (8 * L * (N : ℝ)^2)

def arc (e : ℝ) (N L : ℕ) (z : ℝ) : Set ℝ := Set.Ioc (z - length e N L) z

variable {a b g N L M i j q r : ℕ} {e x z : ℝ}

theorem length_pos (he : 0 < e) (hn : 0 < N) (hl : 0 < L) : 0 < length e N L := by
  unfold length
  positivity

theorem inside (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N) (hl : 0 < L)
    (hm : M ≤ L*N) (hi : 0 < i) (him : i ≤ M)
    (hx : x ∈ arc e N L ((i : ℝ)/M)) : x ∈ Set.Icc (0 : ℝ) 1 := by
  have hp : (0 : ℝ) < M := by exact_mod_cast hi.trans_le him
  have h₁ : length e N L ≤ (i : ℝ)/M := by
    have e₁ : (1 : ℝ) ≤ i := by exact_mod_cast hi
    have e₂ : (1 : ℝ) ≤ N := by exact_mod_cast hn
    have e₃ : (M : ℝ) ≤ L * (N : ℝ) := by exact_mod_cast hm
    have h : e ≤ i * (8*(N : ℝ)) := by nlinarith
    unfold length
    rw [div_le_div_iff₀ (by positivity) hp]
    linarith [mul_le_mul h e₃ hp.le (by positivity)]
  exact ⟨(sub_nonneg.mpr h₁).trans hx.1.le,
    hx.2.trans ((div_le_one hp).mpr (by exact_mod_cast him))⟩

theorem arc_near (he : 0 < e) (hn : 0 < N) (hl : 0 < L)
    (ha : a ≤ L) (hq : q ≤ N) (hc : i.Coprime q)
    (hz : |q*(a*z)-i| ≤ e/(8*N)) (hx : x ∈ arc e N L z) :
    Near e N q i (a*x) := by
  have v : |q*(a*(x-z))| ≤ e/(8*N) := by
    have h : |x-z| ≤ length e N L := by
      rw [abs_of_nonpos (sub_nonpos.mpr hx.2)]
      linarith [hx.1]
    rw [← mul_assoc,abs_mul,abs_of_nonneg (by positivity : (0 : ℝ) ≤ q*(a : ℝ))]
    apply le_trans (mul_le_mul (show (q : ℝ)*a ≤ N*(L : ℝ) by exact_mod_cast Nat.mul_le_mul hq ha)
      h (abs_nonneg _) (by positivity))
    unfold length
    apply le_of_eq
    field_simp
  refine ⟨hc,?_⟩
  obtain ⟨u₁,u₂⟩ := abs_le.mp v
  obtain ⟨v₁,v₂⟩ := abs_le.mp hz
  have eq : e/(4*N) = e/(8*N) + e/(8*N) := by ring
  rw [eq,abs_le]
  constructor <;> linarith

theorem common_near (he : 0 < e) (hn : 0 < N) (hg : 0 < g) (hb : 0 < b)
    (hab : a ≤ b) (hq : 0 < q) (qu : q ≤ N) (hc : q.Coprime a) (hi : i.Coprime q)
    (hx : x ∈ arc e N (g*b) ((i : ℝ)/(↑(g*q) : ℝ))) :
    Near e N q (a*i) ((↑(g*a) : ℝ)*x) := by
  apply arc_near he hn (Nat.mul_pos hg hb) (Nat.mul_le_mul_left g hab) qu
    (Nat.coprime_mul_iff_left.mpr ⟨hc.symm,hi⟩) _ hx
  push_cast
  rw [sub_eq_zero.mpr (by field_simp : (q : ℝ)*(g*a*((i : ℝ)/(g*q))) = a*i),abs_zero]
  positivity

theorem offset (hg : 0 < g) (hb : 0 < b) (hr : 0 < r) (a j q : ℕ) :
    (q : ℝ) * ((↑(g*a) : ℝ) * ((j : ℝ)/(↑(g*b*r) : ℝ))) - ↑(j*(a*q)/(b*r)) =
      (↑(j*(a*q) % (b*r)) : ℝ)/(↑(b*r) : ℝ) := by
  have e : (b : ℝ)*r * ↑(j*(a*q)/(b*r)) + ↑(j*(a*q) % (b*r)) = j*((a : ℝ)*q) := by
    exact_mod_cast Nat.div_add_mod (j*(a*q)) (b*r)
  rw [Nat.cast_mul g a,Nat.cast_mul (g*b) r,Nat.cast_mul g b,Nat.cast_mul b r]
  field_simp
  linarith

theorem matched_near (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N) (hg : 0 < g)
    (hb : 0 < b) (hab : a ≤ b) (hq : Good e N q) (hr : Good e N r)
    (hj : j ∈ matching a b g q r (e*b/32))
    (hx : x ∈ arc e N (g*b) ((j : ℝ)/(↑(g*b*r) : ℝ))) :
    Near e N q (j*(a*q)/(b*r)) ((↑(g*a) : ℝ)*x) ∧
    Near e N r j ((↑(g*b) : ℝ)*x) := by
  obtain ⟨hj,hc⟩ := Finset.mem_filter.mp hj
  obtain ⟨hj,hc'⟩ := Finset.mem_filter.mp hj
  obtain ⟨_,_,hu'⟩ := Finset.mem_filter.mp hj
  obtain ⟨rp,ru,rl⟩ := hr.bounds he hu
  have gl := Nat.mul_pos hg hb
  constructor
  · apply arc_near he hn gl (Nat.mul_le_mul_left g hab) (hq.bounds he hu).2.1 hc _ hx
    rw [offset hg hb rp,abs_of_nonneg (by positivity : (0 : ℝ) ≤ ↑(j*(a*q) % (b*r)) / (↑(b*r) : ℝ)),
      div_le_div_iff₀ (by positivity) (by positivity),Nat.cast_mul]
    linarith [mul_le_mul_of_nonneg_right hu' (Nat.cast_nonneg (α := ℝ) N),
      mul_le_mul_of_nonneg_left rl (by positivity : (0 : ℝ) ≤ e*b),
      show (0 : ℝ) ≤ e*b*N by positivity]
  · apply arc_near he hn gl le_rfl ru hc' _ hx
    rw [Nat.cast_mul (g*b) r, sub_eq_zero.mpr (by field_simp : (r : ℝ) *
      ((↑(g*b) : ℝ) * ((j : ℝ)/(↑(g*b)*r))) = j),abs_zero]
    positivity

end
end TwoGrids.Mass
