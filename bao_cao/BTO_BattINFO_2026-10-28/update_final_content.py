from pathlib import Path
import json

root = Path(__file__).resolve().parent
path = root / 'slides.json'
slides = json.loads(path.read_text(encoding='utf-8'))
slides[15]['kind'] = 'demo'
slides[15]['source'] = 'Mô hình 3D và dữ liệu tổng hợp do dự án tạo, 28/10/2026'
slides[15]['image_path'] = 'qa/demo_panel.png'
slides[16]['kind'] = 'results'
slides[16]['title'] = 'Kết quả mô phỏng đã chạy'
slides[16]['bottom'] = 'Chuẩn hóa = RDF ở cả 4 kịch bản. Vi phạm sau interlock = 0 ở cả 12 lượt'
slides[16]['source'] = 'demo/results.json, 4 kịch bản x 3 chế độ x 96 bước. Số liệu tổng hợp'
slides[16]['notes'] += '\nSố đọc chính: nominal 0,130 kWh chưa cấp cho cả ba. Khác đơn vị: raw 24,854 kWh, normalized và ontology đều 0,130 kWh. Missing: raw 0,668 kWh và SoC cuối lệch 24 điểm phần trăm, hai nhánh mạnh 0,392 kWh. Sai scope: raw 1,152 kWh và 68 yêu cầu bị chặn, hai nhánh mạnh 0,392 kWh và 0 yêu cầu bị chặn. Đây là kết quả fixture cố định, không phải benchmark thiết bị thật.'
path.write_text(json.dumps(slides, ensure_ascii=False, indent=2), encoding='utf-8')

summary = root / 'TONG_HOP_VA_HUONG_PHAT_TRIEN.md'
text = summary.read_text(encoding='utf-8')
needle = '## 2. Chuỗi giải thích từ hình gốc đến triển khai'
quote = '''Hai trích đoạn ngắn từ chính bài báo giúp giữ đúng ý tác giả: BTO nói về “representing knowledge in electrical battery testing and quality control” (abstract, PDF trang 1). Clark đặt mục tiêu “chemistry-neutral formalized description of batteries” (§4.1, PDF trang 11). Các phần tiếng Việt dưới đây là diễn giải/phân tích, không thay chữ trong ảnh gốc.

'''
if quote not in text:
    text = text.replace(needle, quote + needle)
summary.write_text(text, encoding='utf-8')
