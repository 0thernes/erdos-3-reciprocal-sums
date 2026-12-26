import LogDecay
open Filter Finset
namespace Family159Independent

def APFree (A : Set ℕ) (k : ℕ) : Prop :=
  ¬ ∃ x d : ℕ, 0 < d ∧ ∀ i : ℕ, i < k → x+i*d ∈ A

theorem APFree.mono {A B : Set ℕ} {k : ℕ} (h : APFree B k) (hAB : A ⊆ B) :
    APFree A k := by
  rintro ⟨x,d,hd,hx⟩
  exact h ⟨x,d,hd,fun i hi => hAB (hx i hi)⟩

theorem reciprocal_of_progression_free_bound
    (A : Set ℕ) (k : ℕ) (hA : APFree A k) (h0 : 0 ∉ A)
    (C c eta : ℝ) (hC : 0 ≤ C) (hc : 0 < c) (he : 0 < eta)
    (density_bound : ∀ᶠ N : ℕ in atTop, ∀ S : Finset ℕ,
      S ⊆ Finset.Icc 1 N → APFree (↑S : Set ℕ) k →
        (S.card:ℝ) ≤ C*(N:ℝ)*Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta))) :
    Summable (reciprocal A) := by
  classical
  apply summable_of_loglog_count A C c eta hC hc he
  filter_upwards [density_bound] with N hN
  let S := (Finset.range N).filter (· ∈ A)
  have hSA : (↑S : Set ℕ) ⊆ A := by
    intro n hn
    exact (Finset.mem_filter.mp hn).2
  have hSN : S ⊆ Finset.Icc 1 N := by
    intro n hn
    have hn' := Finset.mem_filter.mp hn
    apply Finset.mem_Icc.mpr
    constructor
    · have hn0 : n ≠ 0 := by intro heq; exact h0 (heq ▸ hn'.2)
      omega
    · exact (Finset.mem_range.mp hn'.1).le
  exact hN S hSN (hA.mono hSA)

theorem reciprocal_subtype_iff (A : Set ℕ) :
    Summable (reciprocal A) ↔ Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹) := by
  classical
  have heq : reciprocal A = A.indicator (fun n : ℕ => (n:ℝ)⁻¹) := by
    funext n
    by_cases hn : n ∈ A <;> simp [reciprocal, hn]
  rw [heq]
  exact (summable_subtype_iff_indicator (s := A) (f := fun n : ℕ => (n:ℝ)⁻¹)).symm

theorem subtype_reciprocal (A : Set ℕ) (h : Summable (reciprocal A)) :
    Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹) := by
  classical
  convert h.comp_injective Subtype.val_injective using 1
  ext n
  simp [reciprocal, n.property]

theorem contains_progression_of_divergence
    (A : Set ℕ) (k : ℕ) (h0 : 0 ∉ A)
    (C c eta : ℝ) (hC : 0 ≤ C) (hc : 0 < c) (he : 0 < eta)
    (density_bound : ∀ᶠ N : ℕ in atTop, ∀ S : Finset ℕ,
      S ⊆ Finset.Icc 1 N → APFree (↑S : Set ℕ) k →
        (S.card:ℝ) ≤ C*(N:ℝ)*Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta)))
    (hdiv : ¬ Summable (fun n : A => ((n.val:ℕ):ℝ)⁻¹)) :
    ∃ x d : ℕ, 0 < d ∧ ∀ i : ℕ, i < k → x+i*d ∈ A := by
  by_contra hfree
  exact hdiv (subtype_reciprocal A (reciprocal_of_progression_free_bound A k hfree h0 C c eta hC hc he density_bound))

#print axioms reciprocal_subtype_iff
#print axioms subtype_reciprocal
#print axioms contains_progression_of_divergence
#print axioms APFree.mono
#print axioms reciprocal_of_progression_free_bound
end Family159Independent
