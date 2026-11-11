# Đánh giá hướng nghiên cứu sau khi kiểm tra workspace

Ngày: 22/09/2026. Nguồn chính: `D:\Nghiên cứu sinh`. Đây là phân tích và đề xuất, không tự thay scope, CORE hay quyết định của giảng viên.

## 1. Điều chỉnh kết luận trước

Workspace xác nhận miền PV–BESS–EVCS (điện mặt trời, pin lưu trữ, trạm sạc xe điện), gắn với Digital Twin và Energy Management System (EMS). Không cần tiếp tục hỏi lại người dùng miền ứng dụng là gì. Câu hỏi còn mở là chọn phần nào của miền này cho Project 3 và mức đánh giá cần hoàn thành.

Phân tích trước dựa trên phiên âm có nhiều lỗi đã nhấn quá mạnh vào chatbot và chưa phân biệt nghiên cứu hiện có với đề tài môn học. Không có đủ cơ sở để nói giảng viên đã chính thức loại HotpotQA, chốt một tên đề tài cụ thể, hoặc bắt buộc tất cả SHACL, reasoner, GraphRAG và LLM trong cùng một scope. Các lựa chọn đó là đề xuất cần phân biệt với ý kiến giảng viên.

## 2. Hướng nghiên cứu thực tế

`RESEARCH_WORKING_AGREEMENT.md` đặt mục tiêu ontology vận hành nhẹ cho PV, BESS, EV, grid, tariff, forecast và constraints; suy luận ngữ cảnh; Semantic Operating Envelope (SOE); giao tiếp với MILP/MPC; đánh giá sáu nhóm tình huống.

Hiểu về mặt ứng dụng: dữ liệu đo, cấu hình và chính sách đến từ nhiều nguồn. Lớp ngữ nghĩa phải xác định dữ liệu nói về thiết bị nào, đơn vị/dấu ra sao, có hiệu lực khi nào, có đủ để kết luận hay không; sau đó tạo kết luận hoặc ràng buộc có thể truy vết. SOE là đầu ra mô tả giới hạn/chế độ được phép, còn bộ tối ưu tính lịch và công suất trong các giới hạn đó.

Pipeline mục tiêu: dữ liệu → kiểm tra/mapping → KG → context/policy → SOE → bộ tối ưu → giải thích. LLM có thể hỗ trợ truy vấn và giải thích; không phải thành phần bắt buộc của lõi nghiên cứu đang được thỏa thuận.

## 3. Bằng chứng hiện có

Đã đọc scope, STATUS, CORE register, baseline report, build manifest, schema, SPARQL và hồ sơ gap. Dùng Luna High kiểm kê, Terra Ultra kiểm tra prototype theo quy ước riêng; leader kiểm tra và tổng hợp. Không gọi Gemini/API LLM bên ngoài để phân tích dữ liệu workspace.

Kiểm tra mới tại lượt này, chỉ đọc:

- CSV: 1.240 dòng, 20 cycle, 27 cột.
- Hash của baseline schema, shapes và dataset khớp build manifest: 3/3.
- Parse TriG: 5 graph có dữ liệu; schema 58 triples, specification 1.106, reported log 21.860, mapping proposals 5.248, decisions 11.
- Thực thi lại sáu BLQ: BLQ01=12; BLQ02=30; BLQ03=328; BLQ04=280; BLQ05=180; BLQ06=1.240 bindings. Đây là xác minh khả năng chạy và số kết quả, không chứng minh toàn bộ ngữ nghĩa đúng.
- BLQ05 hiện nối rule reference SG-001; mã truy vấn gán `not_runtime_evaluated` và ghi rõ không thực thi guard.

Kết quả được hồ sơ baseline lưu, không chạy lại toàn bộ trong lượt này: 17/17 mixed tests; chỉ T08 là kiểm tra SHACL âm. Không gọi đó là 17 SHACL tests hoặc full positive conformance.

Schema baseline gồm 9 lớp/49 thuộc tính. Các lớp như AssetClaim, ParameterAssertion, ReportedObservation, RuleDescription, EvidenceReference cho thấy giá trị hiện tại chủ yếu là biểu diễn phát biểu và nguồn bằng chứng. Không thể suy từ số lượng lớp/triple rằng ontology vận hành và luật suy luận đã hoàn chỉnh.

Báo cáo hiện hành ngày 22/09 ghi 27 CORE CQ `not_run` trong nhánh documentary baseline; 21 rule descriptions chưa thực thi. Nhánh prototype P01–P12 có thử nghiệm synthetic riêng và review bổ sung chỉ ra giới hạn chức năng. Hai nhánh có phạm vi khác nhau, không được cộng các kết quả để tuyên bố hoàn thành 27 CQ.

CORE register vẫn ghi `CURRENT CANDIDATE`, chưa có M1 FROZEN. Tên file final/accepted và nhiều báo cáo không thay thế nghiệm thu nghiệp vụ.

## 4. Đánh giá tiềm năng và rủi ro

Điểm mạnh là miền ứng dụng cụ thể, tài liệu/log thật, competency questions và ranh giới bằng chứng tương đối rõ. Bạn đã có cơ sở để nghiên cứu cách hệ thống sử dụng dữ liệu thiếu, chưa ánh xạ, khác nguồn và khác thời gian hiệu lực.

Điểm nghẽn là năng lực tính kết luận từ đầu vào. Một query lấy đáp án mẫu đã ghi sẵn chỉ chứng minh truy xuất được đáp án đó. Kiểm thử khoa học cần actual output tính từ input, còn expected output ở oracle độc lập; thay đầu vào phải làm kết quả thay đổi có lý do.

Không nên gọi toàn bộ KG là 'đã kiểm chứng'. Cần phân biệt kiểm tra cú pháp, ràng buộc schema, hỗ trợ từ nguồn và xác nhận nghiệp vụ. Một phát biểu đúng là được chép từ log không đồng nghĩa phát biểu đó là giới hạn vận hành có hiệu lực.

Ví dụ cụ thể: D001 giữ P ≤ 168 kW, gồm bằng ngưỡng; log/spec có 173 kW và margin 0. Phải giữ nguồn và vai trò riêng, không tự suy margin 5 kW, không tự chọn giá trị mới hơn làm chính sách. Thiếu scope/version/effective interval thì trả lời cần thể hiện giới hạn này.

Hai nghiên cứu liên quan đã xác minh metadata/abstract từ nguồn sơ cấp trong lượt này:

- Yi et al. (2025), *Domain ontology to integrate building-integrated photovoltaic, battery energy storage, and building energy flexibility information for explicable operation and maintenance*: ontology và suy luận phục vụ tích hợp thông tin O&M. DOI: https://doi.org/10.1016/j.compind.2025.104250
- Stefan et al. (2026), *Ontology-Based Energy Management for Hybrid Energy Storage Systems: Enhancing Interoperability and Optimisation*: EMS4HESS dùng PECO để hỗ trợ tương tác ngữ nghĩa trong quản lý năng lượng. Nguồn tác giả: https://publications.ait.ac.at/en/publications/ontology-based-energy-management-for-hybrid-energy-storage-system/

Hai nguồn này cho thấy ontology cho năng lượng đã có tiền lệ. Đây không phải systematic literature review và chưa chứng minh novelty của dự án. Đóng góp nên được đặt ở một cơ chế xử lý/truy vết cụ thể và lợi ích được đo bằng đối chứng.

## 5. Hướng tiếp tục được khuyến nghị

Giữ hướng rộng: ontology và suy luận có truy vết cho Digital Twin–EMS PV–BESS–EVCS. Ưu tiên một luồng hoàn chỉnh chạy được trước khi mở rộng số CQ, luật, database hoặc agent.

Luồng đầu tiên đề xuất: một observation/proposal → asset và quantity đã xác nhận → kiểm tra đơn vị và thời gian → xác định policy có hiệu lực → đánh giá một điều kiện giới hạn → trả kết luận cùng evidence hoặc lý do chưa đủ dữ liệu.

Ca kiểm thử phải có đủ dữ liệu hợp lệ, thiếu mapping, sai đơn vị, dữ liệu hết hạn, nằm đúng ngưỡng, vượt ngưỡng và thiếu policy scope. Đây là ca đề xuất, không phải hiện trạng đã triển khai. Có thể hoàn thành luồng ở chế độ đọc log/observe-only trước khi nối điều khiển.

Ba nhóm đầu vào cần đóng với DT/Control: (1) signal/topology/unit/sign/time crosswalk; (2) policy/config version, scope, validity và nguồn gốc cap; (3) thiếu/stale/unavailable và quy tắc ưu tiên/fallback. Đã có checklist trong `experiments/DT_BASELINE_REPORT/reports/dt_followup.md`.

Hybrid/VKG trong báo cáo v1.1 là đề xuất chưa triển khai. Không nên coi tỷ lệ triples của log là bằng chứng riêng rằng cần thêm TimescaleDB, Ontop và Fuseki ngay. Hãy đo thời gian nạp/query, bộ nhớ và yêu cầu cập nhật trước; có thể tách view authoring ontology khỏi dữ liệu log để giảm tải công cụ soạn thảo.

## 6. Project 3 có thể khai thác nền hiện có như thế nào

Nếu Project 3 giữ yêu cầu LLM + KG, đề xuất một phạm vi riêng sử dụng miền và dữ liệu của nghiên cứu hiện tại:

**Hỏi đáp có truy vết bằng chứng cho hệ thống PV–BESS–EVCS bằng mô hình ngôn ngữ lớn và đồ thị tri thức.**

Mục tiêu: giúp người dùng hỏi thiết bị/thông số/nguồn gốc/điều kiện dữ liệu và giải thích một tập nhỏ kết quả kiểm tra. Hệ thống phân biệt câu trả lời đủ căn cứ với incomplete/unknown. Chọn 4–6 dạng câu hỏi, một site, corpus/log cố định, một LLM và truy vấn SPARQL có kiểm soát. Không yêu cầu hoàn tất toàn bộ SOE/MILP/MPC của hướng rộng.

Vai trò LLM: hiểu câu hỏi, trích tham số/chọn query và diễn đạt kết quả. Vai trò KG/query/validator: truy xuất bằng chứng và tính kiểm tra rõ nghĩa. LLM không tự đặt giới hạn thiết bị hoặc suy dữ liệu còn thiếu. Có thể dùng template-query trước rồi đánh giá text-to-SPARQL nếu cần. GraphRAG là lựa chọn bổ sung khi cần lấy cả văn bản nguồn gắn với graph, chưa phải điều kiện bắt buộc.

Câu hỏi nghiên cứu đề xuất: với cùng LLM và nguồn thông tin, truy vấn KG kèm provenance và kiểm tra điều kiện có cải thiện độ đúng, độ hỗ trợ của bằng chứng và khả năng từ chối câu không đủ dữ liệu so với text RAG không?

So sánh tối thiểu: LLM trực tiếp; text RAG; LLM+KG; LLM+KG kèm kiểm tra scope/time/evidence. Các hệ thống retrieval dùng cùng nguồn và ngân sách context hợp lý. Dữ liệu chuẩn do người có hiểu biết miền duyệt, không lấy câu trả lời của LLM làm đáp án mặc định. Tách theo mẫu câu hỏi và tình huống, không chỉ chia ngẫu nhiên các dòng của 20 cycle.

Đo answer correctness, evidence support, trả lời quá mức khi thiếu dữ liệu, abstention đúng, query success, latency và API tokens/cost. Với bộ nhỏ, ưu tiên metric theo cấu trúc và chấm bằng rubric; LLM judge chỉ là bổ sung.

Tính học thuật nằm ở thiết kế câu hỏi, mô hình bằng chứng, xử lý thiếu dữ liệu và thí nghiệm đối chứng. Chưa cần huấn luyện LLM. Bộ log 20 cycle đủ hữu ích cho prototype nhưng chưa đủ đại diện cho nhiều điều kiện vận hành; các ca synthetic bổ sung phải gắn nhãn và báo cáo riêng.

## 7. Bước tiếp theo

1. Chọn một use case có dữ liệu đầu vào và đáp án chuẩn; dùng 27 CQ làm bản đồ, không coi tất cả là deliverable ngay.
2. Đóng các gap cần thiết cho riêng use case đó với DT/Control.
3. Tính kết quả từ input-only graph, giữ oracle ngoài graph được truy vấn; kiểm tra bằng mutation và ca biên.
4. Chạy được truy vấn/validator và lưu trace trước khi thêm lớp LLM.
5. Tạo tập đánh giá độc lập, chạy baseline/ablation rồi viết kết luận theo kết quả thực.

Các thay đổi scope ở đây là khuyến nghị cho người dùng và giảng viên xem xét; không sửa ontology, CORE, policy, source data hay prototype.

## 8. Kiểm tra độc lập nhánh prototype

Terra Ultra đọc mã hiện hành và đối chiếu quick review ngày 17/09; leader đọc lại query mẫu, harness, shapes và rule header để xác nhận phát hiện chính. Không rerun suite prototype, không sửa code.

- 27 query yêu cầu SyntheticFixture/CqAnswerEnvelope. Ví dụ `queries/CQ1.1.rq:5` lấy payload từ envelope; `tests/cq_harness.py:473` gán `bindings = payload["expectedBindings"]`. Materializer nạp expected status/bindings vào graph. Điều này chưa đánh giá suy luận từ tiền đề độc lập.
- 27 CQ-specific shapes không có target hoặc liên kết kích hoạt trong nhánh đã đọc; hai shape generic kiểm tra fixture/envelope. `rules/context_policy_rules.ttl:3` ghi rõ là bản mô tả, không phải rule engine.
- P08 real-log replay yêu cầu không có answer envelope rồi trả unknown; chưa phải đánh giá từng CQ trên từng cycle.
- Hàm `overlaps` trong `tests/numerical_reference_adapters.py:32` thiếu nhánh loại interval rỗng. Review hiện hành ghi lỗi biên này; lượt này không chạy lại probe.
- Không tìm thấy sửa chữa chức năng sau quick review trong các file triển khai được kiểm tra. Dấu thời gian file chỉ là bằng chứng hỗ trợ; kết luận chính dựa trên mã hiện hành.

Các hạn chế này thuộc nhánh CQ_ONTOLOGY_PROTOTYPE. Không dùng chúng để phủ nhận sáu BLQ thực thi trên documentary baseline; cũng không dùng sáu BLQ để tuyên bố P09 đã được sửa.
