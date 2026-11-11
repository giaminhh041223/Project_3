import fs from 'node:fs/promises';

export async function buildPaperAnalysis(presentation, root) {
  const content = JSON.parse(await fs.readFile(root + '/powerpoint/paper_analysis_content.json', 'utf8'));
  const inventory = JSON.parse(await fs.readFile(root + '/SOURCE_MANIFEST.json', 'utf8'));
  const assets = Object.fromEntries(inventory.assets.map(a => [a.id, a]));
  const C = { navy: '#102E43', ink: '#17384A', teal: '#007F82', pale: '#EFF6F6', gray: '#587080', white: '#FFFFFF', amber: '#B97324', mist: '#BED4DF' };
  const FONT = content.design.font;
  const tableOwners = [];
  const notes = [];
  const usedAssets = [];
  presentation.slides.keep([]);

  function text(sl, value, x, y, w, h, size = 28, color = C.ink, bold = false, opts = {}) {
    const s = sl.shapes.add({ geometry: 'textbox', name: value.slice(0, 70), position: { left: x, top: y, width: w, height: h }, fill: 'none', line: { fill: 'none', width: 0 } });
    s.text = value;
    s.text.style = { typeface: FONT, fontSize: size, color, bold, alignment: 'left', verticalAlignment: 'middle', insets: 0, autoFit: 'none', wrap: 'square', ...opts };
    return s;
  }
  function image(sl, id, x, y, w, h) {
    const a = assets[id];
    const assetPath = a ? root + '/' + a.asset : root + '/' + id;
    sl.images.add({ path: assetPath, alt: a ? `${id}, PDF p${a.pdf_page}. ${a.caption}` : id, position: { left: x, top: y, width: w, height: h }, fit: 'contain' });
    usedAssets.push({ slide: presentation.slides.items.length, id, path: assetPath, ...(a ? { source: a.source, pdfPage: a.pdf_page, sha256: a.asset_sha256 } : {}) });
  }
  function table(sl, spec, top = 181) {
    const widths = spec.widths;
    const values = spec.values;
    const t = sl.tables.add({ rows: values.length, columns: widths.length, left: 58, top, width: 1164, height: values.length * spec.row_height, columnWidths: widths, values });
    t.borders.assign({ style: 'solid', fill: C.white, width: 0 });
    for (let r = 0; r < values.length; r++) for (let c = 0; c < widths.length; c++) {
      const cell = t.getCell(r, c);
      cell.fill = r === 0 ? C.navy : r % 2 ? C.pale : C.white;
      cell.text.style = { typeface: FONT, fontSize: spec.font_sizes[r === 0 ? 0 : 1], color: r === 0 ? C.white : C.ink, bold: r === 0, alignment: 'left', verticalAlignment: 'middle', insets: 12, wrap: 'square', autoFit: 'none' };
    }
    tableOwners.push(presentation.slides.items.length);
    return t;
  }
  function page(q, dark = false) {
    const sl = presentation.slides.add({ width: 1280, height: 720, background: { fill: dark ? C.navy : C.white } });
    if (!dark) {
      text(sl, q.section, 58, 24, 1130, 25, 15, C.teal, true);
      text(sl, q.title, 58, 66, 1164, 94, 43, C.navy, true);
      text(sl, q.source, 58, 673, 1080, 30, 13, C.gray);
      text(sl, q.id, 1168, 675, 54, 24, 14, C.gray, false, { alignment: 'right' });
    }
    return sl;
  }
  function takeaway(sl, value) {
    if (value) text(sl, value, 58, 616, 1164, 43, 23, C.teal, false);
  }
  function notesFor(sl, q) {
    const timing = q.seconds ? `TUYẾN TRÌNH BÀY 20 PHÚT. Slide ${q.id}. Dự kiến ${q.seconds} giây.` : `PHỤ LỤC ĐỌC SÂU VÀ HỎI ĐÁP. Slide ${q.id}. Ngoài tuyến trình bày 20 phút.`;
    const a = assets[q.asset];
    const sourceText = [q.source, q.asset && a ? `Ảnh nguyên bản ${a.id}, PDF trang ${a.pdf_page}, trang bài ${a.article_page}. ${a.caption}` : '', a?.source === 'BTO' ? 'Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.' : a?.source === 'BattINFO' ? 'Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.' : ''].filter(Boolean).join('\n');
    const n = `${timing}\n\nLỜI THUYẾT MINH\n${q.notes}\n\nNGUỒN VÀ PHẠM VI\n${sourceText}`;
    sl.speakerNotes.text = n;
    notes.push({ slide: Number(q.id), title: q.title, seconds: q.seconds, section: q.section, source: sourceText, notes: q.notes });
  }

  for (const q of content.slides) {
    const dark = ['cover', 'closing'].includes(q.layout);
    const sl = page(q, dark);
    if (q.layout === 'cover') {
      text(sl, q.section, 64, 68, 1130, 35, 18, '#84D6D1', true);
      text(sl, q.title, 64, 180, 1130, 110, 74, C.white, true);
      text(sl, q.subtitle, 68, 325, 1090, 132, 39, C.white);
      text(sl, 'Del Nostro et al. (2025)     Clark et al. (2022)', 68, 531, 1080, 49, 24, C.mist);
      text(sl, '28.10.2026', 68, 648, 460, 28, 19, C.mist);
      text(sl, '20 phút', 1030, 648, 180, 28, 19, C.mist, false, { alignment: 'right' });
    } else if (q.layout === 'columns') {
      for (const [x, c] of [[58, q.left], [670, q.right]]) {
        text(sl, c.label, x, 185, 552, 74, 58, C.teal, true);
        text(sl, c.heading, x, 277, 552, 57, 31, C.navy, true);
        text(sl, c.body, x, 357, 552, 103, 29);
        text(sl, c.detail, x, 505, 552, 79, 22, C.gray);
      }
      takeaway(sl, q.takeaway);
    } else if (q.layout === 'problem') {
      text(sl, 'VẤN ĐỀ', 58, 187, 202, 36, 18, C.gray, true);
      text(sl, q.problem, 285, 177, 937, 106, 34, C.navy, true);
      text(sl, 'MỤC TIÊU', 58, 335, 202, 36, 18, C.gray, true);
      text(sl, q.objective, 285, 318, 937, 109, 32, C.teal, true);
      text(sl, 'DOMAIN', 58, 479, 202, 36, 18, C.gray, true);
      text(sl, q.scope, 285, 465, 937, 84, 28);
      text(sl, q.boundary, 285, 570, 937, 73, 24, C.gray);
    } else if (q.layout === 'figure') {
      const fw = q.figure_width ?? 825;
      image(sl, q.asset, 58, 174, fw, 424);
      const x = 58 + fw + 43;
      const w = 1222 - x;
      const labels = q.labels ?? [];
      const step = labels.length === 3 ? 138 : 180;
      for (let i = 0; i < labels.length; i++) {
        text(sl, labels[i][0], x, 185 + step * i, w, 37, 25, C.teal, true);
        text(sl, labels[i][1], x, 225 + step * i, w, 91, 25);
      }
      takeaway(sl, q.takeaway);
    } else if (q.layout === 'table' || q.layout === 'baselines') {
      table(sl, q.table);
      if (q.layout === 'baselines') {
        text(sl, 'Kịch bản: đơn vị, cell / pack, reference, dữ liệu thiếu và đổi nguồn', 58, 524, 1164, 67, 26, C.ink);
      }
      takeaway(sl, q.takeaway);
    } else if (q.layout === 'source_table') {
      image(sl, q.asset, 82, 173, 1116, 427);
      takeaway(sl, q.takeaway);
    } else if (q.layout === 'equations') {
      for (let i = 0; i < q.equations.length; i++) {
        const [name, path, caution] = q.equations[i];
        const y = 176 + i * 150;
        text(sl, name, 58, y + 4, 265, name.includes('\n') ? 74 : 43, 26, C.teal, true);
        image(sl, path, 337, y, 675, 76);
        text(sl, caution, 337, y + 85, 885, 47, 23, C.gray);
      }
    } else if (q.layout === 'closing') {
      text(sl, q.section, 64, 61, 1130, 35, 18, '#84D6D1', true);
      text(sl, q.statements[0], 64, 171, 1134, 94, 46, C.white, true);
      text(sl, q.statements[1], 64, 293, 1134, 94, 46, C.white, true);
      text(sl, q.closing, 68, 465, 1110, 133, 31, C.white);
      text(sl, 'Phụ lục đọc sâu và hỏi đáp: slide 25–38', 68, 645, 1080, 35, 20, C.mist);
    } else if (q.layout === 'references') {
      text(sl, 'Del Nostro et al. (2025)', 58, 182, 1164, 45, 31, C.teal, true);
      text(sl, 'Battery testing ontology. Computers in Industry 164, 104203.\nDOI: 10.1016/j.compind.2024.104203', 58, 240, 1164, 83, 26);
      text(sl, 'Clark et al. (2022)', 58, 355, 1164, 45, 31, C.teal, true);
      text(sl, 'Toward a Unified Description of Battery Data.\nAdvanced Energy Materials 12(17), 2102702. DOI: 10.1002/aenm.202102702', 58, 412, 1164, 86, 25);
      text(sl, 'BTO: đủ 16 trang. Clark: đủ 26 trang bài chính.\nSupporting Information (các bảng S1–S5) chưa có.\nAtlas kèm gói: đủ 28 hình và bảng gốc để tra cứu.', 58, 551, 1164, 97, 24, C.gray);
    } else {
      throw new Error('Unknown layout: ' + q.layout);
    }
    notesFor(sl, q);
  }
  const seconds = content.slides.reduce((s, x) => s + x.seconds, 0);
  if (seconds !== 1200 || presentation.slides.items.length !== 38) throw new Error('Unexpected timing or slide count');
  const metadata = { title: content.title, totalSlides: 38, mainSlides: 24, appendixSlides: 14, talkSeconds: seconds, tableOwners, usedAssets, notes };
  await fs.writeFile(root + '/powerpoint/paper_analysis_build.json', JSON.stringify(metadata, null, 2));
  let elapsed = 0;
  const fmt = s => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
  const md = ['# BTO và BattINFO: lời thuyết trình và phân tích', '', 'Tuyến chính: slide 1–24, tổng 20 phút. Slide 25–38 dành cho đọc sâu và hỏi đáp. Nội dung tập trung vào hai bài báo. Phần nhận xét và hướng mới được ghi nhãn riêng.', ''];
  for (const n of notes) {
    const timing = n.seconds ? `${fmt(elapsed)}–${fmt(elapsed + n.seconds)} (${n.seconds} giây)` : 'Phụ lục, ngoài 20 phút';
    md.push(`## Slide ${n.slide}. ${n.title}`, '', `**${timing}**`, '', n.notes, '', `**Nguồn:** ${n.source}`, '');
    elapsed += n.seconds;
  }
  await fs.writeFile(root + '/powerpoint/LOI_THUYET_TRINH_PHAN_TICH_HAI_BAI.md', md.join('\n'));
  await presentation.export({ format: 'pptx', fileName: 'paper_analysis_candidate.pptx' });
  return { totalSlides: 38, mainSlides: 24, appendixSlides: 14, talkSeconds: seconds, tableOwners };
}
