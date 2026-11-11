# Error analysis — MVP

**Ngày:** 28/10/2026  
**Phạm vi:** test/dev fixture suite; không phải external validation.

## 1. Kết quả tổng quát

- 20/20 expected test finding được B3 phát hiện.
- 4/4 expected dev finding được B3 phát hiện.
- 0 false positive trong fixture hiện tại.
- 29/29 unit/integration test pass.
- SHACL structural shapes conform trên RDF export B-001.

Con số 0 false positive **không** chứng minh precision ngoài thực tế: test suite chủ yếu là mutation có kiểm soát, chưa có negative control tự nhiên đủ mạnh.

## 2. Lỗi/điểm yếu đã biết

| ID | Vấn đề | Mức | Bằng chứng | Hành động |
|---|---|---|---|---|
| ER1 | B3 perfect do fixture gần rule semantics | Cao | F1=1.0 trên synthetic test | Không claim external validity; cần external test |
| ER2 | Single-rater labels | Cao | `meta.json` independentReview=false | Cần second reviewer/IAA trước paper |
| ER3 | Multi-rule overlap trên cùng claim | Trung bình | `t1-definition-invalid` có R01 và R02; `t1-missing-quantity` có R01/R02 | Giữ cả hai vì rule khác nhau; báo metric theo rule, không gộp |
| ER4 | R04 qualified không có case thật | Cao | Không nguồn nào có calibration/equipment/sample | Giữ synthetic-only; hạ claim qualified |
| ER5 | R05/R06 chỉ có synthetic cases | Cao | 3 R05 + 1 R06 test finding đều synthetic | Cần pack data/WLTP comparison |
| ER6 | Near-duplicate giữa test và dev | Trung bình | 3 signature lặp | Family split; không gọi independent natural benchmark |
| ER7 | BYD datasheet là published, không measured | Cao | Evidence type SourceDocument | Không dùng cho measured claim |
| ER8 | Oxford 740 mAh là declared | Trung bình | README evidence | Giữ claim published, không rated capacity |
| ER9 | R02 dùng allowlist hẹp | Trung bình | fA, một số đơn vị khác bị insufficient | Ghi rõ allowlist; mở rộng sau |
| ER10 | Chưa external Lecu/CIRPASS | Cao | `deferred` trong source matrix | G1/P6 follow-up |
| ER11 | RDF export chưa phải full round-trip | Trung bình | Chỉ JSON→RDF→parse test | Ghi limitation; cần RDF→JSON loader sau |
| ER12 | Không uncertainty propagation | Trung bình | R06 dùng tolerance policy | Ghi limitation; thêm uncertainty sau |

## 3. Phân bố finding test

| Rule | Expected | Detected B3 |
|---|---:|---:|
| R01 | 4 | 4 |
| R02 | 3 | 3 |
| R03 | 5 | 5 |
| R04 | 4 | 4 |
| R05 | 3 | 3 |
| R06 | 1 | 1 |
| **Tổng** | **20** | **20** |

## 4. Diễn giải

- R01/R02/R03 hoạt động như unit/integration test cho structural/semantic/entity.
- R04 đã implement `effectiveUse` cho claim trong comparison group và có test; chưa có case thật để kiểm adequacy sâu.
- R05/R06 cần dữ liệu thật cùng cấp; hiện chỉ có synthetic.
- B0/B0′ thấp là dự kiến vì không kiểm semantics; B0′ hiện là R01-strict, không phải sáu structural check, nên baseline bị confound bởi số rule. Không dùng để nói B3 “tốt hơn” ngoài fixture.

## 5. Việc cần làm trước external claim

1. Second reviewer cho 20 test finding.
2. de la Vega derive capacity/charge hoặc bỏ R06 thật.
3. Lecu subset/CIRPASS mapping nếu dùng được.
4. Thêm negative control tự nhiên.
5. Chạy clean replay trong venv mới.
