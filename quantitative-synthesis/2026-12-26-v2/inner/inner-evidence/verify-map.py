from pathlib import Path
import hashlib, json, re, subprocess, argparse

PIN='3344da59991ed94f9ba711217b29c1d760badfa6'
PREFIX='lean/OAI/Combinatorics/Progressions/'
# Relative filenames, exact declaration spellings, and explicitly inspected cited calls.
TABLE=[
('Estimates/RelativePatchAmplification.lean','RelativePatchSliceConclusion',[]),
('Estimates/RelativePatchAmplification.lean','RelativePatchInductionRule',[]),
('Estimates/RelativePatchPositivePowerInduction.lean','PreparedRelativePatchPowerPassage',[]),
('Estimates/RelativePatchPositivePowerInduction.lean','exists_relativePatchFinPositivePower_of_prepared',['exists_lowest_weight_early_late_preparation']),
('Estimates/RelativePatchPositivePowerInduction.lean','exists_lowest_weight_early_late_preparation',[]),
('Estimates/PreparedRelativePositivePassage.lean','exists_preparedRelativePatchPowerPassage',['exists_preparedCanonicalInitializedRelativeSource','degreeGlobalizationAt_of_preparedRelativePositiveSource_canonical','preparedRelativePositiveForecastSource','relativePatchSliceConclusion_of_prepared_source_geometry','preparedRelative_padded_input','preparedRelativeFinalEnvelope_ready_requirements','preparedRelativeFinalExtraction_side_floor']),
('Estimates/PreparedCanonicalInitializedRelativeSource.lean','exists_preparedCanonicalInitializedRelativeSource',['exists_preparedCanonicalInitializedRelativeSource_of_data']),
('Estimates/PreparedCanonicalInitializedRelativeSource.lean','exists_preparedCanonicalInitializedRelativeSource_of_data',['preparedCanonicalInitializedRelativeSourceDataProof']),
('Estimates/PreparedCanonicalInitializedRelativeSource.lean','preparedCanonicalInitializedRelativeSourceDataProof',['preparedCanonicalInitializedRelativeSourceCore']),
('Estimates/PreparedCanonicalInitializedRelativeSource.lean','preparedCanonicalInitializedRelativeSourceCore',['exists_preparedFiniteNestedInitializedRelativeSource_fullScalars']),
('Estimates/PreparedCanonicalInitializedRelativeSourceConclusion.lean','exists_preparedFiniteNestedInitializedRelativeSource_fullScalars',['relativePatchSourceTest_fin_productive_data_of_box','exists_preparedFiniteNestedForwardCompleteFixedCenterSource_fullScalars','exists_normalizedProblem_of_preparedReady_relative_induction']),
('Estimates/PreparedCanonicalInitializedRelativeSourceConclusion.lean','exists_preparedFiniteNestedForwardCompleteFixedCenterSource_fullScalars',['exists_preparedFiniteNestedForwardCanonicalFixedCenterSource','exists_preparedFiniteNestedDegreeSourceProfile_of_exponent_fullScalars']),
('Estimates/RelativePatchSourceTestFinBounds.lean','relativePatchSourceTest_fin_productive_data_of_box',[]),
('Estimates/PreparedFiniteNestedForwardCanonicalFixedCenterSource.lean','exists_preparedFiniteNestedForwardCanonicalFixedCenterSource',['exists_preparedFiniteNestedForwardProductiveFixedCenterSource']),
('Estimates/PreparedFiniteNestedForwardCanonicalFixedCenterSource.lean','exists_preparedFiniteNestedForwardProductiveFixedCenterSource',['exists_preparedFiniteScheduleProductiveFixedCenterSource']),
('Estimates/PreparedFiniteNestedForwardCanonicalFixedCenterSource.lean','exists_preparedFiniteScheduleProductiveFixedCenterSource',['exists_preparedFiniteScheduleFixedCenterSource','preparedCenteredProductiveGoodCenter_with_ready']),
('Estimates/PreparedScalarFiniteScheduleCandidateDetection.lean','exists_preparedFiniteScheduleFixedCenterSource',['preparedFiniteScheduleLocalCandidateDetection','prepared_conditional_excess']),
('Estimates/PreparedScalarFiniteScheduleCandidateDetection.lean','preparedFiniteScheduleLocalCandidateDetection',['preparedModularGeneralConditionalDetectionFreeTrimSharedWidth_of_direct','exists_allocatedExternalCandidateSamplerFamily_nativeDetection','Subsingleton.elim']),
('Geometry/PreparedFullChartNativeDetection.lean','SampledSliceNativeDetection',[]),
('Estimates/AllocatedZeroLayerFixedCenterExcess.lean','NativeDetection',[]),
('Sampling/AllocatedExternalCandidateSamplerFamily.lean','AllocatedExternalCandidateSamplerFamily',[]),
('Probability/PreparedFullChartConditionalNativeDetectionSharedWidth.lean','preparedModularGeneralConditionalDetectionFreeTrimSharedWidth_of_direct',['exists_subtractive_constant_center','allocatedOriginalPathLaw_subtractConstant_eq_centered','shiftConstant']),
('Estimates/PreparedFiniteScheduleCandidateDetection.lean','preparedFiniteScheduleGeometryDirectSource',['preparedUniformDegreeDirectSource_of_geometry']),
('Polynomial/PreparedUniformDegreeDirectMasterBudget.lean','preparedUniformDegreeDirectSource_of_geometry',['preparedModularGeneralDirectDetectionFreeTrimSharedWidthInterface_of_geometry']),
('Estimates/PreparedReadyPaddedRelativeInitialization.lean','exists_normalizedProblem_of_preparedReady_relative_induction',['exists_normalizedProblem_of_productive_padded_relative_induction']),
('Estimates/AllocatedProductivePaddedRelativeInitialization.lean','exists_normalizedProblem_of_productive_padded_relative_induction',[]),
('Estimates/PreparedRelativePositiveNativeRuleCanonical.lean','degreeGlobalizationAt_of_preparedRelativePositiveSource_canonical',['exists_degreeGlobalizationAt_of_complete_nested_source_data']),
('Estimates/PreparedRelativePositiveNativeRuleCanonical.lean','exists_degreeGlobalizationAt_of_complete_nested_source_data',[]),
('Polynomial/AllocatedZeroLayerDegreeScalarConclusion.lean','DegreeGlobalizationAt',[]),
('Polynomial/AllocatedZeroLayerDegreeScalarConclusion.lean','degreeGlobalizationAt_zero',['conclusion_stepZero']),
('Sampling/PreparedRelativePositiveForecastSource.lean','preparedRelativePositiveForecastSource',['preparedRelativePositiveTerminalDetection','fixedCenter_forecast_source_bounds']),
('Estimates/PreparedScalarNestedPowerDetection.lean','preparedRelativePositiveTerminalDetection',[]),
('Estimates/PreparedSourceGeometryNormalizedPatchConclusion.lean','relativePatchSliceConclusion_of_prepared_source_geometry',['relativePatchSliceConclusion_of_normalized_ready']),
('Estimates/PreparedSourceGeometryNormalizedPatchConclusion.lean','relativePatchSliceConclusion_of_normalized_ready',['exists_allocatedRetainedActualForecastFactory','relativePatchSliceConclusion_of_normalized_prepared_degreeRule','relative_actual_rank_reconstruction_le']),
('Estimates/PreparedSourceGeometryNormalizedPatchConclusion.lean','relativePatchSliceConclusion_of_normalized_prepared_degreeRule',['normalizedShearDegreeConclusion','relativePatchSliceConclusion_of_actual_prepared_candidate']),
('Estimates/PreparedSourceGeometryNormalizedPatchConclusion.lean','relativePatchSliceConclusion_of_actual_prepared_candidate',['exists_actual_shear_buffered_forecast_score','relativePatchSliceConclusion_of_prepared_shear_score']),
('Sampling/AllocatedRetainedActualForecastFactory.lean','exists_allocatedRetainedActualForecastFactory',[]),
('Estimates/PreparedActualShearPatchEndpoint.lean','relativePatchSliceConclusion_of_prepared_shear_score',['relativePatchSliceConclusion_of_prepared_determining_score']),
('Estimates/PreparedActualShearPatchEndpoint.lean','relativePatchSliceConclusion_of_prepared_determining_score',['determiningRecoveryData','relativePatchSliceConclusion_of_numerical_retained_forecast_score']),
('Linear/RelativeActualRankBudget.lean','relative_actual_rank_reconstruction_le',[]),
]
def main():
 p=argparse.ArgumentParser();p.add_argument('git_checkout',type=Path);p.add_argument('replay_tree',type=Path)
 a=p.parse_args()
 files={};records=[];edges=0
 for rel,name,refs in TABLE:
  obj=PIN+':'+PREFIX+rel
  if rel not in files:
   raw=subprocess.check_output(['git','-C',str(a.git_checkout),'show',obj])
   actual=(a.replay_tree/rel).read_bytes()
   assert actual==raw,f'Pinned source mismatch {rel}'
   files[rel]=dict(blob=subprocess.check_output(['git','-C',str(a.git_checkout),'rev-parse',obj],text=True).strip(),sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
  source=(a.replay_tree/rel).read_text(encoding='utf-8')
  decls=list(re.finditer(r'(?m)^(?:noncomputable )?(?:theorem|lemma|def|structure|abbrev) (\S+)',source))
  hits=[m for m in decls if m.group(1)==name]
  assert len(hits)==1,(rel,name)
  d=hits[0]; idx=decls.index(d)
  end=decls[idx+1].start() if idx+1<len(decls) else len(source)
  body=source[d.start():end]
  loc=source[:d.start()].count('\n')+1
  locations={}
  for ref in refs:
   m=re.search(r'(?<![\w])'+re.escape(ref)+r'(?![\w])',body)
   assert m,(name,ref)
   locations[ref]=loc+body[:m.start()].count('\n');edges+=1
  records.append(dict(path=rel,declaration=name,line=loc,named_calls=locations,url='https://github.com/openai/math/blob/'+PIN+'/'+PREFIX+rel+'#L'+str(loc)))
 out=dict(pin=PIN,files=files,declarations=records,named_calls=edges,note='Exact source byte match and lexical call locators, NOT elaborated proof-term dependency graph or kernel validation.')
 (Path(__file__).parent/'source-map.json').write_text(json.dumps(out,indent=2)+'\n','utf-8')
 print(len(files),len(records),edges)
if __name__=='__main__':main()
