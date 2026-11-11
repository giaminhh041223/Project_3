import json
import os
import glob

def compile_markdown():
    trans_dir = "d:/Project_3/research/translation/translated_pages"
    md_out = "d:/Project_3/bao_cao/BTO/BAN_DICH_HOAN_CHINH_BATTERY_TESTING_ONTOLOGY.md"
    os.makedirs(os.path.dirname(md_out), exist_ok=True)

    lines = []
    lines.append("# BẢN DỊCH HOÀN CHỈNH BÀI BÁO KHOA HỌC: BATTERY TESTING ONTOLOGY (BTO)")
    lines.append("")
    lines.append("> **Bài báo gốc:** Pierluigi Del Nostro, Gerhard Goldbeck, Ferry Kienberger, Manuel Moertelmaier, Andrea Pozzi, Nawfal Al-Zubaidi-R-Smith, Daniele Toti. *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*. **Computers in Industry**, Volume 164 (2025), 104203. DOI: [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203)")
    lines.append("> **Người dịch & rà soát:** Hệ thống AI Antigravity kết hợp các Subagent dịch thuật học thuật chuyên sâu.")
    lines.append("> **Ghi chú về bản dịch:** Bản dịch tuân thủ nguyên tắc giữ sát nghĩa học thuật, bảo tồn toàn bộ các thuật ngữ chuyên ngành (BTO, EMMO, CHAMEO, BattINFO, BMS, EIS, class, subclass, individual, restriction, SPARQL...), bảo tồn toàn bộ bảng biểu, chú thích hình và tài liệu tham khảo.")
    lines.append("")
    lines.append("---")
    lines.append("")

    for page_num in range(1, 17):
        json_file = os.path.join(trans_dir, f"page_{page_num:02d}_trans.json")
        if not os.path.exists(json_file):
            continue

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        lines.append(f"<!-- ==================== TRANG {page_num} ==================== -->")
        lines.append(f"### [Trang {page_num}]")
        lines.append("")

        for b in data.get("blocks", []):
            if b.get("skip", False):
                continue
            vi_text = b.get("vi_text", "").strip()
            if not vi_text:
                continue

            is_heading = b.get("is_heading", False)
            is_caption = b.get("is_caption", False)

            if is_heading:
                # Format heading
                lines.append(f"#### **{vi_text}**")
                lines.append("")
            elif is_caption:
                lines.append(f"> **{vi_text}**")
                lines.append("")
            else:
                lines.append(vi_text)
                lines.append("")

        lines.append("---")
        lines.append("")

    with open(md_out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Compiled markdown to: {md_out}")

if __name__ == "__main__":
    compile_markdown()
