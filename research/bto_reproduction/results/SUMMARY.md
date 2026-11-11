# Kiểm tra môi trường BTO

Commit: `c4bcc82580861e18d08a6e3bebe893caf4c8c314`

TTL parse được: 52/52; checkout upstream sạch: True.

| Đầu vào | Chế độ | Hình 9 | Hình 10 | Hình 11 |
|---|---|---:|---:|---:|
| individuals_only | asserted | 3 | 3 | 1 |
| paper_era_combined | asserted | 3 | 3 | 1 |
| paper_era_combined | rdfs_local_only | 3 | 9 | 7 |
| current_root_plus_individuals | asserted | 3 | 3 | 1 |
| current_root_plus_individuals | rdfs_local_only | 3 | 9 | 1 |

Số dòng trong hình bài gốc: 3, 8, 6. Số dòng khớp chưa chứng minh các binding hay ngữ nghĩa khớp.

Không tự tải imports, không sửa namespace hay dữ liệu upstream. Full import closure và reasoning SL còn chưa được xác minh.

Xem CSV/JSON, source_inventory.json và environment.json để kiểm tra dữ liệu, kiểu literal và nguồn.
