module

public import CoprimeOdd.WaveAwayRows
public import CoprimeOdd.WaveAwayKneser

/-! The holes in three disjoint translates control two distinct
approximate periods on the exceptional fiber. -/

@[expose] public section
namespace CoprimeOdd.Away
open Finset
open scoped Pointwise

variable {G H : Type} [AddCommGroup G] [DecidableEq G] [AddCommGroup H]
  [DecidableEq H] {B T : Finset G} {x y : G}

def miss (B : Finset G) (v : G) := B.filter fun b => b+v ∉ B

def loss (B : Finset G) (f : G →+ H) (v : G) := (miss B v).filter fun b => f b = 0

lemma pack (hx : x ∉ B-B) (hy : y ∉ B-B) (hz : x+y ∉ B-B) :
    #(B ∪ (B+{x}) ∪ (B+{x+y})) = 3 * #B := by
  have h (a : G) (ha : a ∉ B-B) : Disjoint B (B + {a}) := by
    refine disjoint_left.mpr fun t ht hh => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp hh
    exact ha (mem_sub.mpr ⟨_,ht,u,hu,by rw [mem_singleton.mp hv,add_sub_cancel_left]⟩)
  have hd : Disjoint (B + {x}) (B + {x+y}) := by
    refine disjoint_left.mpr fun t ht hh => ?_
    obtain ⟨u,hu,v,hv,rfl⟩ := mem_add.mp ht
    obtain ⟨s,hs,r,hr,he⟩ := mem_add.mp hh
    rw [mem_singleton.mp hv,mem_singleton.mp hr,add_comm x y,← add_assoc] at he
    exact hy (mem_sub.mpr ⟨u,hu,s,hs,by rw [← add_right_cancel he,add_sub_cancel_left]⟩)
  rw [card_union_of_disjoint (disjoint_union_left.mpr ⟨h _ hz,hd⟩),
    card_union_of_disjoint (h _ hx),card_add_singleton,card_add_singleton]
  omega

private lemma shift_pair (f : G →+ H)
    (ht : ∀ z ∈ B, z ∈ T ∧ z+x ∈ T ∧ z+(x+y) ∈ T ∧ z+y ∈ T ∧ z+(-y) ∈ T)
    (hx : x ∉ B-B) (hy : y ∉ B-B) (hz : x+y ∉ B-B)
    (hne : f y ≠ f (-y)) :
    3 * #B + #(loss B f (y-x)) + #(loss B f (-y-(x+y))) ≤ #T ∧
    3 * #B + #(miss B (y-x)) ≤ #T ∧
    3 * #B + #(miss B (-y-(x+y))) ≤ #T := by
  let D := B ∪ (B+{x}) ∪ (B+{x+y})
  have hD : D ⊆ T := by
    intro t ht'
    rcases mem_union.mp ht' with h|h
    · rcases mem_union.mp h with h|h
      · exact (ht _ h).1
      obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp h
      rw [mem_singleton.mp hb]
      exact (ht _ ha).2.1
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp h
    rw [mem_singleton.mp hb]
    exact (ht _ ha).2.2.1
  have h₁ : miss B (y-x) + {y} ⊆ T \ D := by
    intro t h
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp h
    rw [mem_singleton.mp hb]
    obtain ⟨ha,he⟩ := mem_filter.mp ha
    refine mem_sdiff.mpr ⟨(ht _ ha).2.2.2.1,fun hm => ?_⟩
    rcases mem_union.mp hm with h|h
    · rcases mem_union.mp h with h|h
      · exact hy (mem_sub.mpr ⟨_,h,a,ha,by abel⟩)
      obtain ⟨c,hc,d,hd,heq⟩ := mem_add.mp h
      rw [mem_singleton.mp hd] at heq
      exact he ((show c = a+(y-x) by rw [← add_sub_assoc,← heq,add_sub_cancel_right]) ▸ hc)
    obtain ⟨c,hc,d,hd,heq⟩ := mem_add.mp h
    rw [mem_singleton.mp hd,← add_assoc] at heq
    exact hx (mem_sub.mpr ⟨_,ha,c,hc,by rw [← add_right_cancel heq]; abel⟩)
  have h₂ : miss B (-y-(x+y)) + {-y} ⊆ T \ D := by
    intro t h
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp h
    rw [mem_singleton.mp hb]
    obtain ⟨ha,he⟩ := mem_filter.mp ha
    refine mem_sdiff.mpr ⟨(ht _ ha).2.2.2.2,fun hm => ?_⟩
    rcases mem_union.mp hm with h|h
    · rcases mem_union.mp h with h|h
      · exact hy (mem_sub.mpr ⟨a,ha,_,h,by abel⟩)
      obtain ⟨c,hc,d,hd,heq⟩ := mem_add.mp h
      rw [mem_singleton.mp hd] at heq
      exact hz (mem_sub.mpr ⟨a,ha,c,hc,by
        rw [show a = c+x+y by rw [heq]; abel]; abel⟩)
    obtain ⟨c,hc,d,hd,heq⟩ := mem_add.mp h
    rw [mem_singleton.mp hd] at heq
    exact he ((show c = a+(-y-(x+y)) by rw [← add_sub_assoc,← heq,add_sub_cancel_right]) ▸ hc)
  have hdis : Disjoint (loss B f (y-x) + {y}) (loss B f (-y-(x+y)) + {-y}) := by
    refine disjoint_left.mpr fun u hu hv => ?_
    obtain ⟨a,ha,b,hb,rfl⟩ := mem_add.mp hu
    obtain ⟨c,hc,d,hd,heq⟩ := mem_add.mp hv
    apply hne
    simpa [mem_singleton.mp hb,mem_singleton.mp hd,(mem_filter.mp ha).2,
      (mem_filter.mp hc).2] using congrArg f heq.symm
  have h₃ := card_le_card (union_subset
    ((add_subset_add (show loss B f (y-x) ⊆ miss B (y-x) from filter_subset ..) (Subset.refl _)).trans h₁)
    ((add_subset_add (show loss B f (-y-(x+y)) ⊆ miss B (-y-(x+y)) from filter_subset ..) (Subset.refl _)).trans h₂))
  have h₄ := card_le_card h₁
  have h₅ := card_le_card h₂
  have h₆ := card_sdiff_add_card_eq_card hD
  have h₇ : #D = 3 * #B := pack hx hy hz
  rw [card_union_of_disjoint hdis,card_add_singleton,card_add_singleton] at h₃
  rw [card_add_singleton] at h₄ h₅
  omega

lemma find_shift (f : G →+ H)
    (h₂ : ∀ a : H, a ≠ 0 → a ≠ -a) (h₃ : ∀ a : H, a ≠ 0 → a+a+a ≠ 0)
    (ht : ∀ z ∈ B, z ∈ T)
    (hT : ∀ z ∈ T, ∀ a, (a = x ∨ a = y ∨ a = x+y ∨ a = -x ∨ a = -y ∨ a = -(x+y)) → z+a ∈ T)
    (hx : x ∉ B-B) (hy : y ∉ B-B) (hz : x+y ∉ B-B)
    (fx : f x ≠ 0) (fy : f y ≠ 0) (fz : f (x+y) ≠ 0) :
    ∃ v : G, f v ≠ 0 ∧ 3 * #B + 2 * #(loss B f v) ≤ #T ∧ 3 * #B + #(miss B v) ≤ #T := by
  have hn (a : G) (ha : a ∉ B-B) : -a ∉ B-B := by
    intro hm
    obtain ⟨s,hs,t,ht',he⟩ := mem_sub.mp hm
    exact ha (mem_sub.mpr ⟨t,ht',s,hs,by rw [← neg_sub,he,neg_neg]⟩)
  have use_pair (a b : G) (ha : a ∉ B-B) (hb : b ∉ B-B) (hab : a+b ∉ B-B)
      (h₁ : ∀ z ∈ B, z ∈ T ∧ z+a ∈ T ∧ z+(a+b) ∈ T ∧ z+b ∈ T ∧ z+(-b) ∈ T)
      (hb' : f b ≠ 0) (h₄ : f (b-a) ≠ 0) (h₅ : f (-b-(a+b)) ≠ 0) :
      ∃ v : G, f v ≠ 0 ∧ 3 * #B + 2 * #(loss B f v) ≤ #T ∧ 3 * #B + #(miss B v) ≤ #T := by
    obtain ⟨h,h',h''⟩ := shift_pair f h₁ ha hb hab (by rw [map_neg]; exact h₂ _ hb')
    rcases le_total #(loss B f (b-a)) #(loss B f (-b-(a+b))) with hh|hh
    · exact ⟨_,h₄,by omega,h'⟩
    · exact ⟨_,h₅,by omega,h''⟩
  by_cases he : f x = f y
  · have heq : x + -(x+y) = -y := by abel
    apply use_pair x (-(x+y)) hx (hn _ hz) (by rw [heq]; exact hn _ hy) _
      (by rw [map_neg]; exact neg_ne_zero.mpr fz)
    · rw [map_sub,map_neg,map_add,he]
      intro e
      apply h₃ _ fy
      calc
        _ = -(-(f y+f y)-f y) := by abel
        _ = 0 := by rw [e,neg_zero]
    · rw [heq,map_sub,map_neg,map_neg,neg_neg,map_add,he]
      intro e
      apply h₃ _ fy
      rwa [map_neg,sub_neg_eq_add] at e
    · intro t ht'
      rw [heq,neg_neg]
      exact ⟨ht _ ht',hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto),
        hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto)⟩
  by_cases he' : f (-y-(x+y)) = 0
  · apply use_pair y x hy hx (by rw [add_comm]; exact hz) _ fx
    · rw [map_sub]
      exact sub_ne_zero.mpr he
    · rw [map_sub,map_neg,map_add] at he' ⊢
      intro e
      apply h₃ _ fy
      calc
        _ = (-f x - (f y+f x)) - (-f y - (f x+f y)) - (-f y - (f x+f y)) := by abel
        _ = 0 := by rw [e,he',sub_self,sub_zero]
    · intro t ht'
      rw [add_comm y x]
      exact ⟨ht _ ht',hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto),
        hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto)⟩
  apply use_pair x y hx hy hz _ fy (by rw [map_sub]; exact sub_ne_zero.mpr (Ne.symm he)) he'
  intro t ht'
  exact ⟨ht _ ht',hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto),
    hT _ (ht _ ht') _ (by tauto),hT _ (ht _ ht') _ (by tauto)⟩

end CoprimeOdd.Away
