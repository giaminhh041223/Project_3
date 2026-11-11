import path from 'node:path';
import { pathToFileURL } from 'node:url';
const skill='C:/Users/ADMIN/.codex/plugins/cache/openai-primary-runtime/presentations/26.1025.11240/skills/presentations';
const root='D:/Project_3/bao_cao/BTO_BattINFO_2026-10-28';
const {finalizePresentation}=await import(pathToFileURL(skill+'/container_tools/artifact_tool_utils.mjs').href);
const result=await finalizePresentation({
  workspaceDir:root,
  candidatePath:root+'/powerpoint/build/professional_candidate.pptx',
  finalPath:root+'/output/BTO_BattINFO_BAO_CAO_20_PHUT_PRO.pptx',
  explicitTotalSlideCount:25,
  pythonExecutable:'C:/Users/ADMIN/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
  integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',
  layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',
  layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit','--require-native-table-slide','6','--require-native-table-slide','8','--require-native-table-slide','14','--require-native-table-slide','15','--require-native-table-slide','17'],
  requiredNativeTableOwnerSlides:[6,8,14,15,17],
  fontPolicy:{basis:'design',families:['Segoe UI']},
  verifyArtifactToolImport:true,
  receiptPath:root+'/powerpoint/qa/professional.validation.json',
});
console.log(JSON.stringify(result,null,2));
