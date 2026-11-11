import fs from 'node:fs/promises';

export async function buildProfessional(presentation, root) {
  const old = JSON.parse(await fs.readFile(root + '/slides.json', 'utf8'));
  const inventory = JSON.parse(await fs.readFile(root + '/SOURCE_MANIFEST.json', 'utf8'));
  const assets = Object.fromEntries(inventory.assets.map(a => [a.id, a]));
  const results = JSON.parse(await fs.readFile(root + '/powerpoint/evidence/demo_live_run/results.json', 'utf8'));
  const build = root + '/powerpoint/build';
  await fs.mkdir(build, { recursive: true });
  presentation.slides.keep([]);
  const C = { navy: '#102E43', ink: '#17384A', teal: '#007F82', pale: '#EFF6F6', gray: '#587080', white: '#FFFFFF', amber: '#B97324', line: '#D6E3E7' };
  const FONT = 'Segoe UI';
  const notes = [];

  function text(sl, value, x, y, w, h, size = 28, color = C.ink, bold = false, opts = {}) {
    const shape = sl.shapes.add({ geometry: 'textbox', name: value.slice(0, 65), position: { left: x, top: y, width: w, height: h }, fill: 'none', line: { fill: 'none', width: 0 } });
    shape.text = value;
    shape.text.style = { typeface: FONT, fontSize: size, color, bold, alignment: 'left', verticalAlignment: 'middle', insets: 0, autoFit: 'none', wrap: 'square', ...opts };
    return shape;
  }
  function image(sl, id, x, y, w, h) {
    const a = assets[id];
    const path = a ? root + '/' + a.asset : root + '/' + id;
    sl.images.add({ path, alt: a ? `${a.id}, PDF trang ${a.pdf_page}. ${a.caption}` : id, position: { left: x, top: y, width: w, height: h }, fit: 'contain' });
  }
  function table(sl, values, x, y, widths, rowHeight = 70, sizes = [22, 25], highlights = []) {
    const t = sl.tables.add({ rows: values.length, columns: widths.length, left: x, top: y, width: widths.reduce((a, b) => a + b, 0), height: values.length * rowHeight, columnWidths: widths, values });
    t.borders.assign({ style: 'solid', fill: C.white, width: 0 });
    for (let r = 0; r < values.length; r++) for (let c = 0; c < widths.length; c++) {
      const cell = t.getCell(r, c);
      cell.fill = r === 0 ? C.navy : (r % 2 === 1 ? C.pale : C.white);
      cell.text.style = { typeface: FONT, fontSize: sizes[r === 0 ? 0 : 1], color: r === 0 ? C.white : highlights.includes(r) ? C.amber : C.ink, bold: r === 0, alignment: c === 0 ? 'left' : 'center', verticalAlignment: 'middle', insets: 12, wrap: 'square', autoFit: 'none' };
    }
    return t;
  }
  function page(section, title, source = '', dark = false) {
    const index = presentation.slides.items.length;
    const sl = presentation.slides.add({ width: 1280, height: 720, background: { fill: dark ? C.navy : C.white } });
    if (!dark) {
      text(sl, section, 58, 23, 1090, 25, 15, C.teal, true);
      text(sl, title, 58, 65, 1164, 90, 42, C.navy, true);
      text(sl, source, 58, 675, 1080, 24, 13, C.gray);
      text(sl, String(index + 1).padStart(2, '0'), 1168, 675, 54, 24, 14, C.gray, false, { alignment: 'right' });
    }
    return sl;
  }
  function annotate(sl, i, extra = '') {
    const q = old[i];
    const timing = q ? `Thời lượng dự kiến: ${q.seconds} giây.\n\n` : 'Phụ lục để hỏi đáp, ngoài tuyến nói 20 phút.\n\n';
    const n = timing + (q ? q.notes : '') + '\n\n' + extra;
    sl.speakerNotes.text = n;
    notes.push({ slide: presentation.slides.items.length, title: sl.shapes.items.find(s => s.name)?.name ?? '', seconds: q?.seconds ?? 0, notes: n });
  }
  function bottom(sl, value, color = C.teal) { text(sl, value, 58, 607, 1164, 46, 23, color); }
  function term(sl, label, value, x, y, w = 330, color = C.teal) { text(sl, label, x, y, w, 28, 18, C.gray); text(sl, value, x, y + 37, w, 78, 38, color, true); }

  // 01. Minimal typographic cover.
  {
    const sl = page('', '', '', true);
    text(sl, 'BÁO CÁO NGHIÊN CỨU', 64, 68, 1130, 35, 18, '#84D6D1', true);
    text(sl, 'BTO và BattINFO', 64, 177, 1130, 110, 72, C.white, true);
    text(sl, 'Tri thức thử nghiệm pin\nvà hướng phát triển mô phỏng BESS', 68, 319, 1090, 132, 38, C.white);
    text(sl, 'Tái lập bằng chứng, kiểm tra ngữ cảnh và đối chứng vận hành', 68, 510, 1080, 60, 25, '#BED4DF');
    text(sl, '28.10.2026', 68, 648, 460, 28, 19, '#BED4DF');
    text(sl, '20 phút', 1030, 648, 180, 28, 19, '#BED4DF', false, { alignment: 'right' });
    annotate(sl, 0);
  }
  // 02. Source roles, deliberately sparse editorial comparison.
  {
    const sl = page('BỐI CẢNH', 'Hai bài nền với vai trò bổ trợ', 'Del Nostro et al. (2025), DOI 10.1016/j.compind.2024.104203. Clark et al. (2022), DOI 10.1002/aenm.202102702');
    text(sl, 'BTO', 58, 183, 525, 74, 58, C.teal, true);
    text(sl, 'Quá trình thử nghiệm', 58, 274, 525, 56, 31, C.navy, true);
    text(sl, 'Battery testing ontology', 58, 345, 525, 55, 26);
    text(sl, 'Mẫu, thiết bị, môi trường\nvà dữ liệu đầu ra', 58, 416, 525, 91, 29);
    text(sl, '16 trang · 13 hình · 1 bảng', 58, 550, 525, 45, 20, C.gray);
    text(sl, 'BattINFO', 670, 183, 552, 74, 58, C.teal, true);
    text(sl, 'Đối tượng và đại lượng', 670, 274, 552, 56, 31, C.navy, true);
    text(sl, 'Toward a Unified Description\nof Battery Data', 670, 340, 552, 76, 26);
    text(sl, 'Cấp pin, thành phần điện hóa,\nphép đo và đơn vị', 670, 436, 552, 80, 29);
    text(sl, '26 trang bài chính · 10 hình · 4 bảng', 670, 550, 552, 45, 20, C.gray);
    annotate(sl, 1);
  }
  // 03. Original BTO process figure.
  {
    const sl = page('BTO', 'Chuỗi thử nghiệm có cấu trúc', 'Del Nostro et al. (2025), Hình 1, PDF trang 5. Ảnh gốc từ bài báo');
    image(sl, 'BTO_Fig_01', 58, 170, 836, 425);
    text(sl, 'Phương pháp', 940, 197, 282, 42, 28, C.teal, true);
    text(sl, 'Các bước thử và thứ tự thực hiện', 940, 246, 282, 104, 27);
    text(sl, 'Kế thừa CHAMEO', 940, 390, 282, 44, 26, C.teal, true);
    text(sl, 'Giữ nghĩa chung giữa các quy trình đo', 940, 447, 282, 102, 27);
    bottom(sl, 'Hiệu chuẩn và chuẩn bị mẫu tạo ngữ cảnh cho phép đo');
    annotate(sl, 2);
  }
  // 04. One dominant source figure, limited surrounding copy.
  {
    const sl = page('BTO', 'Một phép đo gắn với toàn bộ ngữ cảnh', 'Del Nostro et al. (2025), Hình 4, PDF trang 7. Ảnh gốc từ bài báo');
    image(sl, 'BTO_Fig_04', 58, 166, 820, 466);
    text(sl, 'Đúng mẫu', 932, 201, 290, 43, 30, C.teal, true);
    text(sl, 'Đúng thiết bị\nvà điều kiện', 932, 322, 290, 92, 30, C.teal, true);
    text(sl, 'Giữ đường đi\nvề dữ liệu nguồn', 932, 487, 290, 96, 30, C.teal, true);
    annotate(sl, 3, 'Ảnh giữ nguyên equivalentClass; trong B công khai quan hệ tương ứng là subClassOf. Khác biệt được nêu trong lời nói, không sửa hình tác giả.');
  }
  // 05. Two original evidence panels, no UI cards.
  {
    const sl = page('BTO', 'Đặc tính mẫu và khả năng thiết bị', 'Del Nostro et al. (2025), Hình 6-7, PDF trang 10. Thông số use case ở mục 6.1, trang 8-9');
    text(sl, 'Thiết bị thử', 58, 165, 550, 40, 27, C.teal, true);
    text(sl, 'Mẫu separator', 672, 165, 550, 40, 27, C.teal, true);
    image(sl, 'BTO_Fig_06', 58, 218, 550, 341);
    image(sl, 'BTO_Fig_07', 672, 218, 550, 341);
    text(sl, 'Nguồn áp tối đa: 1000 V', 58, 580, 550, 50, 27, C.navy, true);
    text(sl, 'Độ dày separator: 23 µm', 672, 580, 550, 50, 27, C.navy, true);
    annotate(sl, 4);
  }
  // 06. Readable native scope table; full source table is in appendix.
  {
    const sl = page('BTO', 'Phạm vi của 11 câu hỏi năng lực', 'Del Nostro et al. (2025), Bảng 1, PDF trang 4. Bảng gốc đầy đủ ở phụ lục');
    term(sl, 'TRONG PHẠM VI TÁC GIẢ', '8 câu', 58, 184, 475);
    term(sl, 'NGOÀI PHẠM VI', '3 câu', 672, 184, 550, C.amber);
    table(sl, [['Câu hỏi', 'Nội dung ngoài phạm vi BTO'], ['CQ6', 'Cấp đối tượng: cell, module hay pack'], ['CQ9', 'Ảnh hưởng của áp lực lên kết quả'], ['CQ11', 'Phân loại chất lượng mẫu sau xử lý']], 58, 346, [205, 959], 61, [22, 25]);
    bottom(sl, 'Nhãn phạm vi cần được phân biệt với kết quả kiểm thử CQ');
    annotate(sl, 5);
  }
  // 07. Actual run, not a reconstructed product screenshot.
  {
    const sl = page('TÁI LẬP BTO', 'Truy vấn chạy trực tiếp trên máy', 'Ảnh chụp phiên chạy 28/10/2026, 10:25. RDFLib 7.6.0, RDFS strict literals, không nạp imports');
    image(sl, 'powerpoint/assets/BTO_live_query_9.png', 58, 165, 1164, 438);
    bottom(sl, 'Hình 9: trả 3 dòng, khớp 3/3 dòng kỳ vọng trong bài báo');
    annotate(sl, 6, 'Ảnh thật của giao diện thực thi Project 3, không phải screenshot Stardog tác giả. Log mới: powerpoint/evidence/bto_live_run/query_01_figure9.json. Kết quả không đồng nghĩa tái lập Stardog SL.');
  }
  // 08. Quantitative replay evidence, with untouched source crop.
  {
    const sl = page('TÁI LẬP BTO', 'Kết quả tái lập và sai khác còn mở', 'Nguồn: Hình 9-11 của BTO và log chạy mới ngày 28/10/2026. So sánh theo chuỗi hiển thị');
    table(sl, [['Truy vấn', 'Dòng trả về', 'Khớp / kỳ vọng'], ['Hình 9', '3', '3 / 3'], ['Hình 10', '9', '7 / 8'], ['Hình 11', '6', '6 / 6']], 58, 187, [230, 260, 324], 66, [21, 28], [2]);
    text(sl, 'Hình 10 trong bài báo', 922, 187, 300, 65, 25, C.teal, true);
    image(sl, 'powerpoint/assets/BTO_Fig10_results_original.png', 58, 484, 814, 146);
    text(sl, 'Một binding thiếu fA.\nThêm HardwareType1.\n\nGiữ nguyên sai khác để giải thích.', 922, 289, 300, 276, 26);
    annotate(sl, 7, 'Crop bên trái dưới là nội dung nguyên bản bảng trong Hình 10, PDF trang 12, không phải kết quả chạy local. Log mới trả chín dòng, khớp bảy trên tám expected.');
  }
  // 09. Hierarchy concept, source artwork enlarged.
  {
    const sl = page('BATTINFO', 'Khái niệm được tổ chức theo tầng', 'Clark et al. (2022), Hình 2, PDF trang 7, trang bài 5. Ảnh gốc từ bài báo');
    image(sl, 'BattINFO_Fig_02', 58, 176, 816, 432);
    text(sl, 'EMMO', 930, 188, 292, 42, 31, C.teal, true);
    text(sl, 'Nền chung cho đối tượng, quá trình và đại lượng', 930, 240, 292, 108, 26);
    text(sl, 'Domain và ứng dụng', 930, 391, 292, 78, 29, C.teal, true);
    text(sl, 'Tích hợp cần đúng IRI và phiên bản', 930, 480, 292, 98, 26);
    annotate(sl, 8);
  }
  // 10. Cell and pack, precise partonomy.
  {
    const sl = page('BATTINFO', 'Cấp đối tượng và vai trò điện hóa', 'Clark et al. (2022), Hình 5, PDF trang 13, trang bài 11. Phần 4.1.1-4.1.4');
    image(sl, 'BattINFO_Fig_05', 58, 166, 765, 459);
    text(sl, 'Cell và pack', 900, 198, 322, 48, 32, C.teal, true);
    text(sl, 'Thông số cần gắn đúng cấp đối tượng', 900, 259, 322, 101, 28);
    text(sl, 'Vai trò có ngữ cảnh', 900, 422, 322, 80, 30, C.teal, true);
    text(sl, 'Chế độ sạc/xả quyết định anode và cathode', 900, 516, 322, 101, 27);
    annotate(sl, 9);
  }
  // 11. Measurement semantics, mathematically exact conversion example.
  {
    const sl = page('BATTINFO', 'Kết quả đo cần đại lượng và đơn vị', 'Clark et al. (2022), Hình 7, PDF trang 15, trang bài 13. Ví dụ đổi đơn vị do dự án diễn giải');
    image(sl, 'BattINFO_Fig_07', 58, 171, 753, 451);
    text(sl, '0,74 Ah', 891, 200, 331, 61, 43, C.teal, true);
    text(sl, '= 740 mAh', 891, 271, 331, 61, 36, C.teal, true);
    text(sl, 'Cùng đơn vị vẫn cần biết đối tượng và điều kiện đo', 891, 406, 331, 156, 29);
    annotate(sl, 10, 'Ví dụ số là phép đổi đơn vị tường minh, không nói hai phát biểu thiếu ngữ cảnh tự động tương đương RatedCapacity.');
  }
  // 12. Both diagram and equations taken straight from source PDF.
  {
    const sl = page('BATTINFO', 'Đồ thị phụ thuộc hỗ trợ ghép mô hình', 'Clark et al. (2022), Hình 8, PDF trang 17. Công thức (1)-(2), PDF trang 16. Ảnh nguồn nguyên bản');
    image(sl, 'BattINFO_Fig_08', 58, 172, 710, 425);
    text(sl, 'Nernst', 837, 183, 385, 40, 26, C.teal, true);
    image(sl, 'audit/battinfo/equations/Clark_Equation_01_Nernst.png', 837, 238, 385, 63);
    text(sl, 'Butler-Volmer', 837, 332, 385, 42, 26, C.teal, true);
    image(sl, 'audit/battinfo/equations/Clark_Equation_02_Butler_Volmer.png', 837, 389, 385, 73);
    text(sl, 'Bộ giải số và tham số vật liệu cần triển khai riêng', 837, 505, 385, 104, 27);
    annotate(sl, 11);
  }
  // 13. The visual is the author's EMMO drawing; proposed layer stated outside it.
  {
    const sl = page('TÍCH HỢP', 'Vật thật, phép đo và mô hình', 'Clark et al. (2022), Hình 3, PDF trang 9, trang bài 7. Cách ghép BTO là đề xuất của dự án');
    image(sl, 'BattINFO_Fig_03', 58, 171, 752, 450);
    text(sl, 'BattINFO', 885, 188, 337, 43, 30, C.teal, true);
    text(sl, 'Đối tượng và đại lượng', 885, 238, 337, 67, 27);
    text(sl, 'BTO', 885, 339, 337, 43, 30, C.teal, true);
    text(sl, 'Phép thử và điều kiện', 885, 389, 337, 67, 27);
    text(sl, 'Lớp ứng dụng đề xuất', 885, 491, 337, 49, 27, C.navy, true);
    text(sl, 'Phát biểu, ngữ cảnh và nguồn', 885, 551, 337, 72, 27);
    annotate(sl, 12);
  }
  // 14. Evidence status, editable rather than a screenshot of a table.
  {
    const sl = page('PILOT OXFORD', 'Mỗi giá trị giữ ý nghĩa và nguồn riêng', 'Nguồn: pilot T15, README Oxford và ExampleDC_C1.ch[839]. Đây là lớp metadata, chưa phải ontology BESS đầy đủ');
    text(sl, '139 triple', 58, 174, 335, 62, 39, C.teal, true);
    text(sl, '1 record', 468, 174, 335, 62, 39, C.teal, true);
    text(sl, '6 dòng query', 878, 174, 344, 62, 39, C.teal, true);
    table(sl, [['Giá trị', 'Nguồn', 'Ý nghĩa được giữ'], ['345,193 mAh', 'MAT tại cùng index', 'Điện lượng tích lũy của nhánh'], ['740 mAh', 'README riêng', 'Chưa xác lập RatedCapacity'], ['T = 40,663', 'MAT tại cùng index', 'Vị trí cảm biến chưa rõ']], 58, 284, [270, 328, 566], 76, [22, 24]);
    bottom(sl, 'Cần giữ phần chưa biết khi gắn dữ liệu thử nghiệm vào hồ sơ kỹ thuật');
    annotate(sl, 13);
  }
  // 15. Fair baselines, same optimizer.
  {
    const sl = page('THỬ NGHIỆM', 'Đối chứng giữ nguyên bộ điều độ', 'Thiết kế và dữ liệu giả lập của dự án. Các quy tắc đổi đơn vị và kiểm tra ngữ cảnh là code ứng dụng');
    table(sl, [['Nhánh', 'Cách tiếp nhận dữ liệu', 'Bộ điều độ'], ['Rule-based thô', 'Field và đơn vị cố định', 'Chung'], ['Rule-based chuẩn hóa', 'Cùng metadata và chính sách kiểm', 'Chung'], ['RDF / ontology', 'SPARQL, mapping và nguồn', 'Chung']], 58, 199, [316, 608, 240], 82, [23, 26]);
    text(sl, 'Cùng đầu vào chuẩn cần tạo cùng lịch vận hành', 58, 565, 1164, 68, 32, C.teal, true);
    annotate(sl, 14, 'Baseline mạnh và RDF có cùng tri thức, quy tắc kiểm tra và optimizer. Các kết quả chênh với raw không được gọi là lợi thế độc quyền của ontology.');
  }
  // 16. A screenshot of the freshly re-executed 3D simulator.
  {
    const sl = page('MÔ PHỎNG 3D', 'Mô phỏng có truy vết đến từng rack', 'Ảnh chụp phiên chạy mới 28/10/2026, 10:25. 4 rack, 24 giờ, 96 bước. Dữ liệu plant tổng hợp');
    image(sl, 'powerpoint/assets/demo_live_3d_panel.png', 58, 162, 863, 468);
    text(sl, 'Trạng thái', 976, 184, 246, 45, 27, C.teal, true);
    text(sl, 'SoC và công suất theo thời điểm', 976, 239, 246, 121, 26);
    text(sl, 'Bằng chứng', 976, 406, 246, 46, 27, C.teal, true);
    text(sl, 'Giải thích rack được dùng hoặc tạm dừng', 976, 461, 246, 122, 26);
    const link = text(sl, 'Mở mô phỏng 3D', 58, 630, 760, 34, 21, C.teal, true);
    link.text.get('Mở mô phỏng 3D').link = { uri: 'http://127.0.0.1:8769/powerpoint/evidence/demo_live_run/index.html', isExternal: true };
    annotate(sl, 15, 'Ảnh là giao diện thực của mô hình đã chạy lại, không phải ảnh chụp thiết bị BESS. Lịch do Python tính trước. Bản offline nằm tại powerpoint/evidence/demo_live_run/index.html.');
  }
  // 17. Results of this new execution, native and editable.
  {
    const sl = page('KẾT QUẢ GIẢ LẬP', 'Chuẩn hóa và RDF cho cùng lịch vận hành', 'Kết quả chạy mới 28/10/2026. Điện chưa cấp tải tính bằng kWh. Mỗi nhánh có 96 bước, cùng plant và interlock');
    const f = x => x.toFixed(3).replace('.', ',');
    const names = { nominal: 'Đầy đủ metadata', units: 'Khác đơn vị', missing: 'Thiếu dung lượng', scope: 'Sai đối tượng / quá hạn' };
    table(sl, [['Kịch bản', 'Thô\n(kWh)', 'Chuẩn hóa\n(kWh)', 'RDF\n(kWh)', 'Yêu cầu bị chặn\nnhánh thô'], ...results.scenarios.map(s => [names[s.id], f(s.modes.raw.metrics.unserved_kwh), f(s.modes.normalized.metrics.unserved_kwh), f(s.modes.ontology.metrics.unserved_kwh), String(s.modes.raw.metrics.attempted_constraint_violations)])], 58, 194, [374, 172, 206, 172, 240], 72, [20, 25]);
    text(sl, 'Vi phạm sau interlock: 0 ở cả 12 lượt', 58, 578, 1164, 50, 29, C.teal, true);
    annotate(sl, 16, 'Nguồn mới: powerpoint/evidence/demo_live_run/results.json. 68 là yêu cầu trước interlock bị chặn, không phải 68 vi phạm vật lý. Khi thiếu dung lượng, raw có terminal SoC lệch 24 điểm phần trăm.');
  }
  // 18. Research contribution stated concretely.
  {
    const sl = page('HƯỚNG PHÁT TRIỂN', 'Hồ sơ kỹ thuật có điều kiện và bằng chứng', 'Đề xuất nghiên cứu của dự án dựa trên các giới hạn BTO và mô hình đối tượng, đại lượng của BattINFO');
    text(sl, 'Khi đổi nguồn dữ liệu, hệ thống có giảm\nkết luận sai mà vẫn giữ được bằng chứng?', 58, 179, 1164, 116, 35, C.navy, true);
    const rows = [
      ['01', 'CQ và kết quả chuẩn', 'Đúng, sai, thiếu bằng chứng, khác điều kiện'],
      ['02', 'Validator và đối chứng', 'Cùng quy tắc, dữ liệu và ngân sách thông tin'],
      ['03', 'Benchmark theo nguồn', 'Lỗi kết luận, công sửa mapping và truy nguyên'],
    ];
    rows.forEach((r, i) => { const y = 339 + i * 98; text(sl, r[0], 58, y, 70, 53, 34, C.teal, true); text(sl, r[1], 165, y, 390, 53, 29, C.navy, true); text(sl, r[2], 583, y, 639, 68, 26); });
    annotate(sl, 17);
  }
  // 19. Closing, with a measured acceptance boundary.
  {
    const sl = page('', '', '', true);
    text(sl, 'KẾT LUẬN', 64, 61, 1130, 38, 18, '#84D6D1', true);
    text(sl, 'BTO mô tả phép thử.\nBattINFO xác định nghĩa dữ liệu.', 64, 157, 1134, 176, 48, C.white, true);
    text(sl, 'Đề xuất kiểm tra đối tượng và điều kiện\ntrước khi dùng thông số cho BESS', 68, 397, 1100, 106, 33, C.white);
    text(sl, 'Đã có replay và mô phỏng tổng hợp.\nCần benchmark độc lập với dữ liệu vận hành phù hợp.', 68, 560, 1100, 90, 25, '#BED4DF');
    annotate(sl, 18);
  }
  // Six backup slides retain direct evidence and full original figures.
  const appendices = [
    ['PHỤ LỤC A', 'Hình 10: kết quả chạy trực tiếp', 'powerpoint/assets/BTO_live_query_10.png', 'Ảnh chụp giao diện Project 3 lúc 10:25 ngày 28/10/2026. Log query_02_figure10.json. 9 output, 7 matched, 8 expected'],
    ['PHỤ LỤC B', 'Hình 11: kết quả chạy trực tiếp', 'powerpoint/assets/BTO_live_query_11.png', 'Ảnh chụp giao diện Project 3 lúc 10:25 ngày 28/10/2026. Log query_03_figure11.json. RDFLib/RDFS strict literals'],
    ['PHỤ LỤC C', 'Mô phỏng từ chối nhiệt độ sai đối tượng', 'powerpoint/assets/demo_live_scope_ontology.png', 'Ảnh giao diện mô phỏng chạy mới. Rack 3 thiếu nhiệt độ đúng đối tượng và còn hiệu lực. Plant là dữ liệu tổng hợp'],
    ['PHỤ LỤC D', '11 competency questions trong bài BTO', 'BTO_Table_01', 'Del Nostro et al. (2025), Bảng 1, PDF trang 4. Ảnh nguyên bản'],
    ['PHỤ LỤC E', 'Các cá thể trong mô hình BTO công bố', 'BTO_Fig_13', 'Del Nostro et al. (2025), Hình 13, PDF trang 14. Ảnh nguyên bản, giữ caption và phạm vi nguồn'],
  ];
  for (const [section, title, asset, source] of appendices) {
    const sl = page(section, title, source);
    image(sl, asset, 58, 162, 1164, 485);
    annotate(sl, null, source + '\nĐọc thêm log, manifest và bản phân tích toàn văn trong gói báo cáo.');
  }
  {
    const sl = page('PHỤ LỤC F', 'Nguồn chính và phạm vi kết luận', 'Nguồn hình: PDF gốc. Ảnh chạy trực tiếp và log: powerpoint/evidence. Các phát triển mới ghi rõ là đề xuất / tổng hợp');
    text(sl, 'Del Nostro và cộng sự, 2025', 58, 182, 1164, 48, 31, C.teal, true);
    text(sl, 'Battery testing ontology. Computers in Industry 164, 104203.\nDOI: 10.1016/j.compind.2024.104203', 58, 244, 1164, 85, 26);
    text(sl, 'Clark và cộng sự, 2022', 58, 362, 1164, 48, 31, C.teal, true);
    text(sl, 'Toward a Unified Description of Battery Data. Advanced Energy Materials 12, 2102702.\nDOI: 10.1002/aenm.202102702', 58, 424, 1164, 87, 25);
    text(sl, 'BTO: tái lập chức năng bằng engine khác. Clark: SI riêng chưa thu nhận.\nMô phỏng: dữ liệu tổng hợp, chưa kiểm định BESS thực.', 58, 559, 1164, 80, 24, C.gray);
    annotate(sl, null, 'BTO main PDF 16 trang. Clark PDF 28 trang gồm 26 trang article. 28 crop hình/bảng khớp bản render mới. Các bản ontology được khóa commit, không được mô tả là toàn bộ release lịch sử của Clark.');
  }

  await fs.writeFile(root + '/powerpoint/speaker_notes_professional.json', JSON.stringify(notes, null, 2));
  await presentation.export({ format: 'pptx', fileName: 'professional_candidate.pptx' });
  return { totalSlides: presentation.slides.items.length, mainSlides: 19, appendixSlides: 6, talkSeconds: old.reduce((a, s) => a + s.seconds, 0), candidate: build + '/professional_candidate.pptx' };
}
