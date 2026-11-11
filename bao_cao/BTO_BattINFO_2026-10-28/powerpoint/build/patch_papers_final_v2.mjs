import fs from 'node:fs/promises';
export async function patchPaperAnalysis(presentation, root) {
  const d = JSON.parse(await fs.readFile(root + '/powerpoint/paper_analysis_content.json', 'utf8'));
  const b = JSON.parse(await fs.readFile(root + '/powerpoint/paper_analysis_build.json', 'utf8'));
  function change(n, old, value) {
    const sl = presentation.slides.items[n - 1];
    const sh = sl.shapes.items.find(s => s.text?.toString?.() === old);
    if (!sh) {
      if (sl.shapes.items.some(s => s.text?.toString?.() === value)) return;
      throw new Error('Missing slide text ' + n + ': ' + old);
    }
    sh.text = value;
    sh.name = value.slice(0, 70);
  }
  function replaceBox(n, old, value, position, size, color, bold) {
    const sl = presentation.slides.items[n - 1];
    const sh = sl.shapes.items.find(s => s.text?.toString?.() === old);
    if (!sh) {
      if (sl.shapes.items.some(s => s.text?.toString?.() === value)) return;
      throw new Error('Missing box ' + n);
    }
    const record = presentation.inspect({ kind: 'textbox', search: old.slice(0, 30), maxChars: 15000 }).records.find(r => r.slideIndex === n - 1 && r.text === old);
    if (!record) throw new Error('Missing canonical shape ID on ' + n);
    presentation.delete([record.id]);
    const s = sl.shapes.add({ geometry: 'textbox', name: value.slice(0, 70), position, fill: 'none', line: { fill: 'none', width: 0 } });
    s.text = value;
    s.text.style = { typeface: 'Segoe UI', fontSize: size, color, bold, alignment: 'left', verticalAlignment: 'middle', insets: 0, autoFit: 'none', wrap: 'square' };
  }
  change(3, 'Phạm vi minh họa: thử cao áp separator ở dry stack', d.slides[2].boundary);
  change(16, 'Muốn tính toán cần solver, tham số, điều kiện biên và miền hợp lệ', d.slides[15].takeaway);
  presentation.slides.items[24].tables.items[0].setCellValue(4, 2, d.slides[24].table.values[4][2]);
  presentation.slides.items[25].tables.items[0].setCellValue(1, 1, d.slides[25].table.values[1][1]);
  change(29, 'Del Nostro et al. (2025), §5.1.6, Hình 6, PDF trang 10. Ảnh gốc', d.slides[28].source);
  const old = ['Truy vấn thuộc tính của mẫu thử', 'Truy vấn', 'Sample, property,\nvalue và unit', 'Giá trị', 'Định danh, hình học\nvà thuộc tính liên quan', 'Khi đọc kết quả', 'Giữ nguyên ô trống,\nnhãn và đối tượng', 'Truy xuất được thuộc tính chưa đồng nghĩa thuộc tính đủ cho mọi quyết định'];
  const q = d.slides[30];
  const values = [q.title, ...q.labels.flat(), q.takeaway];
  for (let i = 0; i < old.length; i++) change(31, old[i], values[i]);
  replaceBox(37, 'Surface overpotential', 'Surface\noverpotential', { left: 58, top: 480, width: 265, height: 74 }, 26, '#007F82', true);
  replaceBox(38, 'BTO: đủ 16 trang. Clark: đủ 26 trang bài chính. SI S1–S5 riêng chưa có.\nAtlas kèm gói: đủ 28 hình và bảng gốc để tra cứu.', 'BTO: đủ 16 trang. Clark: đủ 26 trang bài chính.\nSupporting Information (các bảng S1–S5) chưa có.\nAtlas kèm gói: đủ 28 hình và bảng gốc để tra cứu.', { left: 58, top: 551, width: 1164, height: 97 }, 24, '#587080', false);
  for (const i of [3, 9, 10, 21, 24, 25, 28, 30, 36, 37]) {
    const n = b.notes[i];
    presentation.slides.items[i].speakerNotes.text = (n.seconds ? `TUYẾN TRÌNH BÀY 20 PHÚT. Slide ${n.slide}. Dự kiến ${n.seconds} giây.` : `PHỤ LỤC ĐỌC SÂU VÀ HỎI ĐÁP. Slide ${n.slide}. Ngoài tuyến trình bày 20 phút.`) + '\n\nLỜI THUYẾT MINH\n' + n.notes + '\n\nNGUỒN VÀ PHẠM VI\n' + n.source;
  }
  return { slides: presentation.slides.items.length, updated: true };
}

