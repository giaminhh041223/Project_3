"""Markdown report renderer."""
from __future__ import annotations

from .model import Bundle
from .rules import INC, INS, NC, PASS


def _focus(assessment: dict) -> str:
    focus = assessment.get("focus", {})
    if focus.get("claimId"):
        return focus["claimId"]
    return f"{focus.get('leftClaim', '')} ↔ {focus.get('rightClaim', '')}"


def render_markdown(bundle: Bundle, result: dict) -> str:
    lines: list[str] = []
    lines.append(f"# Validation report — {bundle.bundle_id}")
    lines.append("")
    lines.append(f"- Profile: `{result['profile']}`")
    lines.append(f"- Bundle: `{bundle.bundle_id}`")
    lines.append(f"- Manifest profile: `{bundle.manifest.get('profileVersion')}`")
    lines.append("")
    lines.append("## Flags")
    lines.append("")
    for key, value in result["flags"].items():
        lines.append(f"- `{key}`: `{value}`")
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    lines.append("| Status | Count |")
    lines.append("|---|---:|")
    for status in (PASS, INC, INS, NC):
        lines.append(f"| `{status}` | {result['counts'].get(status, 0)} |")
    lines.append("")
    lines.append("## Coverage")
    lines.append("")
    lines.append("| Rule | Selected | Evaluated | Not applicable | Not selected |")
    lines.append("|---|---:|---:|---:|---:|")
    for rule, item in result["coverage"].items():
        lines.append(
            f"| {rule} | {item['selected']} | {item['evaluated']} | "
            f"{item['notApplicable']} | {item['notSelected']} |"
        )
    lines.append("")
    lines.append("## Assessments")
    lines.append("")
    lines.append("| Rule | Focus | Status | Checks / missing | Explanation |")
    lines.append("|---|---|---|---|---|")
    for assessment in result["assessments"]:
        checks = "; ".join(
            f"{c.get('axis')}:{c.get('result')}" for c in assessment.get("checks", [])
        )
        missing = "; ".join(assessment.get("missing", []))
        detail = checks + (f"; missing={missing}" if missing else "")
        explanation = assessment.get("explanation", "").replace("|", "\\|")
        lines.append(
            f"| {assessment['ruleId']} | `{_focus(assessment)}` | "
            f"`{assessment['status']}` | {detail.replace('|', '\\|')} | {explanation} |"
        )
    lines.append("")
    lines.append("## Scope")
    lines.append("")
    lines.append(
        "Kết quả chỉ có hiệu lực trong phạm vi profile/rule/evidence của bundle này; "
        "không chứng nhận an toàn, hiệu năng hoặc chất lượng pin."
    )
    return "\n".join(lines) + "\n"
