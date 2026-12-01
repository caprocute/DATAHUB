---
trang: bc/PH06
ten: Dữ liệu chủ
phan_he: PH-06
ngu_canh: MasterData
nguon: D02-03-PH06 FRS (§4.3 đến §4.6, §9, Phụ lục A), D03-02-PH06 SDD (§2 đến §4, §8, §12, §13), D03-03-PH06 CSDL (§1.6, §3), D03-04-PH06 API, ph06/openapi-mdm.yaml, ph06/asyncapi-mdm.yaml, D05-02-PH06 và gherkin ph06, D02-08 (PERM-06)
cap_nhat: 2026-12-01
---

# PH-06 · Dữ liệu chủ (bounded context `MasterData`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH06-frs-du-lieu-chu.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH06-sdd-du-lieu-chu.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH06-csdl-du-lieu-chu.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH06-api-du-lieu-chu.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph06/openapi-mdm.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph06/asyncapi-mdm.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-06 giữ một **bản ghi vàng** (golden record) duy nhất cho mỗi công dân, tổ chức, địa chỉ và nối nó với bản ghi của từng hệ thống nguồn bằng liên kết chéo. Phân hệ nạp bản ghi ứng viên từ nhiều kênh, chuẩn hóa, đối sánh (xác định, xác suất), để người quản lý dữ liệu xử lý ca nghi ngờ, rồi chọn giá trị thuộc tính thắng theo quy tắc sống sót. Dữ liệu là dữ liệu cá nhân nên che, mã hóa, ghi vết và duyệt bốn mắt là một phần của mô hình, không phải tính năng thêm.

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 3.0 Dữ liệu dùng chung |
| DU | `dh-data` (cùng PH-07, PH-08, PH-09) |
| Module Modulith, package | `mdm`, `vn.datahub.data.mdm` |
| Schema | `ph06_mdm` trên `pg-core` (43 bảng) |
| Nhóm REST | `/api/mdm/v1` (và `/internal/...` chỉ trong mạng nội bộ) |
| Miền topic | `{tenant}.mdm.{thực-thể}.{sự-kiện}.v1` |
| Đợt | Đợt 3 (sau PH-07 và PH-09, vì chuẩn hóa cần PH-07, che cần PH-09) |
| Quy mô | 60 FR, 33 BR, API-06-001…126, 15 EVT (EVT-06-01…15) |

Job đối sánh lô `mdm-splink` (Python, Splink 4.x trên DuckDB) chạy thành pod Kubernetes riêng, không phải mã Java của module; nó chỉ đọc bảng staging và chỉ ghi kết quả, không ghi thẳng bản ghi vàng.

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Domain | `mdm_domain`, `DomainModel` | Loại thực thể chủ có mô hình riêng: `CITIZEN`, `ORGANIZATION`, `ADDRESS` | Tenant; miền con DDD của wiki |
| Bản ghi ứng viên | `candidate_record` | Bản ghi về thực thể do một nguồn gửi tới, chưa hoặc đã liên kết bản ghi vàng | Bản ghi vàng |
| Bản ghi vàng | `GoldenRecord`, `goldenId` (UUIDv7) | Bản ghi hợp nhất đại diện duy nhất một thực thể; không bao giờ xóa (BR-06-007) | Danh mục dùng chung của PH-07 |
| Liên kết chéo | `SourceXref` (`source_xref`) | Cặp `(sourceCode, sourceKey)` trỏ tới một `goldenId` | Khóa ngoại CSDL |
| Nguồn | `mdm_source` | HTTT được đăng ký gửi dữ liệu cho một domain, có mức tin cậy 1 đến 5 | HTTT ở PH-01 (nguồn tham chiếu HTTT đó) |
| Thuộc tính thẩm quyền quốc gia | `nationalAuthority` | Thuộc tính mà CSDL quốc gia là chân lý, không sửa tay (BR-06-003, 025) | Thuộc tính nhạy cảm |
| Sống sót thuộc tính | `SurvivorshipRuleSet` | Quy tắc chọn giá trị thắng cho từng thuộc tính khi nguồn khác nhau | Quy tắc đối sánh |
| Hàng đợi người quản lý | `StewardItem` (`steward_item`) | Mục cần người (DS) quyết định khớp hay không khớp | Hàng đợi tin nhắn Kafka |
| Thao tác bản ghi vàng | `GoldenOperation` | Bản ghi một thay đổi tay (hợp nhất, tách, sửa tay, hoàn tác) kèm rủi ro và duyệt | Giao dịch CSDL |
| Ảnh chụp | `golden_history` | Trạng thái đầy đủ trước mỗi thay đổi, ghi cùng giao dịch (BR-06-005) | Bản sao lưu |
| Nguồn gốc thuộc tính | `attribute_lineage` | Giá trị đến từ nguồn nào, lúc nào, theo quy tắc nào (BR-06-009) | Nhật ký kiểm toán PH-13 |
| Resolve | `ResolveService` | Đối sánh trực tuyến một bản ghi, trả `goldenId` hoặc đề xuất vào hàng đợi (API-06-071) | Tra cứu theo ID |
| Mục đích khai thác | tiêu đề `X-Purpose` | Mã mục đích đã được PH-09 chấp thuận; bắt buộc cho mọi lượt đọc (BR-06-026) | Căn cứ pháp lý của PH-09 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt **sáu aggregate**. Ứng viên và job không phải aggregate vì chỉ có một đường ghi (đường nạp, `BatchJobService`).

| Aggregate (gốc) | Thực thể, value object bên trong | Bất biến (BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `DomainModel` (`domain_model`) | `model_attribute` (có `DataClass`, `ClassificationStatus`), `identifier_rule` (EN-06-07); nguồn ưu tiên EN-06-04 đi kèm cấu hình | Mỗi domain đúng một phiên bản `ACTIVE`, `ACTIVE` không sửa (BR-06-017); thuộc tính DLCN phải được PH-09 xác nhận phân loại trước khi kích hoạt, `SENSITIVE` mã hóa envelope (BR-06-016); duyệt khác người đề nghị (BR-06-004) | Một phiên bản; `version`, `If-Match`; trigger CSDL chặn sửa phiên bản `ACTIVE` |
| `MatchRuleSet` (`match_rule_set`, EN-06-10) | `match_rule` (xác định, xác suất, loại trừ), khóa gom nhóm, ngưỡng, `evaluation_report` (EN-06-23) tham chiếu theo `(domain_code, rule_set_version)` | Tự hợp nhất ≥ 0,90 và cao hơn ngưỡng xem xét ít nhất 0,10 (BR-06-020); kích hoạt khi đánh giá ≥ 1.000 cặp đạt precision ≥ 99,9%, recall ≥ 98% (BR-06-021); luật loại trừ khóa định danh khác nhau không tắt được (BR-06-006) | Một phiên bản bộ quy tắc; `If-Match` |
| `SurvivorshipRuleSet` (`survivorship_rule_set`, EN-06-17) | `survivorship_rule` theo thuộc tính; `source_priority` (EN-06-04) | Thứ tự ưu tiên có căn cứ văn bản, DA khác người đề nghị duyệt (BR-06-004); nguồn quốc gia ưu tiên 1 với thuộc tính thẩm quyền (BR-06-003) | Một cấu hình theo domain; `If-Match` |
| `GoldenRecord` (`golden_record`, EN-06-01) | `GoldenAttribute` (`golden_attribute`, EN-06-02, gồm `sourceCode`, `strategy`), `golden_identifier` (băm HMAC, EN-06-28), `SourceXref` (EN-06-03), `golden_history` (EN-06-06), `attribute_lineage` (EN-06-14) | Không xóa, chỉ `MERGED` hoặc `RETIRED` (BR-06-007); ảnh chụp đầy đủ cùng giao dịch, không ghi được thì hủy (BR-06-005); không hợp nhất hai bản có khóa định danh xác định khác nhau (BR-06-006); một `(sourceCode, sourceKey)` chỉ một liên kết hiệu lực (BR-06-018); nguồn lưu ở cấp thuộc tính (BR-06-009); chỉ giữ mã ĐVHC hiện hành (BR-06-033) | Một bản ghi vàng cùng thuộc tính và liên kết; khóa dòng `FOR UPDATE` theo `id` tăng dần, `version` + `If-Match`; chỉ mục `uq_golden_identifier_active`, `uq_source_xref_active` |
| `StewardItem` (`steward_item`, EN-06-05) | Lý do (`reason`), `riskLevel`, `priority`, cặp đối sánh, quyết định | Quyết định cần lý do ≥ 20 ký tự (BR-06-008); không tự hợp nhất, kể cả khi quá tải (BR-06-002); hợp nhất rủi ro cao cần DA khác người quyết định (BR-06-019, ERR-06-005); kết quả máy không ghi đè quyết định người (BR-06-023) | Một mục; mỗi cặp không thứ tự chỉ một mục mở (`uq_steward_item_open_pair`) |
| `GoldenOperation` (`golden_operation`, EN-06-13) | `changeType`, `riskLevel`, `undoOf`, trạng thái duyệt | Hoàn tác trong 90 ngày, quá hạn cần DA (BR-06-024); hoàn tác là thao tác mới, không xóa lịch sử; lý do ≥ 20 ký tự (BR-06-008) | Một thao tác; `operationId` do máy khách sinh (UUID v7) chống gửi lặp; `uq_golden_operation_undo` |

: Aggregate của PH-06

Các aggregate tham chiếu nhau bằng mã hoặc ID, không giữ đối tượng. Mọi thay đổi bản ghi vàng đi qua `GoldenWriter` (luật ArchUnit §3.2 của SDD), nên bất biến BR-06-005 không có đường tắt.

```mermaid
classDiagram
  class DomainModel
  class MatchRuleSet
  class SurvivorshipRuleSet
  class GoldenRecord
  class StewardItem
  class GoldenOperation
  DomainModel "1" ..> "*" GoldenRecord : domainCode
  MatchRuleSet "1" ..> "*" StewardItem : ruleSetVersion
  SurvivorshipRuleSet "1" ..> "*" GoldenRecord : chọn giá trị thắng
  StewardItem "0..1" ..> "0..1" GoldenOperation : operationId
  GoldenOperation "1" ..> "*" GoldenRecord : goldenId
  GoldenRecord "1" *-- "*" GoldenAttribute
  GoldenRecord "1" *-- "*" SourceXref
```

Hình cho thấy chỉ `GoldenRecord` sở hữu thuộc tính và liên kết chéo; các aggregate còn lại chỉ trỏ tới nó bằng `goldenId` hoặc `domainCode`.

### 3.2. Vòng đời

Bản ghi vàng có bốn trạng thái (FRS §4.3; SDD §8.1 ghi nơi kiểm tra).

```mermaid
stateDiagram-v2
  [*] --> ACTIVE: Tạo (NO_MATCH, nạp quốc gia)
  ACTIVE --> LOCKED: Có thao tác chờ duyệt, chủ thể yêu cầu hạn chế
  LOCKED --> ACTIVE: Duyệt xong, từ chối, gỡ hạn chế
  ACTIVE --> MERGED: Bị hợp nhất vào bản khác
  MERGED --> ACTIVE: Tách, hoàn tác hợp nhất
  ACTIVE --> RETIRED: Ngừng, không còn liên kết hiệu lực
  RETIRED --> ACTIVE: Khôi phục có lý do
```

Không có trạng thái xóa. `MERGED` luôn có `mergedInto` trỏ tới bản không `MERGED` và tra cứu trả `200` kèm chuyển hướng; `RETIRED` trả `410` (ERR-06-001). Mỗi chuyển hiện thực bằng `UPDATE … WHERE status = :expected`, số dòng bằng 0 nghĩa là trạng thái đã đổi (ERR-06-006).

Mục hàng đợi (FRS §4.4) có thêm `DEFERRED`, `PENDING_APPROVAL`; sơ đồ dưới rút gọn đường chính.

```mermaid
stateDiagram-v2
  [*] --> OPEN: POSSIBLE_MATCH, xung đột định danh
  OPEN --> ASSIGNED: Nhận việc, phân công
  ASSIGNED --> OPEN: Trả lại, hết hạn giữ 30 phút
  ASSIGNED --> PENDING_APPROVAL: Quyết định MATCH rủi ro cao
  PENDING_APPROVAL --> RESOLVED: DA khác người quyết định duyệt
  PENDING_APPROVAL --> ASSIGNED: DA từ chối
  ASSIGNED --> RESOLVED: MATCH rủi ro thấp, NO_MATCH
  OPEN --> CANCELLED: Dữ liệu đổi, mục lỗi thời
  ASSIGNED --> CANCELLED: Dữ liệu đổi, mục lỗi thời
```

`CANCELLED` là trạng thái cuối (ERR-06-030); `RESOLVED` mở lại được một lần trong 24 giờ khi chưa có thao tác phụ thuộc. Ba máy trạng thái còn lại (ứng viên, job đối sánh, phiên bản mô hình và bộ quy tắc) nằm ở FRS §4.5, §4.6 và mục luồng ứng viên; điểm cần nhớ khi hiện thực nằm ở bảng sau.

| Đối tượng | Điểm chuyển đáng chú ý | Nguồn |
|---|---|---|
| Ứng viên | `RECEIVED` → `NORMALIZED` → `LINKED` hoặc `QUEUED`; `DUPLICATE`, `SUPERSEDED` là cuối; `NORMALIZATION_PENDING` khi PH-07 không khả dụng | FRS, vòng đời bản ghi ứng viên |
| Job đối sánh | `RUNNING` → `AWAITING_CONFIRMATION` khi số cặp `MATCH` > 5% số bản ghi vào (BR-06-022); `APPLYING` → `SUCCEEDED` hoặc `PARTIALLY_SUCCEEDED`; `FAILED` không đổi bản ghi vàng nào | FRS §4.5, SDD §8.1 |
| Mô hình, bộ quy tắc | `DRAFT` → (`TESTING` chỉ với bộ quy tắc) → `PENDING_APPROVAL` → `ACTIVE`; bản trước thành `SUPERSEDED` cùng giao dịch | FRS §4.6, SDD §8.1 |
| Thao tác | `PENDING_APPROVAL` → `APPLIED` hoặc `REJECTED`; `APPLIED` → `UNDONE` | SDD §8.1 |
| Yêu cầu xuất | `PENDING_APPROVAL` → `APPROVED` → `GENERATING` → `READY` → `EXPIRED` (hạn tải 24 giờ) | SDD §8.1 |
| Đồng bộ quốc gia | `RUNNING` → `PAUSED` khi lệch > 5% (BR-06-011), tiếp tục khi DS hoặc DA xác nhận | SDD §8.1 |

: Máy trạng thái khác của PH-06

### 3.3. Value object và kiểu chuẩn

| Value object | Ghi chú |
|---|---|
| `IdentifierType` (`CCCD_12`, `MST_10_13`) | Khóa định danh có cờ `deterministic`; kiểm tra do `IdentifierValidator` (hàm thuần). Số định danh chỉ lưu mã hóa envelope và dạng băm HMAC (`identifier_hash`), khóa HMAC theo tenant cất ở OpenBao. |
| `DataClass`, `ClassificationStatus` | Phân loại thuộc tính theo PH-09 (`PUBLIC`, `SENSITIVE`…); chỉ `CONFIRMED` mới cho kích hoạt mô hình (BR-06-016). |
| Khóa gom nhóm (`blockingKey`) | Chỉ dạng HMAC trong staging; khối > 5.000 bản ghi bị Splink bỏ và ghi `oversizedBlocks`. |
| Điểm và vùng quyết định | `MATCH`, `POSSIBLE_MATCH`, `NO_MATCH`, `CONFLICT`; tính bằng Fellegi–Sunter (`FellegiSunterScorer`), tương đương với Splink trong sai số ≤ 0,01. |
| `RiskLevel` | Do `RiskClassifier` tính theo BR-06-019 (hợp nhất ≥ 3 liên kết, thuộc tính quan trọng khác nhau, điểm < 0,95 vàng–vàng…). |
| Lý do thao tác | Chuỗi ≥ 20 ký tự (BR-06-008), kiểm ở ERR-06-007. |
| `sourceVersion` | Số tăng của nguồn; khóa chống trùng `(sourceCode, sourceKey, sourceVersion)` (BR-06-028, 029). |

Kiểu chuẩn T-* của D00-01 §5 áp dụng cho mã, thời điểm và ID; `goldenId` dùng UUID v7 (D00-01 §5).

## 4. Hành vi

### 4.1. Lệnh

Chọn các lệnh đổi trạng thái aggregate; danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Mọi lệnh tạo nhận `Idempotency-Key`, lệnh sửa và hành động có `If-Match`.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR) |
|---|---|---|---|---|---|
| Nạp ứng viên | API-06-021 | Ứng viên → `GoldenRecord` | BR-06-028, 029, 016 | EVT-06-07 (gộp theo phút), rồi EVT-06-01 hoặc 02 | ERR-06-014, 016, 017, 018, 048 |
| Kích hoạt phiên bản mô hình | API-06-009 | `DomainModel` | BR-06-016, 017, 004 | EVT-06-10 | ERR-06-005, 010, 009, 006 |
| Gửi duyệt, đánh giá bộ quy tắc | API-06-035, API-06-034 | `MatchRuleSet` | BR-06-020, 021 | EVT-06-11 khi duyệt | ERR-06-023, 024, 026 |
| Duyệt ưu tiên nguồn | API-06-020 | `SurvivorshipRuleSet` | BR-06-004 | không | ERR-06-005, 013 |
| Nhận mục hàng đợi | API-06-047 | `StewardItem` | một người một mục | không | ERR-06-027, 028 |
| Quyết định khớp, không khớp, hoãn | API-06-048 | `StewardItem` | BR-06-002, 008, 019, 023 | EVT-06-03 khi hợp nhất | ERR-06-007, 029, 030 |
| Duyệt bốn mắt | API-06-049 | `StewardItem` → `GoldenOperation` | BR-06-019 | EVT-06-03 | ERR-06-005 |
| Sửa tay thuộc tính | API-06-057 | `GoldenRecord` | BR-06-005, 008, 014, 025 | EVT-06-02, EVT-06-15 | ERR-06-004, 007, 031, 035 |
| Hợp nhất thủ công | API-06-058 | `GoldenRecord`, `GoldenOperation` | BR-06-006, 019, 008 | EVT-06-03, EVT-06-14 | ERR-06-029, 031, 005 |
| Tách bản ghi vàng | API-06-059 | `GoldenRecord` | BR-06-005, 018 | EVT-06-04, EVT-06-14 | ERR-06-032, 031 |
| Hoàn tác thao tác | API-06-060 | `GoldenOperation` | BR-06-024, 023 | EVT-06-02, 03 hoặc 04, 06 tùy loại | ERR-06-033, 034 |
| Ngừng, khôi phục | API-06-062, API-06-113 | `GoldenRecord` | BR-06-007, 008 | EVT-06-05, EVT-06-06 | ERR-06-036 |
| Gỡ liên kết chéo | API-06-067 | `GoldenRecord` | BR-06-023, 018 | EVT-06-14 | ERR-06-006 |
| Tạo job đối sánh lô, xác nhận | API-06-042, API-06-106 | `match_job` | BR-06-022 | EVT-06-09 | ERR-06-025, 105 |
| Giải quyết trực tuyến | API-06-071 | đọc, có thể tạo bản ghi vàng | BR-06-026, 010 | EVT-06-01 | ERR-06-037, 039, 021 |
| Đề nghị, chấp thuận xuất | API-06-073, API-06-075 | `export_request` | BR-06-027, 013 | không | ERR-06-038, 042 |
| Tạm dừng đồng bộ quốc gia | API-06-082 | `national_sync_state` | BR-06-011, 032 | EVT-06-13 | ERR-06-107 |
| Xử lý lệch đồng bộ | API-06-084 | `national_discrepancy` | BR-06-025 | EVT-06-12, EVT-06-15 | ERR-06-108 |
| Tiếp nhận yêu cầu chủ thể | API-06-090, API-06-092 | `subject_request` | BR-06-030, 014 | EVT-06-15 khi chuyển sửa tại nguồn | ERR-06-007 |
| Tạo mục từ phát hiện chất lượng | API-06-126 (chỉ PH-08) | `StewardItem` | một mục mở mỗi cặp | EVT-06-08 | ERR-06-014 |

: Lệnh chính của PH-06

### 4.2. Truy vấn và mô hình đọc

Có 38 truy vấn GET. Mô hình đọc quan trọng: tra theo `goldenId` hoặc khóa định danh (API-06-070), tra ID nguồn–vàng hàng loạt (API-06-069), tìm kiếm (API-06-072, dùng `pg_trgm` trên cột bản sao `display_name`, `name_norm`, `birth_year`, `admin_unit_code`), chi tiết bản ghi vàng kèm lịch sử, nguồn gốc, so sánh hai phiên bản. Mọi phản hồi đi qua `MaskingFilter` theo phân loại PH-09 và mục đích `X-Purpose`; không ghi được nhật ký truy cập thì không trả dữ liệu (BR-06-010, ERR-06-039). Chính sách của PH-09 đệm 5 phút, mã ĐVHC của PH-07 đệm Valkey 1 giờ; mất PH-09 thì lui về chính sách chặt nhất, chỉ `PUBLIC`.

### 4.3. Sự kiện miền

Sự kiện không chứa giá trị thuộc tính, chỉ mã, phiên bản, tên thuộc tính đổi, nguồn gây đổi (BR-06-012; ràng buộc `ck_outbox_event_no_value`). Ghi bằng outbox cùng giao dịch, Debezium định tuyến, khóa phân vùng `partition_key` giữ thứ tự theo bản ghi vàng (SDD §8.2). Mỗi topic 3 phân vùng, lưu giữ 7 ngày (AsyncAPI).

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-06-01 | `{tenant}.mdm.golden.created.v1` | Tạo bản ghi vàng | `goldenId` | HTTT đăng ký, PH-08 |
| EVT-06-02 | `{tenant}.mdm.golden.updated.v1` | Thuộc tính, liên kết đổi (đồng bộ, áp lại, sửa tay, hoàn tác) | `goldenId` | HTTT đăng ký, PH-04 (xóa bộ đệm), PH-08 |
| EVT-06-03 | `{tenant}.mdm.golden.merged.v1` | Hợp nhất | `goldenId` | HTTT đăng ký, PH-08 |
| EVT-06-04 | `{tenant}.mdm.golden.split.v1` | Tách | `goldenId` | HTTT đăng ký, PH-08 |
| EVT-06-05 | `{tenant}.mdm.golden.retired.v1` | Ngừng | `goldenId` | HTTT đăng ký |
| EVT-06-06 | `{tenant}.mdm.golden.restored.v1` | Khôi phục | `goldenId` | HTTT đăng ký |
| EVT-06-07 | `{tenant}.mdm.candidate.ingested.v1` | Nhận lô ứng viên (gộp theo phút, chỉ số lượng) | `sourceCode` | PH-13, PH-08 |
| EVT-06-08 | `{tenant}.mdm.steward.item-created.v1` | Tạo mục hàng đợi | `itemId` | PH-13 (đếm), "Việc của tôi" |
| EVT-06-09 | `{tenant}.mdm.job.finished.v1` | Job kết thúc | `jobId` | PH-13, PH-18 |
| EVT-06-10 | `{tenant}.mdm.model.activated.v1` | Kích hoạt mô hình | `domainCode` | PH-04 (lược đồ), PH-08, HTTT nguồn |
| EVT-06-11 | `{tenant}.mdm.ruleset.activated.v1` | Kích hoạt bộ quy tắc | `domainCode` | PH-13 |
| EVT-06-12 | `{tenant}.mdm.national-sync.discrepancy-detected.v1` | Phát hiện lệch với CSDL quốc gia | `domainCode` | PH-13 |
| EVT-06-13 | `{tenant}.mdm.national-sync.paused.v1` | Đồng bộ tạm dừng hoặc tiếp tục | `domainCode` | PH-13, PH-14 |
| EVT-06-14 | `{tenant}.mdm.xref.changed.v1` | Liên kết chéo được gỡ, chuyển | `goldenId` | HTTT nguồn liên quan |
| EVT-06-15 | `{tenant}.mdm.source-correction.requested.v1` | Yêu cầu sửa tại nguồn | `sourceCode` | HTTT nguồn, PH-09 |

: Sự kiện miền của PH-06

Cột "Bên nghe" lấy từ mô tả kênh AsyncAPI. Giả định wiki: cột "Khóa phân vùng" suy từ SDD §8.2 (giữ thứ tự theo bản ghi vàng); khóa chính xác nằm ở `partition_key` của `outbox_event` và cần đối chiếu AsyncAPI khi hiện thực.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| Sự kiện nguồn từ PH-10 (FR-06-012) | `SourceEventConsumer` tạo ứng viên kênh sự kiện | Bản ghi `inbox_event(tenant, consumer, event_id)` cùng giao dịch; lỗi 5 lần thì `.dlq` (ERR-06-110) |
| Thay đổi từ PH-14 | `NationalChangeConsumer` biến thành ứng viên kênh `NATIONAL_SYNC` của nguồn `QG-DANCU` hoặc `QG-DKDN`, đi đúng đường nạp | Thuộc tính thẩm quyền quốc gia thắng nhờ `NATIONAL_AUTHORITY` (BR-06-003) |
| Trạng thái HTTT từ PH-01 | `SourceStatusConsumer` cập nhật khả năng nhận của nguồn | Mất sự kiện thì dùng ảnh chụp cuối |
| Đổi chính sách từ PH-09 | `PolicyChangedConsumer` xóa đệm che | Chặt nhất khi PH-09 không khả dụng |
| Phát hiện chất lượng từ PH-08 | Gọi `StewardIntakeApi.openFromDq` (API-06-126), mục lý do `DQ_FINDING` | PH-08 gọi vào, không đọc CSDL của PH-06 |

: Chính sách phản ứng của PH-06

Mọi consumer chống trùng bằng `ce_id` (khóa chính inbox, ADR-042); ghi tay chống lặp bằng `If-Match` và `operationId`.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-07 Danh mục | Thượng nguồn | Customer–Supplier (PH-06 là khách) | `RdmLookupApi` (cùng DU) | Chuẩn hóa địa chỉ theo ĐVHC; mã cũ chuyển qua PH-07 (BR-06-033); mất PH-07 thì ứng viên `NORMALIZATION_PENDING` (ERR-06-021) |
| PH-09 Quyền riêng tư | Thượng nguồn | Customer–Supplier | `PrivacyPolicyApi`, `MdmGoldenLookupApi` | PH-09 xác nhận phân loại và mục đích; PH-09 cũng đọc bản ghi vàng để trả yêu cầu chủ thể |
| PH-08 Chất lượng dữ liệu | Hai chiều | Customer–Supplier; `QualityGatePort` kiểu cổng (PH-06 định nghĩa, PH-08 hiện thực) | `QualityGatePort`, API-06-126, EVT-06-01…04, 10 | Cổng `FAIL` thì ứng viên `REJECTED` với `DQ_GATE`; tránh chu trình phụ thuộc |
| PH-14 Kết nối quốc gia | Hai chiều | Anticorruption Layer ở phía PH-14 | API nội bộ, Kafka | PH-06 không gọi CSDL quốc gia trực tiếp (BR-06-032) |
| PH-04, PH-05 Tích hợp, bộ điều hợp | Hạ nguồn | Open Host Service + Published Language | API-06-022, API-06-071 | Luồng gọi `resolve` và nạp nội bộ |
| PH-01 Kết nạp HTTT | Thượng nguồn | Conformist | Sự kiện trạng thái HTTT | Chỉ nhận nguồn HTTT `ACTIVE` (ERR-06-012) |
| PH-10 Sự kiện | Hai chiều | Shared Kernel mỏng (quy ước topic, lược đồ) | EVT-06-01…15 | Lược đồ đăng ký Apicurio qua PH-10 |
| PH-13, PH-18 | Hạ nguồn | Published Language | EVT-06-07…09, 11…13 | Nghe sự kiện vận hành và đồng bộ |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI 3.1: [`ph06/openapi-mdm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph06/openapi-mdm.yaml); gốc `/api/mdm/v1` (người dùng qua BFF, HTTT, PH-04, PH-08, PH-14 bằng token máy); `/internal` chỉ trong mạng nội bộ.
- AsyncAPI 3.0: [`ph06/asyncapi-mdm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph06/asyncapi-mdm.yaml), 15 kênh, CloudEvents.
- Dải lỗi ERR-06-001…114: 001 đến 099 trả người gọi, 101 đến 199 chỉ ghi nhật ký xử lý (SDD §8.5).
- Quy tắc riêng: `Idempotency-Key` hiệu lực 24 giờ, tầng hai là chỉ mục duy nhất `(tenant, source, key, source_version)`; cùng khóa khác thân trả ERR-06-015. Lệnh sửa dùng `If-Match`. Phân trang `page`, `size`. Tiêu đề `X-Purpose` bắt buộc cho lượt đọc dữ liệu chủ. Thao tác rủi ro cao qua duyệt bốn mắt.
- Phân quyền: PERM-06-read, update, merge, config, approve, steward, ingest, export (D02-08).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Bản ghi vàng giữ bất biến khi nạp và hợp nhất

  @BR-06-028 @FR-06-016
  Kịch bản: Nạp lại cùng phiên bản nguồn không tạo ứng viên có hiệu lực
    Biết nguồn "HT-YTE" ACTIVE ở tenant T90 và ứng viên YT-0001 phiên bản 1 đã nạp
    Khi nạp lại YT-0001 phiên bản 1 với một Idempotency-Key mới
    Thì ứng viên mới có trạng thái "DUPLICATE" và không đối sánh lại

  @BR-06-029 @FR-06-016
  Kịch bản: Bản đến trễ không ghi đè phiên bản mới hơn
    Biết YT-0001 phiên bản 3 đã áp vào bản ghi vàng
    Khi nạp YT-0001 phiên bản 2
    Thì ứng viên có trạng thái "SUPERSEDED" và thuộc tính bản ghi vàng không đổi

  @BR-06-006 @FR-06-037
  Kịch bản: Không hợp nhất hai bản ghi có CCCD khác nhau
    Biết hai bản ghi vàng ACTIVE cùng domain "CITIZEN" có băm CCCD khác nhau
    Khi DS gửi lệnh hợp nhất thủ công kèm lý do 30 ký tự
    Thì hệ thống trả lỗi ERR-06-029 và không phát sự kiện nào

  @BR-06-019 @BR-06-008 @FR-06-031
  Kịch bản: Hợp nhất rủi ro cao chờ duyệt bốn mắt
    Biết mục hàng đợi rủi ro "HIGH" đã được DS "ds01" quyết định "MATCH" kèm lý do đủ 20 ký tự
    Khi chính "ds01" gửi lệnh duyệt mục đó
    Thì hệ thống trả ERR-06-005 và mục vẫn "PENDING_APPROVAL"
    Khi DA khác duyệt
    Thì mục thành "RESOLVED" và EVT-06-03 được phát

  @BR-06-022 @FR-06-022
  Kịch bản: Job lô vượt ngưỡng an toàn dừng chờ xác nhận
    Biết job đối sánh có số cặp MATCH bằng 7% số bản ghi vào
    Khi job chạy xong bước Splink
    Thì job ở "AWAITING_CONFIRMATION" và không bản ghi vàng nào đổi

  @BR-06-010 @FR-06-052
  Kịch bản: Không ghi được nhật ký truy cập thì không trả dữ liệu
    Biết kho nhật ký truy cập lỗi và yêu cầu có X-Purpose hợp lệ
    Khi gọi tra cứu bản ghi vàng
    Thì hệ thống trả ERR-06-039 và không trả giá trị thuộc tính nào
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| Lược đồ EVT-06-01…15 | Apicurio BACKWARD | Tương thích ngược; sự kiện không có khóa `value`, `name`, `dateOfBirth` |
| PH-04, PH-05 → PH-06 (`candidates`, `:resolve`) | Pact HTTP | Cặp rủi ro cao; `can-i-deploy` đạt |
| PH-08 → PH-06 (API-06-126) | Pact HTTP | Mục `DQ_FINDING` tạo đúng, chỉ scope `mdm:steward-intake` |
| PH-06 → PH-07 (`RdmLookupApi`) | Spring Modulith test | Chỉ dùng `rdm::api`, không chạm `internal` |
| PH-06 ↔ PH-14 | Microcks/WireMock giả lập CSDL tổng hợp quốc gia | Tự dừng khi lệch > 5%, không áp dữ liệu mâu thuẫn |
| OpenAPI | Spectral + oasdiff | Không thay đổi phá vỡ |

### 7.3. Kịch bản sẵn có

[`05-kiem-thu/test-case/ph06/gherkin/`](../../../datahub-docs/05-kiem-thu/test-case/ph06/gherkin/): 35 tệp TS-06-01…35 và một tệp nghiệm thu người dùng. Tiêu biểu: TS-06-05 (nạp ứng viên, TC-06-020…022), TS-06-10 (đối sánh tự động), TS-06-11 (job Splink), TS-06-14 (bốn mắt), TS-06-20 (hoàn tác), TS-06-22 (resolve), TS-06-29 (cô lập tenant), TS-06-33 (độ chính xác đối sánh). Dữ liệu sinh ở tenant T90 đến T99.

## 8. Bắt đầu phát triển

Cây package (SDD §3.1) tại `apps/data/src/main/java/vn/datahub/data/mdm`, tách `api`, `events`, `internal` theo CC-MOD-01…05:

- `api/`: `MdmResolveApi`, `MdmGoldenLookupApi`, `StewardIntakeApi`, `QualityGatePort`, DTO.
- `events/`: `GoldenCreated`, `GoldenUpdated`, `GoldenMerged`…, `JobFinished` (EVT-06-01…15).
- `internal/`: `model`, `source`, `ingest`, `normalize`, `matching.{online,rules,batch}`, `steward`, `golden`, `lineage`, `serve`, `sync`, `ops`, `crypto`, `web`, `persistence`, `config`.
- Ngoài cây Java: `apps/data/jobs/mdm-splink/` (Python, ảnh tối giản, ký cosign).

Ba luật ArchUnit riêng: chỉ `GoldenWriter` ghi bản ghi vàng; chỉ `internal.crypto` gọi `dh-crypto` và OpenBao; trong `matching.batch` chỉ `ResultApplier` import `internal.golden`. `package-info` khai `allowedDependencies = {"rdm::api","privacy::api","shared"}`.

ADR liên quan: ADR-001 (Spring Modulith), ADR-003 (PostgreSQL, RLS), ADR-004 (Kafka), ADR-032 (mã hóa), ADR-041, ADR-042 (idempotency, inbox). Lộ trình SDD §13.1: M1 model, crypto, persistence → M2 ingest, normalize, đối sánh xác định, `GoldenWriter` → M3 xác suất, steward, hợp nhất, tách, hoàn tác → M4 serve, che → M5 Splink → M6 sync, ops.

Task đầu tiên (D04-03): [TK-SPEC-06-001](../../../datahub-docs/04-lap-trinh/D04-03-01-danh-sach-task.md) gói đặc tả PH-06, TK-SPEC-06-002 khóa hợp đồng, TK-DB-06-001 khung schema, TK-BE-06-000 khung module, rồi TK-BE-06-001 (FR-06-001) trở đi, TK-SEC-06-001 chính sách PERM-06. Cổng CI-1…9 (D04-02) áp dụng; kiểm thử Testcontainers cần PostgreSQL có `pg_trgm`, RLS, Kafka, OpenBao dev.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng từng EVT (mục 4.3) suy từ SDD §8.2; AsyncAPI không ghi khóa.
- Giả định wiki: kiểu quan hệ DDD ở mục 5 là phân loại của wiki, tài liệu gốc không dùng thuật ngữ DDD.
- Lệch nhỏ: FRS §4.6 nói mô hình domain đi thẳng `DRAFT` → `PENDING_APPROVAL` (không qua `TESTING`), còn SDD §8.1 gộp chuyển `DRAFT, TESTING → PENDING_APPROVAL` cho cả mô hình và bộ quy tắc; CSDL §3.2 khớp FRS.
- Lệch số: SDD §4.1 gọi "sáu aggregate", trong khi FRS §4.2 liệt kê 21 thực thể (EN-06-01…21) và CSDL thêm EN-06-22…34; wiki theo SDD cho ranh giới nhất quán.
- Các câu hỏi mở của SDD §13.6 (Q06-20…29, ví dụ khóa HMAC đổi, thủy vân tệp xuất) chưa chốt; không suy diễn ở wiki.
- `goldenId` có thể thành định danh công dân mới nếu HTTT dùng làm khóa dài hạn (SDD §7, Q06-08): `PurposeGuard` tách quyền nhận `goldenId` khỏi quyền nhận thuộc tính.
