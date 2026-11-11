import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const skill = 'C:/Users/ADMIN/.codex/plugins/cache/openai-primary-runtime/presentations/26.1025.11240/skills/presentations';
const root = 'D:/Project_3/bao_cao/BTO_BattINFO_2026-10-28';
const info = JSON.parse(await fs.readFile(root + '/powerpoint/paper_analysis_build.json', 'utf8'));
const { finalizePresentation } = await import(pathToFileURL(skill + '/container_tools/artifact_tool_utils.mjs').href);
const result = await finalizePresentation({
  workspaceDir: root,
  candidatePath: root + '/powerpoint/build/paper_analysis_final_candidate.pptx',
  finalPath: root + '/output/BTO_BattINFO_PHAN_TICH_CHUYEN_SAU_20_PHUT.pptx',
  pythonExecutable: 'C:/Users/ADMIN/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
  integrityValidatorPath: skill + '/container_tools/inspect_presentation_package_integrity.py',
  layoutValidatorPath: skill + '/container_tools/inspect_presentation_layout_geometry.py',
  layoutArgs: ['--expected-slide-size-emu', '12192000,6858000', '--validate-bullet-geometry', '--validate-heading-fit', ...info.tableOwners.flatMap(n => ['--require-native-table-slide', String(n)])],
  requiredNativeTableOwnerSlides: info.tableOwners,
  fontPolicy: { basis: 'design', families: ['Segoe UI'] },
  verifyArtifactToolImport: true,
  receiptPath: root + '/powerpoint/qa/paper_analysis.validation.json',
});
console.log(JSON.stringify(result, null, 2));
