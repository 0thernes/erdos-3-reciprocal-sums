import Bridge
open Filter Finset
open scoped BigOperators
namespace Family159Independent

theorem eventually_loglog_decay (c eta : ℝ) (hc : 0 < c) (he : 0 < eta) :
    ∀ᶠ j : ℕ in atTop,
      Real.exp (-c * (Real.log (((j:ℝ)+1) * Real.log 2)) ^ (1+eta)) ≤
        (((j:ℝ)+1) * Real.log 2) ^ (-2:ℝ) := by
  let t : ℕ → ℝ := fun j => ((j:ℝ)+1) * Real.log 2
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have ht : Tendsto t atTop atTop :=
    (tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop).atTop_mul_const hl
  have hx : Tendsto (fun j => Real.log (t j)) atTop atTop :=
    Real.tendsto_log_atTop.comp ht
  have hp : Tendsto (fun j => Real.log (t j) ^ eta) atTop atTop :=
    (tendsto_rpow_atTop he).comp hx
  filter_upwards [hx.eventually_ge_atTop 1, hp.eventually_ge_atTop (2/c)] with j h1 h2
  change Real.exp (-c * (Real.log (t j)) ^ (1+eta)) ≤ (t j) ^ (-2:ℝ)
  have htpos : 0 < t j := by dsimp [t]; positivity
  have hxpos : 0 ≤ Real.log (t j) := by linarith
  have hm : 2 ≤ c * Real.log (t j) ^ eta := (div_le_iff₀ hc).mp h2 |>.trans_eq (mul_comm _ _)
  rw [Real.rpow_def_of_pos htpos, Real.rpow_add (show 0 < Real.log (t j) by linarith), Real.rpow_one]
  apply Real.exp_le_exp.mpr
  nlinarith [mul_le_mul_of_nonneg_right hm hxpos]

theorem summable_loglog_density (c eta : ℝ) (hc : 0 < c) (he : 0 < eta) :
    Summable (fun j : ℕ => Real.exp (-c * (Real.log (((j:ℝ)+1) * Real.log 2)) ^ (1+eta))) := by
  have hs : Summable (fun j : ℕ => (((j:ℝ)+1) * Real.log 2) ^ (-2:ℝ)) := by
    have hb := (Real.summable_nat_rpow (p := (-2:ℝ))).2 (by norm_num)
    have hh := (summable_nat_add_iff (f := fun n : ℕ => (n:ℝ)^(-2:ℝ)) 1).2 hb
    convert hh.mul_right ((Real.log 2)^(-2:ℝ)) using 1
    ext j
    rw [Real.mul_rpow (by positivity) (Real.log_nonneg (by norm_num))]
    simp
  obtain ⟨N,hN⟩ := eventually_atTop.mp (eventually_loglog_decay c eta hc he)
  apply (summable_nat_add_iff N).1
  have hs' := (summable_nat_add_iff N).2 hs
  exact hs'.of_nonneg_of_le (fun j => (Real.exp_pos _).le) (fun j => hN _ (by omega))

theorem summable_of_loglog_count (A : Set ℕ) (C c eta : ℝ) (_hC : 0 ≤ C)
    (hc : 0 < c) (he : 0 < eta)
    (h : ∀ᶠ N : ℕ in atTop,
      count A N ≤ C * (N:ℝ) * Real.exp (-c*(Real.log (Real.log (N:ℝ)))^(1+eta))) :
    Summable (reciprocal A) := by
  apply summable_of_dyadic_count
  have hs := (summable_loglog_density c eta hc he).mul_left (2*C)
  obtain ⟨N,hN⟩ := eventually_atTop.mp h
  apply (summable_nat_add_iff N).1
  have hs' := (summable_nat_add_iff N).2 hs
  refine hs'.of_nonneg_of_le (fun j => by unfold count; positivity) (fun j => ?_)
  let k := j+N
  have hh : N ≤ (2:ℕ)^(k+1) := (by omega : N ≤ k+1).trans (Nat.lt_two_pow_self).le
  have hbound := hN _ hh
  rw [Nat.cast_pow, Nat.cast_ofNat, Real.log_pow, Nat.cast_add, Nat.cast_one] at hbound
  change count A (2^(k+1)) / (2:ℝ)^k ≤ 2*C * Real.exp (-c*(Real.log (((k:ℝ)+1)*Real.log 2))^(1+eta))
  apply (div_le_iff₀ (by positivity)).2
  rw [pow_succ] at hbound
  have heq : (2:ℝ) ^ k * (2*C*Real.exp (-c*(Real.log (((k:ℝ)+1)*Real.log 2))^(1+eta))) = C * ((2:ℝ)^k * 2) * Real.exp (-c*(Real.log (((k:ℝ)+1)*Real.log 2))^(1+eta)) := by ring
  rw [mul_comm, heq]
  exact hbound

#print axioms eventually_loglog_decay
#print axioms summable_loglog_density
#print axioms summable_of_loglog_count
end Family159Independent
