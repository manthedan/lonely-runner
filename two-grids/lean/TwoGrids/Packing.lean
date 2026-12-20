module

public import TwoGrids.Arcs
public import TwoGrids.Pairs
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

/-! Pack equal-length intervals in one period. The only measure facts
needed are interval length, finite additivity and monotonicity. -/
@[expose] public section

open Finset MeasureTheory
namespace TwoGrids.Mass

noncomputable section

/-- Times in one period meeting the improved bound on the union. -/
def event (e : ℝ) (N a b m n : ℕ) : Set ℝ :=
  {x ∈ Set.Icc (0 : ℝ) 1 | ∀ v ∈ grid a m ∪ grid b n,
    (1+e/4)/N ≤ distToInt (v*x)}

variable {N L a b g m n : ℕ} {e : ℝ}

theorem pack {α : Type} (S : Finset α) (F : α → Finset ℕ) (Z : α → ℕ → ℝ)
    {U : Set ℝ} {c : ℝ} (hc : ∀ z ∈ S, c ≤ (#(F z) : ℝ))
    (hL : 0 < length e N L)
    (inside : ∀ z ∈ S, ∀ i ∈ F z, arc e N L (Z z i) ⊆ U)
    (uniq : ∀ z ∈ S, ∀ i ∈ F z, ∀ w ∈ S, ∀ j ∈ F w, ∀ x ∈ arc e N L (Z z i),
      x ∈ arc e N L (Z w j) → z = w ∧ i = j) :
    ENNReal.ofReal ((#S : ℝ)*c*length e N L) ≤ volume U := by
  classical
  let P := S.sigma F
  let I := fun p : Σ _z : α, ℕ => arc e N L (Z p.1 p.2)
  have disj : (P : Set (Σ _z : α, ℕ)).PairwiseDisjoint I := by
    rintro ⟨z,i⟩ hp ⟨w,j⟩ hq ne
    apply Set.disjoint_left.mpr
    intro x hx hx'
    obtain ⟨hz,hi⟩ := mem_sigma.mp hp
    obtain ⟨hw,hj⟩ := mem_sigma.mp hq
    obtain ⟨rfl,rfl⟩ := uniq z hz i hi w hw j hj x hx hx'
    exact ne rfl
  have sub : (⋃ p ∈ P, I p) ⊆ U := by
    intro x hx
    obtain ⟨p,hp,hx⟩ := Set.mem_iUnion₂.mp hx
    obtain ⟨h,h'⟩ := mem_sigma.mp hp
    exact inside p.1 h p.2 h' hx
  have bound : (#S : ℝ)*c ≤ #P := by
    unfold P
    rw [card_sigma,Nat.cast_sum,← nsmul_eq_mul,← sum_const]
    exact sum_le_sum hc
  have area (p : Σ _z : α, ℕ) : volume (I p) = ENNReal.ofReal (length e N L) := by
    unfold I arc
    rw [Real.volume_Ioc,sub_sub_cancel]
  apply le_trans _ (measure_mono sub)
  rw [measure_biUnion_finset disj (by intros; exact measurableSet_Ioc)]
  simp_rw [area]
  rw [sum_const,nsmul_eq_mul,← ENNReal.ofReal_natCast,
    ← ENNReal.ofReal_mul (by positivity : (0 : ℝ) ≤ #P)]
  exact ENNReal.ofReal_le_ofReal (mul_le_mul_of_nonneg_right bound hL.le)

theorem small_pack (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N) (hg : 0 < g)
    (ha : 0 < a) (hab : a ≤ b) (hm : m ≤ (1-e)*N) (hn' : n ≤ (1-e)*N)
    {Q : Finset ℕ} (hQ : ∀ q ∈ Q, Good e N q ∧ q.Coprime (a*b)) :
    ENNReal.ofReal ((#Q : ℝ)*(g*N/4 : ℝ)*length e N (g*b)) ≤
      volume (event e N (g*a) (g*b) m n) := by
  have hb := ha.trans_le hab
  let F := fun q => {i ∈ Ioc 0 (g*q) | i.Coprime q}
  let Z := fun q i : ℕ => (i : ℝ)/(↑(g*q) : ℝ)
  have both (q : ℕ) (hq : q ∈ Q) (i : ℕ) (hi : i ∈ F q)
      (x : ℝ) (hx : x ∈ arc e N (g*b) (Z q i)) :
      Near e N q (a*i) ((↑(g*a) : ℝ)*x) ∧ Near e N q (b*i) ((↑(g*b) : ℝ)*x) := by
    obtain ⟨h,hc⟩ := hQ q hq
    obtain ⟨qp,qu,_⟩ := h.bounds he hu
    obtain ⟨ca,cb⟩ := Nat.coprime_mul_iff_right.mp hc
    have hci := (mem_filter.mp hi).2
    exact ⟨common_near he hn hg hb hab qp qu ca hci hx,
      common_near he hn hg hb le_rfl qp qu cb hci hx⟩
  apply pack Q F Z _ (length_pos he hn (Nat.mul_pos hg hb))
  · intro q hq i hi x hx
    have h := (hQ q hq).1
    obtain ⟨_,qu,_⟩ := h.bounds he hu
    obtain ⟨il,iu⟩ := mem_Ioc.mp (mem_filter.mp hi).1
    have gu : g*q ≤ g*b*N := by
      rw [mul_assoc]
      exact Nat.mul_le_mul_left _ (qu.trans (by nlinarith))
    refine ⟨inside he hu hn (Nat.mul_pos hg hb) gu il iu hx,?_⟩
    obtain ⟨h₁,h₂⟩ := both q hq i hi x hx
    intro v hv
    exact (mem_union.mp hv).elim (h₁.grid he hu hn h hm v) (h₂.grid he hu hn h hn' v)
  · intro q hq i hi r hr j hj x hx hy
    obtain ⟨qp,qu,_⟩ := (hQ q hq).1.bounds he hu
    have ru := ((hQ r hr).1.bounds he hu).2.1
    obtain ⟨eq,eq'⟩ := (both q hq i hi x hx).1.unique he hu hn qp qu ru (both r hr j hj x hy).1
    exact ⟨eq,Nat.eq_of_mul_eq_mul_left ha eq'⟩
  · intro q hq
    have h := (hQ q hq).1
    obtain ⟨qp,_,ql⟩ := h.bounds he hu
    apply le_trans _ (primitive_count (g := g) qp h.2.2)
    linarith [mul_le_mul_of_nonneg_left ql (Nat.cast_nonneg (α := ℝ) g)]

theorem large_pack (he : 0 < e) (hu : e ≤ 1/2) (hn : 0 < N) (hg : 0 < g)
    (ha : 0 < a) (hab : a ≤ b) (hm : m ≤ (1-e)*N) (hn' : n ≤ (1-e)*N)
    {P : Finset (ℕ × ℕ)} (hP : ∀ z ∈ P, Good e N z.1 ∧ Good e N z.2 ∧
      ((a*z.1).gcd (b*z.2) : ℝ) ≤ e*b/32/8) :
    ENNReal.ofReal ((#P : ℝ)*(g*(e*b/32)/8 : ℝ)*length e N (g*b)) ≤
      volume (event e N (g*a) (g*b) m n) := by
  have hb := ha.trans_le hab
  let F := fun z : ℕ × ℕ => matching a b g z.1 z.2 (e*b/32)
  let Z := fun (z : ℕ × ℕ) (j : ℕ) => (j : ℝ)/(↑(g*b*z.2) : ℝ)
  apply pack P F Z _ (length_pos he hn (Nat.mul_pos hg hb))
  · rintro ⟨q,r⟩ h j hj x hx
    obtain ⟨hq,hr,_⟩ := hP _ h
    obtain ⟨h₁,h₂⟩ := matched_near he hu hn hg hb hab hq hr hj hx
    have ht : j ∈ hits (a*q) (b*r) g (e*b/32) := (mem_filter.mp (mem_filter.mp hj).1).1
    obtain ⟨hj',hl,_⟩ := mem_filter.mp ht
    have jp : 0 < j := by by_contra! h0; simp [show j = 0 by omega] at hl
    have ju : j ≤ g*b*r := by rw [mul_assoc]; exact (mem_range.mp hj').le
    have gu := Nat.mul_le_mul_left (g*b) (hr.bounds he hu).2.1
    refine ⟨inside he hu hn (Nat.mul_pos hg hb) gu jp ju hx,?_⟩
    intro v hv
    exact (mem_union.mp hv).elim (h₁.grid he hu hn hq hm v) (h₂.grid he hu hn hr hn' v)
  · rintro ⟨q,r⟩ hz i hi ⟨q',r'⟩ hw j hj x hx hy
    obtain ⟨hq,hr,_⟩ := hP _ hz
    obtain ⟨hq',hr',_⟩ := hP _ hw
    obtain ⟨l,l'⟩ := matched_near he hu hn hg hb hab hq hr hi hx
    obtain ⟨u,u'⟩ := matched_near he hu hn hg hb hab hq' hr' hj hy
    obtain ⟨qp,qu,_⟩ := hq.bounds he hu
    obtain ⟨rp,ru,_⟩ := hr.bounds he hu
    have eq := (l.unique he hu hn qp qu (hq'.bounds he hu).2.1 u).1
    obtain ⟨er,ej⟩ := l'.unique he hu hn rp ru (hr'.bounds he hu).2.1 u'
    exact ⟨Prod.ext eq er,ej⟩
  · rintro ⟨q,r⟩ hz
    obtain ⟨hq,hr,hh⟩ := hP _ hz
    have rp : 0 < r := (hr.bounds he hu).1
    have ht : e*b/32 < (↑(b*r) : ℝ) := by
      rw [Nat.cast_mul]
      nlinarith [show (1 : ℝ) ≤ r by exact_mod_cast rp,show (0 : ℝ) < b by positivity]
    exact matching_count hb (hq.bounds he hu).1 rp hq.2.2 hr.2.2 (by positivity) ht hh

end
end TwoGrids.Mass
