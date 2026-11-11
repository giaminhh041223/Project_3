import fitz
import json
import os
import sys

def build_translated_pdf():
    pdf_in = "d:/Project_3/Battery testing ontology.pdf"
    pdf_out = "d:/Project_3/Battery testing ontology (Vietnamese).pdf"
    trans_dir = "d:/Project_3/research/translation/translated_pages"
    preview_dir = "d:/Project_3/bao_cao/translation/preview_pages"
    os.makedirs(preview_dir, exist_ok=True)

    font_regular = "C:/Windows/Fonts/times.ttf"
    font_bold = "C:/Windows/Fonts/timesbd.ttf"
    font_italic = "C:/Windows/Fonts/timesi.ttf"

    doc = fitz.open(pdf_in)
    print(f"Loaded original PDF: {len(doc)} pages.")

    total_blocks_translated = 0

    for page_idx in range(len(doc)):
        page = doc[page_idx]
        page_num = page_idx + 1
        json_file = os.path.join(trans_dir, f"page_{page_num:02d}_trans.json")

        if not os.path.exists(json_file):
            print(f"[Warning] Translation file missing for page {page_num}: {json_file}")
            continue

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        blocks = data.get("blocks", [])

        # Phase 1: Collect blocks to redact
        redact_items = []
        for b in blocks:
            if b.get("skip", False):
                continue
            orig = b.get("orig_text", "").strip()
            vi = b.get("vi_text", "").strip()
            if not vi or vi == orig:
                # If no translation or identical and looks like citation/header, check skip
                if not vi:
                    continue
            rect = fitz.Rect(b["bbox"])
            redact_items.append((b, rect, vi))

        # Apply redactions
        for b, rect, vi in redact_items:
            page.add_redact_annot(rect, fill=(1, 1, 1))
        page.apply_redactions()

        # Phase 2: Insert translated text
        for b, rect, vi in redact_items:
            total_blocks_translated += 1
            # Sanitize text
            vi_clean = vi.replace("\u2217", "*").replace("∗", "*").replace("–", "-")
            
            is_heading = b.get("is_heading", False)
            is_caption = b.get("is_caption", False)
            bno = b.get("block_no", -1)

            # Determine font and size
            if page_num == 1 and bno == 3:
                fontfile = font_bold
                init_sz = 12.0
                min_sz = 9.0
            elif is_heading:
                fontfile = font_bold
                init_sz = 9.5
                min_sz = 7.5
            elif is_caption:
                fontfile = font_regular
                init_sz = 8.0
                min_sz = 6.0
            elif "A R T I C L E" in b.get("orig_text", "") or "A B S T R A C T" in b.get("orig_text", "") or "THÔNG TIN BÀI BÁO" in vi or "T Ó M   T Ắ T" in vi:
                fontfile = font_bold
                init_sz = 7.5
                min_sz = 6.0
            else:
                fontfile = font_regular
                init_sz = 8.2
                min_sz = 5.5

            # Fit text into textbox
            size = init_sz
            inserted = False
            cur_rect = fitz.Rect(rect)
            
            # Allow small vertical flex if needed
            while size >= min_sz:
                rc = page.insert_textbox(cur_rect, vi_clean, fontfile=fontfile, fontname="f", fontsize=size, color=(0, 0, 0), align=0)
                if rc >= 0:
                    inserted = True
                    break
                # Undo by redacting again
                page.add_redact_annot(cur_rect, fill=(1, 1, 1))
                page.apply_redactions()
                size -= 0.2

            if not inserted:
                # Slight expand box height by 6pt
                cur_rect.y1 += 6
                page.insert_textbox(cur_rect, vi_clean, fontfile=fontfile, fontname="f", fontsize=min_sz, color=(0, 0, 0), align=0)

        # Save preview image
        pix = page.get_pixmap(dpi=150)
        pix.save(os.path.join(preview_dir, f"page_{page_num:02d}.png"))
        print(f"Page {page_num:02d} processed: {len(redact_items)} blocks inserted.")

    doc.save(pdf_out, deflate=True)
    doc.close()
    print(f"Saved translated PDF to {pdf_out}")
    print(f"Total blocks translated across document: {total_blocks_translated}")

if __name__ == "__main__":
    build_translated_pdf()
