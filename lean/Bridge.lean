import Mathlib.Analysis.PSeries
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Topology.Algebra.InfiniteSum.Real

open Filter Finset
open scoped BigOperators
namespace Family159Independent

noncomputable def reciprocal (A : Set ℕ) (n : ℕ) : ℝ := by
  classical
  exact if n ∈ A then (n : ℝ)⁻¹ else 0

noncomputable def count (A : Set ℕ) (N : ℕ) : ℝ := by
  classical
  exact (((Finset.range N).filter (· ∈ A)).card : ℝ)

theorem reciprocal_nonneg (A : Set ℕ) (n : ℕ) : 0 ≤ reciprocal A n := by
  classical
  unfold reciprocal
  split <;> positivity

theorem block_bound (A : Set ℕ) (j : ℕ) :
    ∑ n ∈ Finset.Ico (2^j) (2^(j+1)), reciprocal A n ≤ count A (2^(j+1)) / (2:ℝ)^j := by
  classical
  calc
    _ ≤ ∑ n ∈ Finset.Ico (2^j) (2^(j+1)), (if n ∈ A then ((2:ℝ)^j)⁻¹ else 0) := by
      apply Finset.sum_le_sum
      intro n hn
      simp only [reciprocal]
      split_ifs with h
      · apply inv_anti₀ (by positivity)
        exact_mod_cast (Finset.mem_Ico.mp hn).1
      · rfl
    _ = (((Finset.Ico (2^j) (2^(j+1))).filter (· ∈ A)).card : ℝ) * ((2:ℝ)^j)⁻¹ := by
      rw [← Finset.sum_filter]
      simp
    _ ≤ _ := by
      rw [count, div_eq_mul_inv]
      gcongr
      intro n hn
      exact Finset.mem_range.mpr (Finset.mem_Ico.mp hn).2

theorem sum_dyadic_bound (A : Set ℕ) (j : ℕ) :
    ∑ n ∈ Finset.range (2^j), reciprocal A n ≤
      ∑ k ∈ Finset.range j, count A (2^(k+1)) / (2:ℝ)^k := by
  induction j with
  | zero => simp [reciprocal]
  | succ j ih =>
    rw [← Finset.sum_range_add_sum_Ico _ (show (2:ℕ)^j ≤ 2^(j+1) by simp [pow_succ])]
    rw [Finset.sum_range_succ]
    exact add_le_add ih (block_bound A j)

theorem summable_of_dyadic_count (A : Set ℕ)
    (h : Summable (fun j : ℕ => count A (2^(j+1)) / (2:ℝ)^j)) :
    Summable (reciprocal A) := by
  refine summable_of_sum_range_le (reciprocal_nonneg A) (c := ∑' j : ℕ, count A (2^(j+1)) / (2:ℝ)^j) ?_
  intro N
  have hp : N ≤ (2:ℕ)^N := (Nat.lt_two_pow_self).le
  calc
    _ ≤ ∑ n ∈ Finset.range (2^N), reciprocal A n :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hp) (fun n _ _ => reciprocal_nonneg A n)
    _ ≤ _ := (sum_dyadic_bound A N).trans (h.sum_le_tsum _ (fun _ _ => by unfold count; positivity))

#print axioms block_bound
#print axioms sum_dyadic_bound
#print axioms summable_of_dyadic_count
end Family159Independent
