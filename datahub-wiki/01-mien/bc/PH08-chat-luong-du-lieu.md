---
trang: bc/PH08
ten: Chất lượng dữ liệu
phan_he: PH-08
ngu_canh: DataQuality
nguon: D02-03-PH08 FRS (§4.3 đến §4.9, BR-08, ERR-08), D03-02-PH08 SDD (§2 đến §4.1, §8, §13), D03-03-PH08 CSDL (tóm tắt, §1), D03-04-PH08 API, ph08/openapi-dq.yaml, ph08/asyncapi-dq.yaml, gherkin ph08
cap_nhat: 2026-12-01
---

# PH-08 · Chất lượng dữ liệu (bounded context `DataQuality`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH08-frs-chat-luong-du-lieu.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH08-sdd-chat-luong-du-lieu.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH08-csdl-chat-luong-du-lieu.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH08-api-chat-luong-du-lieu.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph08/openapi-dq.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph08/asyncapi-dq.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-08 cho sở ngành tự đo và cải thiện chất lượng dữ liệu theo sáu chiều (đầy đủ, chính xác, nhất quán, kịp thời, duy nhất, hợp lệ). Phân hệ khai báo đối tượng đo, soạn bộ quy tắc có phiên bản và duyệt, đo theo lô hoặc tăng dần, chấm điểm có trọng số, lưu bản ghi lỗi theo dấu vân tay mà không lưu giá trị nhạy cảm, giao phiếu khắc phục có SLA, cảnh báo và báo cáo kỳ, báo cáo năm chính thức. Ngoài ra nó có dịch vụ kiểm tra trực tuyến cho luồng PH-04 và cổng chất lượng đầu vào cho PH-06. PH-08 chỉ đọc dữ liệu được đo, không bao giờ sửa (BR-08-004).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 3.0 Dữ liệu dùng chung |
| DU | `dh-data` (hai hồ sơ triển khai `api` và `worker` cùng một ảnh) |
| Module Modulith, package | `dq`, `vn.datahub.data.dq` |
| Schema | `ph08_dq` (35 bảng gồm `shedlock`, RLS bắt buộc) |
| Nhóm REST | `/api/dq/v1` |
| Miền topic | `{tenant}.dq.{thực-thể}.{sự-kiện}.v1` |
| Đợt | Đợt 3 |
| Quy mô | 61 FR, 35 BR, EN-08-01…33, API-08-001…132, 14 EVT (EVT-08-01…14) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Miền chất lượng | `QualityDomain` (`dq_domain`, EN-08-01) | Nhóm nghiệp vụ gom đối tượng đo và giao trách nhiệm | Domain dữ liệu chủ PH-06 |
| Đối tượng đo | `Asset` (`dq_asset`, EN-08-02) | Tập dữ liệu được đo: domain PH-06, danh mục PH-07, bảng HTTT, loại bản tin | Tài sản CNTT |
| Phần tử dữ liệu trọng yếu (CDE) | `dq_asset_field` (EN-08-03) | Trường mà sai sót gây hậu quả lớn; bắt buộc có quy tắc | Thuộc tính PH-06 |
| Bộ quy tắc, phiên bản | `RuleSet`, `dq_rule_set_version` (EN-08-06, 07) | Tập quy tắc áp cho một đối tượng, có phiên bản và duyệt | Bộ quy tắc đối sánh PH-06 |
| Quy tắc | `Rule` (`dq_rule`, EN-08-08) | Một phép kiểm tra gắn một chiều, một toán tử, một mức nghiêm trọng | Quy tắc OPA |
| Lần đo | `ScanJob` (`dq_scan_job`, EN-08-12) | Một lượt áp bộ quy tắc lên đối tượng; `FULL`, `SAMPLE`, tăng dần, `VERIFY` | Job đối sánh PH-06 |
| Ảnh chụp điểm | `ScoreSnapshot` (`dq_score_snapshot`, EN-08-15) | Điểm tổng và điểm từng chiều của một lần đo, bất biến (BR-08-009) | Báo cáo |
| Bản ghi lỗi | `Finding` (`dq_finding`, EN-08-17) | Một bản ghi vi phạm một quy tắc, nhận diện bằng dấu vân tay | Lỗi hệ thống ERR |
| Dấu vân tay | `fingerprint` | `HMAC-SHA256(khóa tenant, tenantId, assetCode, ruleCode, recordKey)` (BR-08-013) | Băm nội dung |
| Ngoại lệ chấp nhận | `Waiver` (`dq_waiver`, EN-08-18) | Cho phép một nhóm lỗi không tính vào điểm, hạn ≤ 180 ngày (BR-08-021) | Đồng ý của chủ thể PH-09 |
| Phiếu khắc phục | `Issue` (`dq_issue`, EN-08-19) | Việc giao tổ chức chủ quản sửa một nhóm lỗi, có SLA | Phiếu hỗ trợ |
| Kiểm tra trực tuyến | `InlineCheckApi`, `POST /checks:evaluate` | Đánh giá một bản ghi tức thời; `STRICT` hoặc `ADVISORY`, `FAIL_OPEN` hoặc `FAIL_CLOSED` | Đo lô |
| Đẩy xuống | SQL pushdown (`compile`) | Dịch quy tắc tập hợp thành SQL chạy tại CSDL được đo | Kéo dữ liệu về |
| Khung nhìn hợp đồng | `ph06_mdm.v_dq_{domain}` | Khung nhìn chỉ đọc PH-06 cấp riêng cho PH-08, ổn định theo phiên bản mô hình | Bảng vật lý của PH-06 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt **chín aggregate**, mỗi aggregate một lối ghi.

| Aggregate (gốc) | Thực thể, value object bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `QualityDomain` | `dq_domain` (EN-08-01) | Có tổ chức chủ quản và cán bộ phụ trách (ERR-08-008) | `If-Match` |
| `Asset` | `dq_asset` (EN-08-02), `dq_asset_field` CDE (EN-08-03); hồ sơ `dq_profile_run`, `dq_profile_column` (EN-08-04, 05) | Có ít nhất một CDE mới `ACTIVE` (BR-08-031); không đăng ký schema `ph{nn}_*` làm nguồn (BR-08-005); mã duy nhất trong tenant | `AssetService`, ràng buộc `uq_`; `If-Match` |
| `RuleSet` | `dq_rule_set` (EN-08-06), `dq_rule_set_version` (EN-08-07), `dq_rule` (EN-08-08); mẫu `dq_rule_template` (EN-08-09) | Một bản `ACTIVE` và một bản nháp (BR-08-006); sửa nháp xóa dấu chạy thử; bốn mắt kích hoạt (BR-08-007); `UNIQUE_*`, `CROSS_ENTITY`, `EQ_SOURCE`, `SQL_PREDICATE` chỉ chạy lô (BR-08-017) | Chỉ mục duy nhất từng phần; `VersionLifecycle` |
| `WeightConfig` | `dq_weight_config` (EN-08-10) | Tổng trọng số bằng 1 dung sai 0,001 (BR-08-002); đổi trọng số không hồi tố (BR-08-008) | `CHECK` ở DDL; bốn mắt |
| `ScanJob` | `dq_scan_task` (EN-08-13), `dq_rule_result` (EN-08-14), `ScoreSnapshot` (EN-08-15), `dq_score_dimension` (EN-08-16); điểm hiện hành `dq_score_current` (EN-08-32) | Mỗi đối tượng tối đa một lần `QUEUED` hoặc `RUNNING` (BR-08-020); ghim phiên bản quy tắc và trọng số; `sample_seed` 64 bit (BR-08-019); ảnh chụp bất biến (BR-08-009); truy vấn nguồn chỉ `SELECT`, hết hạn 15 phút (BR-08-025) | Khóa tư vấn theo đối tượng trong `ScanPlanner`; trigger cấm `UPDATE` ảnh chụp |
| `Finding` | `dq_finding` (EN-08-17) | Không lưu giá trị gốc `SENSITIVE` (BR-08-012, `ck_dq_finding_no_raw`); chỉ `RESOLVED` khi lần đo có phủ quy tắc và bản ghi (BR-08-034) | Chỉ `FindingWriter` ghi |
| `Waiver` | `dq_waiver` (EN-08-18), `dq_waiver_item` (EN-08-33) | Hạn ≤ 180 ngày, phạm vi không rỗng, bốn mắt (BR-08-021, 007) | `ApprovalService` |
| `Issue` | `dq_issue` (EN-08-19), `dq_issue_activity` (EN-08-20) | Chủ quản không tự xác nhận; `VERIFIED` chỉ do lần đo `VERIFY` sạch hoặc DS (BR-08-014); SLA theo mức (BR-08-015) | `IssueStateMachine`, `VerifyScanTrigger` |
| `Report` | `dq_report` (EN-08-23), `dq_report_subscription` (EN-08-24) | `PUBLISHED` bất biến, sửa bằng thu hồi và thay thế (BR-08-009); có khuyến nghị (BR-08-011); báo cáo năm đủ lần đo `FULL` (BR-08-010) | `ReportWorkflow`, `ck_dq_report_annual_full` |
| `AlertRule` | `dq_alert_rule` (EN-08-21), `dq_alert` (EN-08-22) | Một cảnh báo chưa `RESOLVED` cho mỗi quy tắc và đối tượng; nhắc ≥ 4 giờ, tắt tiếng ≤ 7 ngày (BR-08-029) | `AlertService` |

: Aggregate của PH-08

Thống kê trực tuyến `dq_inline_stat` (EN-08-25) và bộ đệm tăng dần `dq_incremental_buffer` (EN-08-31) là dữ liệu vận hành, không phải aggregate.

```mermaid
classDiagram
  class QualityDomain
  class Asset
  class RuleSet
  class WeightConfig
  class ScanJob
  class Finding
  class Waiver
  class Issue
  class Report
  QualityDomain "1" ..> "*" Asset : domainCode
  Asset "1" ..> "*" RuleSet : assetCode
  Asset "1" ..> "*" ScanJob : assetCode
  ScanJob ..> RuleSet : ghim phiên bản
  ScanJob ..> WeightConfig : ghim trọng số
  Finding "*" ..> "0..1" Waiver : waiverId
  Finding "*" ..> "0..1" Issue : issueCode
  Report "*" ..> "*" ScanJob : đại diện ảnh chụp
```

Hình cho thấy `ScanJob` là trục giữa: nó ghim phiên bản quy tắc và trọng số đã dùng nên điểm quá khứ không đổi, còn `Finding` nối với quy tắc chứ không với phiên bản nên dấu vân tay bền qua các phiên bản.

### 3.2. Vòng đời

Lần đo là máy trạng thái chính (FRS §4.4).

```mermaid
stateDiagram-v2
  [*] --> QUEUED: lịch, thủ công, sự kiện, năm, kiểm chứng
  QUEUED --> RUNNING: có bộ thực thi rảnh trong cửa sổ giờ
  QUEUED --> CANCELLED: hủy, quá hạn chờ
  RUNNING --> SUCCEEDED: mọi quy tắc PASSED hoặc FAILED
  RUNNING --> PARTIAL: có quy tắc SKIPPED, ERROR hoặc tác vụ lỗi
  RUNNING --> FAILED: nguồn không khả dụng, quá thời gian
  RUNNING --> CANCELLED: hủy
  FAILED --> QUEUED: chạy lại thành lần đo mới
```

`FAILED` do nguồn không khả dụng hoặc độ phủ dưới `08.scan.min-coverage` (ERR-08-105, 106) và không bịa điểm. Phiếu khắc phục (FRS) đi như sau.

```mermaid
stateDiagram-v2
  [*] --> OPEN: DS mở, tự mở theo ngưỡng
  OPEN --> ASSIGNED: giao tổ chức chủ quản
  ASSIGNED --> IN_PROGRESS: DO nhận việc
  ASSIGNED --> REJECTED: DO từ chối kèm lý do
  REJECTED --> ASSIGNED: DS giao lại, chuyển
  IN_PROGRESS --> FIXED: DO báo đã sửa, ghi chú ≥ 20 ký tự
  FIXED --> VERIFIED: đo kiểm chứng sạch
  FIXED --> REOPENED: đo kiểm chứng còn lỗi
  REOPENED --> IN_PROGRESS: DO nhận lại
  OPEN --> CANCELLED: DS hủy
```

Chủ quản không tự xác nhận; `VERIFIED` chỉ đến từ lần đo `VERIFY` sạch hoặc DS có lý do (ERR-08-035). Các máy còn lại ở FRS:

| Đối tượng | Chuyển trạng thái | Nguồn |
|---|---|---|
| Phiên bản bộ quy tắc | `DRAFT` → `PENDING_APPROVAL` (đã chạy thử đúng nội dung, ERR-08-053) → `ACTIVE` hoặc `APPROVED` (hiệu lực tương lai) → `SUPERSEDED` hoặc `RETIRED` | FRS §4.3 |
| Bản ghi lỗi | `OPEN` → `IN_REMEDIATION`, `WAIVED`, `RESOLVED`; `RESOLVED` → `OPEN` khi xuất hiện lại (`reopenCount` tăng) | FRS §4.5 |
| Ngoại lệ | `PENDING_APPROVAL` → `ACTIVE` hoặc `REJECTED`; `ACTIVE` → `EXPIRED`, `REVOKED` | FRS §4.6 |
| Báo cáo | `DRAFT` → `IN_REVIEW` → `PUBLISHED` → `WITHDRAWN` | FRS §4.8 |
| Cảnh báo | `FIRING` → `ACKNOWLEDGED`, `SILENCED`, `RESOLVED` | FRS §4.9 |

: Máy trạng thái khác của PH-08

Mỗi chuyển hiện thực bằng `UPDATE … WHERE status = :expected` và trả ERR-08-006 khi trạng thái đã đổi (SDD §8.1).

### 3.3. Value object và kiểu chuẩn

| Value object | Ghi chú |
|---|---|
| Chiều chất lượng | Sáu chiều `COMPLETENESS`, `VALIDITY`, `ACCURACY`, `CONSISTENCY`, `TIMELINESS`, `UNIQUENESS` (FRS, bảng chiều và toán tử); trọng số tổng 1 (BR-08-002) |
| Mức nghiêm trọng | `CRITICAL`, `MAJOR`, `MINOR`; chi phối SLA 5, 15, 30 ngày làm việc (BR-08-015, giả định) và kết luận trực tuyến (BR-08-016) |
| Điểm và kết luận | Điểm chiều `POOLED` loại `SKIPPED`, `ERROR`, `WAIVED` khỏi mẫu số (BR-08-022); `PASS` ≥ 80, `WARN` ≥ 70, còn lại `FAIL` (BR-08-023) |
| Dấu vân tay | HMAC với khóa riêng của tenant ở OpenBao (`dh-{tenant}-dq-hmac`) |
| Chế độ trực tuyến | `STRICT`, `ADVISORY`; `FAIL_OPEN` trả `PASS` kèm cờ `degraded`, `FAIL_CLOSED` trả `503` hoặc `504` (BR-08-016, 018) |
| Biểu thức quy tắc | CEL (`cel-java`, không vòng lặp, giới hạn chi phí) hoặc vị từ SQL qua danh sách cho phép (ERR-08-019, 020) |
| Mẫu tái lập | Seed 64 bit trên lần đo (BR-08-019) |

Kiểu chuẩn T-* ở D00-01 §5; mã nghiệp vụ như `reportCode` có dạng `BC-DQ-yyyy-kỳ-Ttt` (SDD §4.14).

## 4. Hành vi

### 4.1. Lệnh

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR) |
|---|---|---|---|---|---|
| Khai báo miền chất lượng | API-08-002 | `QualityDomain` | chủ quản hợp lệ | không | ERR-08-002, 008 |
| Đăng ký, kích hoạt đối tượng đo | API-08-006, API-08-009 | `Asset` | BR-08-005, 031 | không | ERR-08-009, 010, 011, 012 |
| Khai báo trường và CDE | API-08-014 | `Asset` | BR-08-031 | không | ERR-08-014, 047 |
| Chạy hồ sơ dữ liệu | API-08-019 | `Asset` | BR-08-012, 025 | không | ERR-08-028 |
| Thêm quy tắc vào bản nháp | API-08-031 | `RuleSet` | BR-08-003, 006, 017 | không | ERR-08-015, 016, 017, 018, 019, 020 |
| Chạy thử bản nháp | API-08-037 | `RuleSet` | BR-08-006 | không | ERR-08-031 |
| Gửi duyệt, duyệt, kích hoạt phiên bản | API-08-038, API-08-039, API-08-041 | `RuleSet` | BR-08-006, 007 | EVT-08-01 khi kích hoạt | ERR-08-005, 021, 053 |
| Tạo, duyệt cấu hình trọng số | API-08-048, API-08-051 | `WeightConfig` | BR-08-002, 007, 008 | không | ERR-08-023, 024, 005 |
| Chạy đo theo yêu cầu | API-08-059 | `ScanJob` | BR-08-020, 025, 019 | EVT-08-02 hoặc EVT-08-03 khi xong; EVT-08-04, 05, 06 theo kết quả | ERR-08-027, 028, 030, 052 |
| Hủy, chạy lại lần đo | API-08-062, API-08-063 | `ScanJob` | BR-08-020 | EVT-08-03 | ERR-08-006 |
| Kiểm tra trực tuyến | API-08-068, API-08-069 | không ghi aggregate (thống kê) | BR-08-016, 017, 018 | EVT-08-13 (gộp theo phút) | ERR-08-101, 102, 103, 104 |
| Đề nghị, duyệt ngoại lệ | API-08-079, API-08-081 | `Waiver` | BR-08-021, 007 | EVT-08-10 | ERR-08-033, 005 |
| Mở phiếu khắc phục | API-08-084 | `Issue` | BR-08-015, 035 | EVT-08-07 | ERR-08-034, 008 |
| Báo đã sửa, xác nhận | API-08-090, API-08-091 | `Issue` | BR-08-014 | EVT-08-08, EVT-08-09 | ERR-08-035, 036 |
| Chuyển lỗi bản ghi vàng sang steward PH-06 | API-08-095 | `Issue` | gọi API-06-126 | EVT-08-08 | ERR-08-051 |
| Tạo, duyệt, công bố báo cáo | API-08-107, API-08-111, API-08-112 | `Report` | BR-08-009, 010, 011 | EVT-08-11, EVT-08-14 | ERR-08-038, 039, 040, 056 |
| Ký số báo cáo | API-08-118 | `Report` | BR-08-009 | không | ERR-08-048 |
| Xuất bản ghi lỗi có duyệt | API-08-075, API-08-076 | `Finding` | BR-08-027, 012 | không | ERR-08-041 |
| Quy tắc cảnh báo, xác nhận, tắt tiếng | API-08-099, API-08-102, API-08-103 | `AlertRule` | BR-08-029 | EVT-08-12 | ERR-08-037 |

: Lệnh chính của PH-08 (đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md))

### 4.2. Truy vấn và mô hình đọc

Có 50 truy vấn GET. Mô hình đọc: thẻ điểm theo đối tượng, miền, tổ chức (`dq_score_current`, FR-08-050, 051), xu hướng so kỳ trước (dải ±1,0 điểm, BR-08-024), tìm và xem bản ghi lỗi có che theo phân loại PH-09, thống kê kiểm tra trực tuyến (`dq_inline_stat`). Bản sao chỉ đọc giữ từ BC khác: phân loại trường từ PH-09 (đệm ≤ 60 giây, xóa khi nhận EVT-09-01, dự phòng 5 phút, không có thì coi `SENSITIVE`), ảnh chụp danh mục PH-07 qua bộ đệm Valkey. Giao diện Java cho module khác: `InlineCheckApi`, `ScoreReadApi`, `AssetLookupApi`. DO chỉ thấy dữ liệu của tổ chức mình, VW chỉ thấy số tổng hợp (BR-08-026).

### 4.3. Sự kiện miền

Ghi bằng outbox cùng giao dịch; thứ tự theo đối tượng giữ nhờ khóa thông điệp `aggregate_id`; topic 3 phân vùng. Sự kiện lỗi gộp theo lần đo, không phát theo từng lỗi.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-08-01 | `{tenant}.dq.ruleset.activated.v1` | Phiên bản bộ quy tắc `ACTIVE` | `aggregate_id` (đối tượng) | `dq-inline` (bộ đệm), PH-13 |
| EVT-08-02 | `{tenant}.dq.scan.completed.v1` | Lần đo `SUCCEEDED` hoặc `PARTIAL` | `aggregate_id` | PH-13, PH-18 |
| EVT-08-03 | `{tenant}.dq.scan.failed.v1` | Lần đo `FAILED` | `aggregate_id` | PH-13, PH-18 |
| EVT-08-04 | `{tenant}.dq.score.degraded.v1` | Điểm giảm ≥ 5,0 (BR-08-024) | `aggregate_id` | PH-13 |
| EVT-08-05 | `{tenant}.dq.score.threshold-breached.v1` | Kết luận thành `FAIL` hoặc dưới ngưỡng cảnh báo | `aggregate_id` | PH-13, PH-16 |
| EVT-08-06 | `{tenant}.dq.finding.opened.v1` | Lần đo có lỗi mới (gộp) | `aggregate_id` | PH-13 |
| EVT-08-07 | `{tenant}.dq.issue.created.v1` | Mở phiếu | `aggregate_id` | PH-13 (Việc của tôi) |
| EVT-08-08 | `{tenant}.dq.issue.status-changed.v1` | Phiếu đổi trạng thái, quá hạn, leo thang | `aggregate_id` | PH-13 |
| EVT-08-09 | `{tenant}.dq.issue.verified.v1` | Phiếu `VERIFIED` | `aggregate_id` | PH-13, PH-16 |
| EVT-08-10 | `{tenant}.dq.waiver.approved.v1` | Ngoại lệ `ACTIVE` | `aggregate_id` | PH-13 |
| EVT-08-11 | `{tenant}.dq.report.published.v1` | Báo cáo `PUBLISHED` hoặc `WITHDRAWN` | `aggregate_id` | PH-13, PH-16 |
| EVT-08-12 | `{tenant}.dq.alert.fired.v1` | Cảnh báo `FIRING` hoặc `RESOLVED` | `aggregate_id` | PH-13 (kênh thông báo) |
| EVT-08-13 | `{tenant}.dq.check.failed.v1` | Phút có kết luận `FAIL` trực tuyến (gộp theo phút, đối tượng, bên gọi) | `aggregate_id` | PH-13, PH-04 |
| EVT-08-14 | `{tenant}.dq.kpi.published.v1` | Ảnh chụp đầy đủ mới, báo cáo công bố, chỉ số phiếu hằng ngày | `aggregate_id` | PH-16 |

: Sự kiện miền của PH-08

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-06-01…04 (PH-06) | Gom `goldenId` đổi vào `dq_incremental_buffer` cho lần đo tăng dần (FR-08-025) | Chống trùng `ce_id` qua `inbox_event`; lần đo tăng dần không thay ảnh chụp đầy đủ, vượt 100.000 khóa thì chờ `FULL` (BR-08-033) |
| EVT-06-10 (PH-06) | Kiểm lại tương thích đối tượng `MDM_DOMAIN` với mô hình mới | Khung nhìn hợp đồng ổn định theo phiên bản mô hình |
| EVT-07-03, EVT-07-05 (PH-07) | Vô hiệu bộ đệm danh mục, xếp lần đo tăng dần cho đối tượng `RDM_CATALOG` | Danh mục ngừng thì quy tắc hợp lệ `SKIPPED` (ERR-08-108) |
| EVT-07-10 (PH-07) | Chuyển đổi tham chiếu mã ĐVHC trong quy tắc hợp lệ | Chỉ để làm mới bộ đệm và đo lại |
| EVT-09-01 (PH-09) | Xóa bộ đệm phân loại trường | Tránh che lỏng hơn phân loại (BR-08-012) |
| Kết luận `FAIL` có số lỗi `CRITICAL` mới > ngưỡng | Tự mở phiếu gộp theo đối tượng và quy tắc | BR-08-035; ngưỡng mặc định 100, là tham số |

Giả định wiki: cách PH-08 phản ứng với EVT-06-10, EVT-07-10 là suy từ vai trò "bên tiêu thụ" ở AsyncAPI và SDD §2.3; chi tiết lệnh nội bộ cần đối chiếu SDD §4.6, §5.3.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-06 Dữ liệu chủ | Hai chiều | Customer–Supplier; PH-06 định nghĩa `QualityGatePort`, PH-08 hiện thực (đảo phụ thuộc) | Khung nhìn `v_dq_{domain}`, EVT-06-01…04, 10, API-06-126 | Không chu trình: cả hai mũi tên hướng từ `dq` sang `mdm` ở mức mã |
| PH-07 Danh mục | Thượng nguồn | Customer–Supplier (PH-08 là khách) | `RdmLookupApi`, EVT-07-03, 05, 10 | PH-08 không lưu bảng mã (BR-08-003) |
| PH-09 Quyền riêng tư | Thượng nguồn | Customer–Supplier | `ClassificationLookupApi`, `MaskPlanApi`, EVT-09-01 | Che không được lỏng hơn phân loại |
| PH-05 Bộ điều hợp | Thượng nguồn | Customer–Supplier | API thuê kết nối chỉ đọc, API-08-024 | Nguồn HTTT `SOURCE_DATASET` |
| PH-04 Tích hợp | Hạ nguồn | Open Host Service + Published Language | API-08-068 qua Kamelet `dh-dq-check` | Luồng áp `onUnavailable` |
| PH-13 Giám sát, kiểm toán | Hạ nguồn | Published Language | EVT-08-02…14 | Thông báo, kiểm toán, lịch ngày làm việc |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Published Language | EVT-08-05, 09, 11, 14, API-08-122 | KPI chất lượng |
| PH-18 Vận hành | Hạ nguồn | Published Language | EVT-08-02, 03 | Giám sát job |
| PH-12 Định danh, phân quyền | Thượng nguồn | Conformist | scope `dq.check`, `dq.read`, `dq.ingest` | Keycloak, OPA |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`ph08/openapi-dq.yaml`](../../../datahub-docs/03-thiet-ke/api/ph08/openapi-dq.yaml); gốc `/api/dq/v1` (console qua BFF, cổng API cho HTTT và PH-04 bằng token máy, trong cụm `dh-data.dh-data.svc:8080`).
- AsyncAPI: [`ph08/asyncapi-dq.yaml`](../../../datahub-docs/03-thiet-ke/api/ph08/asyncapi-dq.yaml), 14 kênh phát và các kênh nhận EVT-06, EVT-07.
- Dải lỗi ERR-08-001…056 (nghiệp vụ), 101…104 (trực tuyến), 105 trở lên (vận hành, ví dụ ERR-08-105, 106, 107, 108, 112).
- Quy tắc riêng: lệnh tạo nhận `Idempotency-Key` hai tầng (Valkey 24 giờ và ràng buộc CSDL; cùng khóa khác thân trả ERR-08-055); lệnh sửa dùng `If-Match` (ERR-08-004); mọi lệnh ghi cần kiểm toán PH-13 ghi được, không thì ERR-08-054; kiểm tra trực tuyến p95 ≤ 50 ms, lô ≤ 100 bản ghi, bản ghi ≤ 64 KB (ERR-08-101).
- Phân quyền: PERM-08-* (D02-08); DO giới hạn tổ chức mình (BR-08-026).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Bất biến của bộ quy tắc, lần đo và bản ghi lỗi

  @BR-08-002 @FR-08-021
  Kịch bản: Tổng trọng số sáu chiều phải bằng 1
    Biết cấu hình trọng số nháp của tenant T68 có tổng bằng 1,05
    Khi người dùng gửi duyệt cấu hình
    Thì hệ thống trả lỗi ERR-08-023 và cấu hình vẫn là bản nháp

  @BR-08-007 @FR-08-017
  Kịch bản: Người soạn không tự duyệt bộ quy tắc
    Biết phiên bản nháp do "ds01" soạn và gửi duyệt
    Khi chính "ds01" gửi lệnh duyệt
    Thì hệ thống trả lỗi ERR-08-005 và phiên bản vẫn "PENDING_APPROVAL"

  @BR-08-020 @FR-08-024
  Kịch bản: Mỗi đối tượng chỉ có một lần đo đang chạy
    Biết đối tượng "DAN_CU_CITIZEN" đang có một lần đo "RUNNING"
    Khi người dùng gửi lệnh chạy đo theo yêu cầu cho đối tượng đó
    Thì hệ thống trả lỗi ERR-08-028 hoặc xếp hàng theo tham số, không tạo lần đo song song

  @BR-08-012 @FR-08-036
  Kịch bản: Không lưu giá trị gốc của trường nhạy cảm
    Biết trường "soDinhDanh" có phân loại "SENSITIVE" và có 3 bản ghi vi phạm quy tắc đầy đủ
    Khi lần đo kết thúc
    Thì bản ghi lỗi chỉ có băm có khóa, không có giá trị rõ và sự kiện EVT-08-06 chỉ chứa số lượng

  @BR-08-014 @FR-08-044
  Kịch bản: Chủ quản không tự xác nhận phiếu
    Biết phiếu ở trạng thái "FIXED" do cán bộ "do01" báo đã sửa
    Khi chính "do01" gửi lệnh xác nhận
    Thì hệ thống trả lỗi ERR-08-035 và phiếu vẫn "FIXED"

  @BR-08-018 @FR-08-031
  Kịch bản: Phụ thuộc lỗi khi kiểm tra trực tuyến theo chế độ FAIL_OPEN
    Biết đối tượng cấu hình "FAIL_OPEN" và PH-07 không trả lời trong 40 ms
    Khi luồng PH-04 gọi kiểm tra một bản ghi
    Thì kết luận "PASS" kèm cờ "degraded" và không có lỗi nào được chặn
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-04 (Kamelet `dh-dq-check`) → PH-08 `POST /checks:evaluate` | Pact HTTP | Tiêu đề `dh-dq-verdict`, `dh-dq-violations` đúng; p95 ≤ 50 ms |
| PH-06 → PH-08 (`QualityGatePort`) | Spring Modulith test | `FAIL` thì ứng viên `REJECTED` mã `DQ_GATE`; không có chu trình |
| PH-08 → PH-06 (API-06-126) | Pact HTTP | Mục `DQ_FINDING` tạo đúng, scope `mdm:steward-intake` |
| PH-08 → PH-07 (`RdmLookupApi`) | Spring Modulith test | Chỉ qua `api`, không đọc bảng `rdm` |
| Lược đồ EVT-08-01…14 | Apicurio BACKWARD | Tương thích ngược, không giá trị `SENSITIVE` trong payload |
| Khung nhìn `v_dq_{domain}` | Kiểm thử hợp đồng dữ liệu | Cột ổn định theo phiên bản mô hình PH-06 |

### 7.3. Kịch bản sẵn có

[`05-kiem-thu/test-case/ph08/gherkin/`](../../../datahub-docs/05-kiem-thu/test-case/ph08/gherkin/): 35 tệp TS-08-01…35 và một tệp nghiệm thu người dùng. Tiêu biểu: TS-08-07 (duyệt, kích hoạt bộ quy tắc), TS-08-11 (đo lô, đối chiếu danh mục, ghi lỗi), TS-08-12 (điểm có trọng số), TS-08-15 (kiểm tra trực tuyến), TS-08-21 (đo lại kiểm chứng), TS-08-28 (cô lập tenant), TS-08-30 (dấu vân tay, che giá trị), TS-08-32 (hiệu năng trực tuyến).

## 8. Bắt đầu phát triển

Cây `vn.datahub.data.dq` (SDD §3.1): `api/` (`InlineCheckApi`, `ScoreReadApi`, `AssetLookupApi`, `DqEventSchemas`), `events/` (EVT-08-01…14), `internal/` gồm `catalog`, `profile`, `rule`, `compile`, `scan`, `worker`, `rdm`, `inline`, `score`, `finding`, `remediation`, `alert`, `report`, `ops`, `outbox`. Năm luật ArchUnit riêng (SDD §3.2): chỉ `worker` và `inline` import `compile`; chỉ `worker`, `profile` mở kết nối tới dữ liệu được đo; chỉ `finding` ghi `dq_finding`, chỉ `score` ghi ảnh chụp, chỉ `outbox` ghi `outbox_event`; không chu trình với `mdm`; không đọc bảng vật lý của `rdm`, `mdm`, `privacy`.

Theo mẫu PH-07 (xem [PH-07 mục 8](PH07-danh-muc.md#8-bắt-đầu-phát-triển)): tenant từ JWT, biến phiên RLS đầu mỗi giao dịch, `ETag` + `If-Match`, outbox kiểm toán cùng giao dịch, kiểm thử rò rỉ chéo tenant.

ADR liên quan: ADR-001, 003, 004, 041 (idempotency), 042 (inbox), 053 (ảnh chụp danh mục), 087 theo SDD (vai `dq_reader`). Lộ trình SDD §13.1: M1 lõi đo lô (`catalog`, `rule`, `compile`, `scan`, `worker`, `rdm`, `score`, `finding`) → M2 vòng khép kín (khắc phục, báo cáo, KPI sang PH-16) → M3 trực tuyến và nguồn HTTT → M4 hồ sơ, tăng dần, cảnh báo, ngoại lệ, ký số, so sánh liên tenant.

Task đầu tiên (D04-03): TK-SPEC-08-001 gói đặc tả, TK-SPEC-08-002 khóa hợp đồng, TK-DB-08-001 khung schema, TK-DB-08-002 bảng `dq_domain` đến `dq_profile_column`, TK-DB-08-003 bảng quy tắc, TK-DB-08-004 bảng lần đo; rồi lane BE (`grep "TK-BE-08-"`). Cổng CI-1…9 áp dụng; Testcontainers cần PostgreSQL có RLS, Valkey, Kafka; kiểm thử hiệu năng k6 cho NFR-08-001, 002.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: nhận xét về cách phản ứng với EVT-06-10 và EVT-07-10 (mục 4.4) và khóa phân vùng `aggregate_id` (mục 4.3) suy từ AsyncAPI và SDD §8.2.
- Giả định của tài liệu gốc (giữ nguyên): SLA phiếu 5, 15, 30 ngày làm việc và lịch ngày làm việc tạm tính thứ Bảy, Chủ nhật nghỉ cho tới khi PH-13 cấp lịch (BR-08-015, Q08-04).
- Lệch: SDD §8.1 liệt kê chuyển trạng thái bản ghi lỗi `OPEN` → `IN_REMEDIATION`, `RESOLVED` và không nêu `WAIVED`, trong khi FRS §4.5 có `WAIVED` và quay lại `OPEN`; trang này theo FRS.
- Lệch: FRS §4.3 cho `PENDING_APPROVAL` chuyển `ACTIVE` hoặc `APPROVED` tùy `effectiveFrom`, SDD §8.1 ghi gộp "`ACTIVE` hoặc `APPROVED`"; không mâu thuẫn nhưng cần cài đủ nhánh `APPROVED → ACTIVE` bằng lịch.
- Điểm cần làm rõ: PH-08 đọc khung nhìn `ph06_mdm.v_dq_{domain}` ở CSDL, trong khi SAD §7.3 cấm đọc chéo CSDL; tài liệu gốc xem đó là khung nhìn hợp đồng chỉ đọc qua vai `dq_reader` trên bản sao (ADR 087, Q08-08, BR-08-004, BR-08-005). Wiki giữ đúng cách gọi này và nhắc rằng đó là ngoại lệ có chủ đích, không phải mẫu tổng quát.
