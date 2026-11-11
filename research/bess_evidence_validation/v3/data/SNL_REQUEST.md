# Mẫu email xin dữ liệu SNL (campaign 2)

**Trạng thái:** chưa gửi. Owner gửi từ email của mình; đính kèm/ghi lại phản hồi vào `v3/data/ACQUISITION_LOG.md`.  
**Người nhận:** `info@batteryarchive.org`  
**Mục đích:** xin CSV đầy đủ (raw) + xác nhận licence cho 3 cell LFP đã có trong `snl_query26_summary.json`.

---

**Subject:** Request for full CSV + licence confirmation — Sandia (SNL) LFP cells, query 26

Dear Battery Archive team,

I am a researcher working on evidence-aware validation of battery degradation claims. I would like to request the complete CSV files (raw per-cycle data, including the periodic capacity checks) for the three Sandia National Laboratories LFP 18650 cells currently exposed through Battery Archive query 26:

- `SNL_18650_LFP_25C_0-100_0.5/1C_a`
- `SNL_18650_LFP_25C_0-100_0.5/2C_a`
- `SNL_18650_LFP_15C_0-100_0.5/1C_a`

Two questions:

1. **Licence and citation:** could you confirm the licence and the required citation for these data? The study page does not state a licence, and I want to record it precisely before using the data.
2. **Capacity checks:** the study description mentions a capacity check of three 0–100% SOC cycles at 0.5C at the start and end of each cycling round. Could you confirm whether the full CSV includes these check cycles as separate rows/segments (and, if so, how they are flagged)?

I will record the SHA-256 of every file I receive, keep the data local, and will not redistribute it. If there is a preferred request form or a data-use agreement, please point me to it.

Thank you very much.

Best regards,
[Name]
[Institution]
[Project: ontology-based evidence validation for battery claims]

---

## Ghi chú nội bộ

- Không dùng dữ liệu trước khi có trả lời licence; nếu không có trả lời trong 2 tuần, ghi "blocked — no licence" và giữ campaign 2 ở trạng thái candidate.
- Nếu nhận được file: ghi `sha256`, `bytes`, `retrieved`, `licence text`, `locator` vào `v3/data/register_v3.csv` và `evidence_tiers.csv`.
