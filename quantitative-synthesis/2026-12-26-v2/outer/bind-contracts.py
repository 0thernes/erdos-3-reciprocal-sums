from pathlib import Path
import re,json,hashlib,argparse
ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--graph',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
G=json.loads(a.graph.read_bytes())
sections={
'Model':'HasAP APFree extremalNumber QuantitativeDensityBound QuantitativeDensityTheorem ReciprocalProgressionTheorem',
'Results/Conclusions':'exists_manuscriptRelativePatchPower manuscript_main_theorems manuscriptQuantitativeDensityTheorem manuscriptReciprocalProgressionTheorem',
'Estimates/RelativePatchAmplification':'relativePatchComplexity relativePatchDistinctWeights RelativePatchSliceConclusion RelativePatchAbsoluteRule RelativePatchInductionRule RelativePatchPowerInductionRule RelativePatchPowerInductionRule.amplify LowDensityRelativeAbsoluteRule LowDensityRelativeAbsoluteRule.amplify_power',
'Geometry/RelativePatchFiniteCoordinateReduction':'RelativePatchFinInductionRule RelativePatchFinInductionRule.to_general',
'Estimates/RelativePatchScalarBaseFin':'exists_relativePatch_scalarBase_fin_power',
'Estimates/PreparedRelativePositivePassage':'exists_preparedRelativePatchPowerPassage',
'Estimates/RelativePatchPositivePowerInduction':'exists_initial_relative_absolute_rule PreparedRelativePatchPowerPassage RelativePatchFinPositivePowerRule exists_relativePatchFinPositivePower_of_prepared exists_relativePatchFinPowerInductionRule_of_positive_successors exists_relativePatchPowerInductionRule_of_fin_base_positive_successors',
'Lattices/ProductiveAbsoluteCRTPatches':'exists_absolute_crt_threshold_rule',
'Polynomial/AbsoluteCRTPolynomialPatch':'exists_absolute_crt_patch',
'Estimates/RelativeAmplificationDiscount':'exists_relative_amplification_discount',
'Estimates/AmplificationFinalCostGrowth':'amplificationGain amplificationGain_closed amplificationResource log_amplificationResource_le levelCoefficient gainExponent potentialExponent',
'Probability/LowDensityAmplification':'LowDensityThreshold LowDensityThreshold.mul_of_next LowDensityThreshold.of_next amplificationGain_low_density_parameters eventually_low_density_at_selected_level',
'Dynamics/RelativePatchAmplificationIteration':'LowDensityRelativeAbsoluteRule.iterate',
'Linear/AmplificationSourceRankBudget':'amplificationSourceRankLogConstant log_linear_amplification_rank_source',
'Dynamics/AmplificationSourceResourceBudget':'amplificationSourceLogCoefficient amplificationSource_final_cost_spec',
'Probability/RelativeSourceDensityParameter':'densityParameter densityParameter_drop selected_amplification_log_gain density_le_exp_sub_parameter density_parameter_ge_of_invariant_failure exists_selected_density_drop fixed_density_hasAP fixed_density_terminal APFreeInterval no_interval_invariant_of_descent exp_neg_parameter_eq_half',
'Sampling/ScoredPatchDensityStep':'scored_patch_density_step',
'Dynamics/ResourceControlledPatchReset':'resource_controlled_patch_reset',
'Dynamics/PatchIterationBudget':'subquadratic_patch_iteration_budgets patch_reset_cutoff_of_loglog',
'Linear/SubquadraticRankPayment':'subquadratic_rank_exponents density_invariant_with_general_loss',
'Estimates/UniformRelativePatchSource':'eventually_exp_loglog_rpow_le QuantitativeDensityBound.logarithmic summable_dyadic_of_eventually_logarithmic reciprocalProgressionTheorem_of_quantitativeDensityTheorem eventually_source_exponential_room subquadratic_patch_descent SubquadraticPatchSource quantitative_density_of_patch_source APFreeInterval.patch_of_relative_absolute subquadratic_patch_source_of_relative_family exists_subquadratic_patch_source_of_uniform_relative_lifting quantitative_density_bound_of_uniform_relative_lifting manuscript_targets_of_uniform_relative_lifting',
'Probability/DensityBoundFromInvariant':'quantitativeDensityBound_of_eventually quantitative_density_of_no_invariant',
'Estimates/ZeroBasedExtremalSet':'exists_zero_based_extremalSet',
'Results/Reciprocal':'dyadic_sum_le reciprocal_sum_le_dyadic_tsum summable_reciprocal_of_APFree hasAP_of_not_summable_reciprocal',
'Polynomial/PolynomialPatchDensityIncrement':'polynomial_patch_density_increment',
'Polynomial/PolynomialProductReset':'quantitative_polynomial_patch_reset',
'Dynamics/PatchResetBudget':'exists_patch_reset_budget',
'Dynamics/ConstructLayerResetScales':'LayerResetScales layerResetThreshold layerResetCellScale reset_from density_increment powerLayerResetScales',
'Geometry/UniformCoordinatePartition':'PolynomialCoordinatePartitionBound.mono exists_uniform_coordinate_partition_bound',
'Polynomial/PolynomialCoordinatePartition':'PolynomialCoordinatePartitionBound polynomialCoordinatePartitionBound_zero PolynomialCoordinatePartitionBound.step exists_polynomial_coordinate_partition_bound PolynomialIntervalPowerBound.polynomial_coordinate_reduction PolynomialIntervalPowerBound.simultaneous_monomial_recurrence',
'Polynomial/SchmidtShortDualVector':'PolynomialIntervalPowerBound polynomial_weyl_inverse_power_interval',
'Estimates/PreparedLayerFreezing':'PolynomialCoordinatePartitionBound.freeze_layer',
'Sampling/NormalizedLayerScoreStep':'exists_large_score_cell PolynomialCoordinatePartitionBound.layer_score_step',
'FixedDensity/Conclusions':'hasUniformOrderedPatternRemoval_sourceFull szemeredi',
'FixedDensity/OrderedRemoval':'HasUniformDenseAPCount exists_uniformDenseAPCount_of_orderedRemoval_of_two_le'
}
rows=[]
for rel,names in sections.items():
 m='OAI.Combinatorics.Progressions.'+rel.replace('/','.')
 f=a.source/G['files'][m]['path'][5:]
 b=f.read_bytes();sha=hashlib.sha256(b).hexdigest();assert sha==G['files'][m]['sha256']
 s=b.decode('utf8');loc={}
 for name in names.split():
  match=re.search(r'^(?:noncomputable )?(?:theorem|def|structure|abbrev) '+re.escape(name)+r'\b',s,re.M)
  if not match:raise ValueError((rel,name))
  loc[name]=s.count('\n',0,match.start())+1
 rows.append({'path':G['files'][m]['path'],'git_blob':G['files'][m]['git_blob'],'sha256':sha,'bytes':len(b),'declarations':loc,'imports':G['files'][m]['imports']})
a.output.write_bytes((json.dumps({'commit':G['commit'],'files':rows,'source_count':len(rows),'declaration_anchors':sum(len(r['declarations']) for r in rows),'scope':'Exact source hash and declaration locator audit; no Lean compilation'},indent=2)+'\n').encode())
print(len(rows),sum(len(r['declarations']) for r in rows))
