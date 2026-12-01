---
trang: bc/PH16
ten: Báo cáo chỉ tiêu và sổ kiến trúc
phan_he: PH-16
ngu_canh: KpiReporting
nguon: D02-03-PH16 (FRS), D03-02-PH16 (SDD), D03-03-PH16 (CSDL), D03-04-PH16 (API), api/ph16/openapi-kpi.yaml, api/ph16/asyncapi-kpi.yaml, test-case/ph16/gherkin
cap_nhat: 2026-12-01
---

# PH-16 · Báo cáo chỉ tiêu và sổ kiến trúc (bounded context `KpiReporting`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH16-frs-bao-cao-chi-tieu.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH16-sdd-bao-cao-chi-tieu.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH16-csdl-bao-cao-chi-tieu.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH16-api-bao-cao-chi-tieu.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph16/openapi-kpi.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph16/asyncapi-kpi.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-16 đứng cuối dòng số liệu: nhận quan sát đã tổng hợp từ các phân hệ nguồn (sự kiện, kéo API, API đẩy) hoặc số nhập tay có bằng chứng, tự tính 24 chỉ tiêu chuyển đổi số theo công thức CEL có phiên bản, lập báo cáo chính thức duyệt bốn mắt, ký số, lưu WORM. Phân hệ còn giữ một sổ kiến trúc tối thiểu (thành phần, phiên bản, phụ thuộc, mức tuân thủ) và dựng gói gửi quốc gia, nhưng không gọi thẳng hệ quốc gia mà giao PH-14. Phân hệ không bịa số: thiếu nguồn thì gắn `PARTIAL` hoặc `NO_DATA` (BR-16-007).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `dh-platform` (hai hồ sơ Spring `api` và `worker`, cùng ảnh) |
| Module Modulith | `vn.datahub.platform.kpi` và `vn.datahub.platform.arch`; hạ tầng dùng chung ở `vn.datahub.platform.shared` |
| Schema | `ph16_kpi` trên `pg-core` (40 bảng: 38 bảng thực thể và `outbox_event`, `inbox_event`) |
| Nhóm REST | `/api/kpi/v1` |
| Miền topic | `{tenant}.kpi.*` |
| Đợt | 3 (mọi FR-16 thuộc Đợt 3) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Chỉ tiêu | `indicator` (`kpi_indicator`) | Đại lượng đo có định nghĩa, đơn vị, mục tiêu, ngưỡng; KPI-01…18 của D02-01 §3 là chỉ tiêu mẫu | Chỉ số nguồn (`metric`) |
| Phiên bản định nghĩa | `indicator_version` | Một lần chốt công thức, mục tiêu, ngưỡng; chỉ một bản `ACTIVE` | Phiên bản báo cáo |
| Quan sát | `observation` (`kpi_observation`) | Giá trị số đã tổng hợp của một kỳ, có `metricCode`, `sourceRef`, `idempotencyRef` | Sự kiện Kafka thô |
| Nguồn số liệu | `data_source` | Kênh nhận quan sát: `EVENT`, kéo API, API đẩy, nhập tay | Nguồn của PH-06 |
| Kỳ báo cáo | `reporting_period` | Tháng, quý, năm; đơn vị chốt số | Kỳ SLA của PH-02 |
| Lần tổng hợp | `aggregation_run` | Một lần tính mọi chỉ tiêu của một kỳ | Lần đồng bộ PH-07 |
| Giá trị chỉ tiêu | `indicator_value` | Kết quả tính, ghim phiên bản công thức, có `completeness` và `status` | Quan sát |
| Dòng truy nguồn | `value_lineage` | Danh sách quan sát và phiên bản công thức đã dùng cho một giá trị | Kiểm toán PH-13 |
| Fail-soft | `completeness` = `COMPLETE`, `PARTIAL`, `NO_DATA` | Thiếu đầu vào vẫn ra phần còn lại kèm nhãn (BR-16-007) | Fail-closed khi công bố |
| Báo cáo | `report`, `report_version` | Bản chụp bất biến của giá trị một kỳ, có thuyết minh, PDF ký số | Bản nháp thuyết minh |
| Bốn mắt | `four-eyes` | Người thứ hai khác người lập phải duyệt (FR-00-071) | Phân quyền RBAC |
| Thành phần kiến trúc | `arch_component` | Mục của sổ kiến trúc: loại, vòng đời, `opsStatus`, `complianceLevel` | Dịch vụ trong danh mục PH-02 |
| Gói quốc gia | `national_submission` | Tệp theo mẫu của hệ quốc gia, giao PH-14 để gửi | Giao dịch PH-14 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt chín aggregate, mỗi aggregate một lối ghi. Khóa đồng thời là cột `version` (ETag) kèm `If-Match`; xung đột trả ERR-16-004 hoặc ERR-00-428.

| Aggregate (gốc) | Thực thể, value object bên trong | Bất biến | Ranh giới nhất quán |
|---|---|---|---|
| `Indicator` | `IndicatorVersion` (EN-16-03), `Target`/ngưỡng (EN-16-04), `indicator_group` (EN-16-01), `common_update` (EN-16-38) | Một bản `ACTIVE`, một bản nháp hoặc chờ duyệt (BR-16-002); duyệt khác người soạn (BR-16-003); mẫu `COMMON` không sửa ở tenant (BR-16-018); ngưỡng đơn điệu (BR-16-015) | Một chỉ tiêu và các phiên bản; chỉ mục duy nhất từng phần; `VersionLifecycle` |
| `DataSource` | `source_contract` (EN-16-07), `ingest_log` (EN-16-10), `rejected_observation` (EN-16-09) | `sourceCode` duy nhất; quan sát idempotent theo (`sourceCode`, `idempotencyRef`) (BR-16-012) | Một nguồn; `observation` ghi bởi `ingestevent`, `ingestpull` |
| `ReportingPeriod` | `AggregationRun` (EN-16-15), `IndicatorValue` (EN-16-16), `group_score` (EN-16-17), `LineageEntry` | Một lần `QUEUED` hoặc `RUNNING` mỗi kỳ; kỳ `CLOSED` không tính lại (BR-16-011, BR-16-030); trạng thái, điểm kỳ chốt không đổi (BR-16-033) | Một kỳ; chỉ `engine` ghi giá trị; `uq_kpi_aggregation_run_active` |
| `ManualValue` | `manual_evidence` (EN-16-12), `manual_import` (EN-16-13) | Người xác nhận khác người nhập và thuộc `confirmerRoles` (BR-16-005); có bằng chứng khi bật (BR-16-006); một bản `ACCEPTED` mỗi (chỉ tiêu, kỳ) | Một số liệu tay |
| `Report` | `ReportVersion` (EN-16-21), `report_explanation` (EN-16-22), chữ ký, phê duyệt | Duyệt, công bố, rút khác người lập (BR-16-004); `PUBLISHED` bất biến (BR-16-009); mandatory có số mới gửi duyệt (BR-16-008); có giải trình (BR-16-029) | Một báo cáo và phiên bản; trigger `tg_kpi_report_version_frozen` |
| `Distribution` | `delivery` (EN-16-25) | Chỉ báo cáo `PUBLISHED` ra ngoài (BR-16-026) | Một danh sách phân phối |
| `ExportJob` | `export_job` (EN-16-23) | Tệp ≤ `16.export.max-rows`, liên kết hết hạn (BR-16-026, BR-16-031) | Một việc xuất |
| `ArchComponent` | `arch_component_version` (EN-16-27), `arch_dependency` (EN-16-28), `compliance_assessment` (EN-16-31), `compliance_waiver` (EN-16-32) | Không xóa, chỉ `RETIRED`; không phụ thuộc vòng (BR-16-025); trường do nguồn quản lý chỉ nhận từ nguồn (BR-16-023); mức tuân thủ chỉ đổi khi `CONFIRMED` (BR-16-024) | Một thành phần; `DependencyGraph` |
| `NationalSubmission` | `national_submission_log` (EN-16-36), `national_template` (EN-16-34) | Chỉ từ báo cáo `PUBLISHED` hoặc sổ hiện hành, idempotent theo (mã, phiên bản, `contentHash`) (BR-16-021); nhật ký chỉ thêm (BR-16-022) | Một gói; trigger chỉ thêm |

: Aggregate của PH-16 (SDD §4.1)

```mermaid
classDiagram
  Indicator "1" --> "*" IndicatorVersion
  DataSource "1" --> "*" Observation
  ReportingPeriod "1" --> "*" AggregationRun
  AggregationRun "1" --> "*" IndicatorValue
  IndicatorValue ..> IndicatorVersion : ghim phiên bản
  IndicatorValue "1" --> "*" LineageEntry
  LineageEntry ..> Observation : tham chiếu ID
  LineageEntry ..> ManualValue : tham chiếu ID
  Report "1" --> "*" ReportVersion
  ReportVersion ..> AggregationRun : chụp lần chính thức
  ArchComponent "1" --> "*" Assessment
  NationalSubmission ..> ReportVersion : nguồn gói
  NationalSubmission ..> ArchComponent : nguồn gói
```

Giá trị chỉ tiêu ghim phiên bản định nghĩa và dòng truy nguồn nên số quá khứ không đổi khi công thức đổi; phiên bản báo cáo chụp giá trị của lần tổng hợp chính thức nên bản công bố không phụ thuộc dữ liệu sống. Các aggregate tham chiếu nhau bằng mã hoặc UUID, không bằng đối tượng.

### 3.2. Vòng đời

Aggregate trọng tâm là `Report`, vòng đời theo FRS §4.7 (kiểm ở SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> IN_REVIEW: Gửi duyệt
  IN_REVIEW --> CHANGES_REQUESTED: Yêu cầu sửa
  CHANGES_REQUESTED --> DRAFT: Sửa tiếp
  IN_REVIEW --> APPROVED: Duyệt
  APPROVED --> PUBLISHED: Công bố, ký số, lưu WORM
  APPROVED --> CHANGES_REQUESTED: Trả về soạn
  PUBLISHED --> SUPERSEDED: Đính chính
  PUBLISHED --> WITHDRAWN: Rút
```

Báo cáo chỉ `PUBLISHED` khi người công bố khác người lập, PDF đã ký, WORM đã ghi và băm khớp; sau đó chỉ còn đính chính bằng phiên bản mới (bản cũ `SUPERSEDED`) hoặc rút, tệp vẫn giữ.

Bốn máy trạng thái khác cần biết (FRS §4.3 đến §4.9), tóm bằng chuỗi:

| Đối tượng | Trạng thái và chuyển chính | Ghi chú |
|---|---|---|
| Phiên bản định nghĩa | `DRAFT` → `PENDING_APPROVAL` → `ACTIVE` → `SUPERSEDED` hoặc `RETIRED`; nhánh `CHANGES_REQUESTED` | Gửi duyệt đòi đã thử tính đúng nội dung hiện tại (ERR-16-011) |
| Nguồn | `ACTIVE` ⇄ `STALE`, `ACTIVE`/`STALE` → `FAILED`, `PAUSED` → `RETIRED` | `STALE` khi quá `16.source.stale-hours`; phát EVT-16-03 |
| Kỳ | `OPEN` → `COLLECTING` → `COMPUTED` → `CLOSED` ⇄ `REOPENED` | `CLOSED`, `REOPENED` phát EVT-16-14; mở lại cần TA, lý do ≥ 50 ký tự (BR-16-011) |
| Lần tổng hợp | `QUEUED` → `RUNNING` → `SUCCEEDED`, `PARTIAL`, `FAILED`, `CANCELLED` | `FAILED` không ghi đè lần trước (BR-16-030) |
| Số liệu tay | `DRAFT` → `SUBMITTED` → `ACCEPTED` hoặc `REJECTED` | Phát EVT-16-04 |
| Đánh giá tuân thủ | `DRAFT` → `SUBMITTED` → `CONFIRMED` hoặc `REJECTED` | Chỉ `CONFIRMED` đổi `complianceLevel` |
| Gói quốc gia | `PENDING` → `SENDING` → `SENT` → `ACKNOWLEDGED` hoặc `REJECTED`; `FAILED` → `SENDING` | Tự gửi lại ≤ `16.national.retry-max` |

### 3.3. Value object và kiểu chuẩn

| Value object | Nội dung | Mã |
|---|---|---|
| Mã chỉ tiêu | Khớp `^[a-z][a-z0-9-]{2,62}$` (SDD §4.1) | BR-16-002 |
| Mã kỳ | Theo mẫu, ví dụ `M-2026-11` (ERR-16-024 khi sai mẫu) | BR-16-013 |
| Ngưỡng ba mức | `GREEN`, `AMBER`, `RED`, đơn điệu theo `direction` → `ON_TRACK`, `AT_RISK`, `OFF_TRACK` | BR-16-015 |
| Điểm | 100, 50, 0; điểm nhóm là trung bình bỏ `NO_DATA`; trọng số nhóm tổng 100 | BR-16-016, ERR-16-012 |
| Số có độ chính xác | Lưu 6 chữ số thập phân; làm tròn hiển thị theo `decimals`; so ngưỡng trên giá trị chưa làm tròn | BR-16-034 |
| Cờ thiếu | `MISSING_SOURCE`, `STALE_SOURCE`, `MANUAL_PENDING`, `FORMULA_ERROR` | FRS §4.6 |
| `contentHash` | SHA-256 của bản công bố, lưu WORM tới hết `16.report.retention-years` (≥ 10 năm) | BR-16-010 |
| Phạm vi tenant | `Tnn` hoặc `COMMON` (mẫu RLS S cho bảy bảng định nghĩa) | CSDL §1.2 |

Thời gian là `timestamptz`, tính theo `Asia/Ho_Chi_Minh` (BR-16-013). Kiểu chuẩn T-* của D00-01 §5 áp dụng cho `id` UUIDv7, `tenant_id`, các cột kiểm toán và `version`.

## 4. Hành vi

### 4.1. Lệnh

Chọn lọc; danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Mọi lệnh tạo nhận `Idempotency-Key` (trùng khóa khác nội dung: ERR-16-058), sửa dùng `If-Match`. Lỗi nền dùng thêm ERR-16-001 (không thấy), ERR-16-004 (xung đột `If-Match`), ERR-16-006 (trạng thái không cho thao tác).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo chỉ tiêu và bản nháp | API-16-002 `POST /indicators` | `Indicator` | Mã đúng mẫu, không trùng | không | ERR-16-002, ERR-16-003 |
| Thử tính phiên bản | API-16-009 `…/versions/{version}:dry-run` | `Indicator` | CEL hợp lệ, biến có nguồn | không | ERR-16-008, ERR-16-009 |
| Gửi duyệt phiên bản | API-16-011 `…:submit` | `Indicator` | Đã thử tính, ngưỡng đơn điệu | không | ERR-16-010, ERR-16-011 |
| Duyệt phiên bản | API-16-012 `…:approve` | `Indicator` | BR-16-003 | EVT-16-01 | ERR-16-005 |
| Ngừng chỉ tiêu | API-16-015 `POST /indicators/{indicatorCode}:retire` | `Indicator` | Không nằm trong báo cáo chờ duyệt | EVT-16-02 | ERR-16-013, ERR-16-054 |
| Kế thừa mẫu COMMON | API-16-018 `POST /indicators:adopt-common` | `Indicator` | BR-16-018 | không | ERR-16-014, ERR-16-055 |
| Đăng ký nguồn | API-16-022 `POST /sources` | `DataSource` | Cấu hình đúng theo loại | EVT-16-03 | ERR-16-015 |
| Nhận quan sát đẩy | API-16-030 `POST /ingest/observations` | `DataSource` | BR-16-012, BR-16-028; lô 1…500 | không | ERR-16-101…104 |
| Tạo số liệu tay | API-16-032 `POST /manual-values` | `ManualValue` | Có bằng chứng (BR-16-006) | không | ERR-16-018, ERR-16-019 |
| Xác nhận số liệu tay | API-16-040 `…/{manualId}:accept` | `ManualValue` | BR-16-005 | EVT-16-04 | ERR-16-005, ERR-16-059 |
| Chạy tổng hợp kỳ | API-16-050 `POST /periods/{periodCode}/runs` | `ReportingPeriod` | Một lần hoạt động mỗi kỳ | EVT-16-05, EVT-16-06 | ERR-16-022, ERR-16-023 |
| Chốt kỳ | API-16-057 `POST /periods/{periodCode}:close` | `ReportingPeriod` | Mandatory không `MANUAL_PENDING` | EVT-16-14 | ERR-16-025 |
| Mở lại kỳ | API-16-058 `…:reopen` | `ReportingPeriod` | TA, lý do ≥ 50 ký tự, không báo cáo đang duyệt | EVT-16-14 | ERR-16-007, ERR-16-026 |
| Gửi duyệt báo cáo | API-16-071 `POST /reports/{reportCode}:submit` | `Report` | BR-16-008, BR-16-029 | EVT-16-07 | ERR-16-029, ERR-16-030, ERR-16-061 |
| Duyệt báo cáo | API-16-072 `…:approve` | `Report` | BR-16-004 | EVT-16-09 khi trả về | ERR-16-005 |
| Công bố báo cáo | API-16-074 `…:publish` | `Report` | Khác người lập, ký và WORM thành công | EVT-16-08 | ERR-16-031 (503) |
| Đính chính báo cáo | API-16-075 `…:correct` | `Report` | BR-16-009 | EVT-16-09 | ERR-16-032 |
| Rút báo cáo | API-16-076 `…:withdraw` | `Report` | Khác người lập | EVT-16-09 | ERR-16-007 |
| Yêu cầu xuất tệp | API-16-079 `POST /exports` | `ExportJob` | Chỉ `PUBLISHED` ra ngoài | EVT-16-13 | ERR-16-034 |
| Khai báo thành phần | API-16-095 `POST /arch/components` | `ArchComponent` | BR-16-023 | EVT-16-10 | ERR-16-039, ERR-16-040 |
| Đặt phụ thuộc | API-16-099 `PUT …/{componentCode}/dependencies` | `ArchComponent` | Không vòng (BR-16-025) | EVT-16-10 | ERR-16-041 |
| Chuyển vòng đời | API-16-100 `…:change-lifecycle` | `ArchComponent` | Không `RETIRED` khi còn phụ thuộc `ACTIVE` | EVT-16-10 | ERR-16-042 |
| Xác nhận đánh giá | API-16-108 `…/assessments/{assessmentId}:confirm` | `ArchComponent` | BR-16-024 | EVT-16-11 | ERR-16-005, ERR-16-043 |
| Cấp miễn trừ | API-16-110 `…/waivers` | `ArchComponent` | ≤ `16.compliance.waiver-max-days` | EVT-16-11 | ERR-16-044 |
| Lập gói quốc gia | API-16-118 `POST /national/submissions` | `NationalSubmission` | BR-16-021 | EVT-16-12 | ERR-16-046, ERR-16-048, ERR-16-049, ERR-16-052 |
| Gửi lại gói | API-16-122 `…/{submissionId}:retry` | `NationalSubmission` | Trong hạn thử lại | EVT-16-12 | ERR-16-050 |
| Nhận biên nhận từ PH-14 | API-16-124 `POST /internal/national/receipts` | `NationalSubmission` | BR-16-022 | EVT-16-12 | ERR-16-037 |
| Sửa tham số `16.*` | API-16-128 `PATCH /settings` | tham số | Trong miền, trần | không | ERR-16-051 |

: Lệnh chính của PH-16

### 4.2. Truy vấn và mô hình đọc

Có 54 API `GET`: bảng điều khiển năm nhóm cho lãnh đạo (FR-16-038), thẻ chỉ tiêu cho `/tong-quan` (FR-16-037), chi tiết kèm truy nguồn (FR-16-039), và hai cổng đọc cho hệ khác. `IndicatorReadApi.latest` (cùng ruột với `GET /feed/indicator-values`, scope `kpi.read`) phục vụ PH-17 và cổng tỉnh; `ReportReadApi.published` chỉ trả báo cáo `PUBLISHED` (BR-16-026). Truy vấn bảng điều khiển dùng vai `ph16_readonly`. So sánh liên tenant (FR-16-041) đọc khung nhìn `v_compare_value` bằng vai `ph16_compare`, là ngoại lệ RLS duy nhất, chỉ khi cờ `kpi.cross-tenant.enabled` bật và đủ `16.compare.min-tenants` tenant (BR-16-020, ERR-16-038); tenant khác hiện mã giả. PH-16 không giữ bản sao chỉ đọc của dữ liệu miền khác: số đến dưới dạng quan sát; hợp đồng nguồn nằm ở `source_contract`. Bộ đệm hợp đồng và cửa sổ gom tính lại ở Valkey, rơi về bộ nhớ cục bộ khi Valkey hỏng.

### 4.3. Sự kiện miền

Tên topic đầy đủ `{tenant}.kpi.…` (SDD, AsyncAPI); mỗi kênh 3 phân vùng, 3 bản sao.

| EVT | Topic (`{tenant}.kpi.` +) | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-16-01 | `indicator.activated.v1` | Phiên bản định nghĩa `ACTIVE` | Giả định wiki: mã chỉ tiêu | PH-13, PH-17 |
| EVT-16-02 | `indicator.retired.v1` | Chỉ tiêu ngừng, thay thế | Giả định wiki: mã chỉ tiêu | PH-13, PH-17 |
| EVT-16-03 | `source.state-changed.v1` | Nguồn đổi trạng thái | Giả định wiki: mã nguồn | PH-13, PH-18 |
| EVT-16-04 | `manual-value.decided.v1` | Số tay `ACCEPTED` hoặc `REJECTED` | Giả định wiki: mã chỉ tiêu | PH-18 |
| EVT-16-05 | `period.computed.v1` | Lần tổng hợp kết thúc, kèm `completeness`, `flags` | Giả định wiki: mã kỳ | PH-13, PH-18 |
| EVT-16-06 | `indicator.status-changed.v1` | Trạng thái chỉ tiêu đổi (BR-16-017) | Giả định wiki: mã chỉ tiêu | PH-13 |
| EVT-16-07 | `report.submitted.v1` | Báo cáo gửi duyệt | Giả định wiki: mã báo cáo | PH-18 |
| EVT-16-08 | `report.published.v1` | Báo cáo `PUBLISHED` | Giả định wiki: mã báo cáo | PH-13, PH-17, `kpi-export` |
| EVT-16-09 | `report.state-changed.v1` | `CHANGES_REQUESTED`, `SUPERSEDED`, `WITHDRAWN` | Giả định wiki: mã báo cáo | PH-13, PH-18 |
| EVT-16-10 | `arch-component.changed.v1` | Thành phần tạo, đổi vòng đời, phiên bản, `opsStatus` | Giả định wiki: mã thành phần | PH-13, PH-15 |
| EVT-16-11 | `arch-compliance.assessed.v1` | Đánh giá `CONFIRMED`, miễn trừ, hết hạn miễn trừ | Giả định wiki: mã thành phần | PH-13 |
| EVT-16-12 | `national-submission.state-changed.v1` | Gói quốc gia đổi trạng thái | Giả định wiki: mã gói | PH-13, PH-14 |
| EVT-16-13 | `export.completed.v1` | Xuất xong hoặc lỗi | Giả định wiki: mã việc xuất | Người yêu cầu qua PH-13 |
| EVT-16-14 | `period.state-changed.v1` | Kỳ `CLOSED` hoặc `REOPENED` | Giả định wiki: mã kỳ | PH-13, PH-17, PH-18, PH-10 |

Sự kiện ghi qua outbox cùng giao dịch với đổi trạng thái, Debezium chuyển lên Kafka (CC-TX-03).

### 4.4. Chính sách phản ứng

PH-16 là hạ nguồn của nhiều phân hệ: quan sát đến từ sự kiện nguồn hoặc kéo API trong hợp đồng nguồn (`source_contract`).

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-08-14 `dq.kpi.published` (PH-08) | Chuẩn hóa thành quan sát của nguồn `EVENT` | `inbox_event` chống trùng theo `ce_id`; offset chỉ chấp nhận sau giao dịch CSDL |
| EVT-02-13 `catalog.sla.period-closed` (PH-02) | Quan sát chỉ tiêu SLA | `tenantId` bản tin phải khớp tiền tố topic (ERR-16-101) |
| EVT-19-07 `payment.transaction.succeeded` (PH-19) | Quan sát giao dịch thanh toán, loại giao dịch thử (BR-16-019) | `dimensions` không chứa định danh cá nhân (BR-16-028) |
| EVT-01-03, EVT-02-05, EVT-02-06, EVT-04-01, EVT-04-07, EVT-04-09, EVT-05-08, EVT-07-05, EVT-07-09, EVT-10-01, EVT-10-04, EVT-10-06 | Tự đăng ký hoặc cập nhật thành phần kiến trúc (FR-16-044); với EVT-01-03, EVT-04-07, EVT-05-08 cập nhật cả trạng thái | Trường do nguồn quản lý chỉ nhận từ nguồn (BR-16-023); đối chiếu định kỳ phát hiện lệch, mồ côi (FR-16-048) |
| EVT-14-01, EVT-14-11, EVT-14-12 (PH-14) | Cập nhật nền tảng quốc gia, biên nhận, kết quả đồng bộ của gói | Biên nhận cũng đến qua API-16-124 |
| EVT-20-03 `platform.tenant.activated`, EVT-20-12 `merge-completed`, EVT-20-13 `{tenant}.tenant.org.changed` (PH-20) | Giả định wiki: nạp bộ chỉ tiêu mẫu `COMMON` cho tenant mới (FR-16-008), cập nhật tổ chức, gộp số sau sáp nhập | PH-16 được liệt kê là bên nghe ở FRS PH-20 §9; hành vi cụ thể là giả định |

Số trễ: quan sát của kỳ đã `COLLECTING` quá hạn hoặc `CLOSED` đánh `late = true`; kỳ `COMPUTED` chưa chốt và `16.late-data.recompute = true` thì xin tính lại qua bộ gom `RecomputeDebouncer` (cửa sổ `16.late-data.debounce-minutes`). Kỳ đã chốt chỉ lưu (ERR-16-104).

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-08 Chất lượng dữ liệu, PH-02 Danh mục dịch vụ, PH-19 Thanh toán | Thượng nguồn | Customer–Supplier (PH-16 là khách, tuân hợp đồng nguồn) | EVT-08-14, EVT-02-13, EVT-19-07 | Hợp đồng nguồn đăng ký ở `source_contract` |
| PH-01, 04, 05, 07, 10 | Thượng nguồn | Conformist (nhận trạng thái như nguồn phát) | EVT-01-03, EVT-04-*, EVT-05-08, EVT-07-*, EVT-10-* | Chỉ để tự đăng ký sổ kiến trúc |
| PH-13 Giám sát kiểm toán | Hạ nguồn và thượng nguồn | Customer–Supplier | EVT-16-*, API-13-067, `audit.recorded.v1` | PH-13 cung cấp trạng thái vận hành (`opsStatus`) và nhận kiểm toán |
| PH-14 Kết nối quốc gia | Hạ nguồn | Anticorruption Layer (PH-14 che hệ quốc gia, PH-16 không gọi thẳng) | EVT-16-12, API-16-124 | Gói đi qua outbox |
| PH-17 Trợ lý AI, cổng tỉnh | Hạ nguồn | Open Host Service + Published Language | `GET /feed/indicator-values`, EVT-16-08, EVT-16-14 | Scope `kpi.read` |
| PH-18 Vận hành | Hạ nguồn | Customer–Supplier | EVT-16-03, 04, 05, 07, 09, 14 | Hộp việc duyệt; việc duyệt vẫn hiện ở UI-16-12 nếu PH-18 hỏng |
| PH-15 Cổng nhà phát triển | Hạ nguồn | Customer–Supplier | EVT-16-10 | Hiển thị thành phần |
| PH-20 Quản trị tenant | Thượng nguồn | Shared Kernel (tenant, tham số) | API-16-030 nhắc ở PH-20 | Tenant mẫu `COMMON` |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-kpi.yaml`](../../../datahub-docs/03-thiet-ke/api/ph16/openapi-kpi.yaml); máy chủ `https://console.{tenantHost}.datahub.example.vn/api/kpi/v1`, `https://api.{tenantHost}.datahub.example.vn/api/kpi/v1` và nội bộ `http://dh-platform.dh-platform.svc:8080/api/kpi/v1`.
- AsyncAPI: [`asyncapi-kpi.yaml`](../../../datahub-docs/03-thiet-ke/api/ph16/asyncapi-kpi.yaml), 14 kênh EVT-16-01…14.
- Dải lỗi: ERR-16-001…061 (FRS) và ERR-16-101…114 (runtime: 101 đến 105 tiếp nhận, 106 hết lượt gọi API chỉ số, 107 nguồn lặng, 109 công thức quá giới hạn, 110 quá thời gian tổng hợp, 113 dựng PDF, 114 lưu WORM).
- Scope máy: `kpi.ingest`, `kpi.read`, `arch.register`. API đẩy `POST /ingest/observations` trả `202` khi nhận hết, `207` khi có phần tử lỗi; cùng `idempotencyRef` khác giá trị trả ERR-16-103. Phân trang con trỏ cho danh sách; lọc sai trả ERR-16-057.
- Bốn mắt, tham số `16.*` (24 khóa) và cờ `16.national.enabled` (mặc định tắt) quyết định ứng xử; chỉnh ở FR-16-055.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Aggregate Report và ReportingPeriod của PH-16

  @BR-16-004 @FR-16-028
  Kịch bản: Người lập không được tự duyệt báo cáo
    Biết báo cáo `bc-thang-2026-10` ở `IN_REVIEW` do `U-T90-TO1` lập
    Khi `U-T90-TO1` gọi `POST /reports/bc-thang-2026-10:approve`
    Thì trả `403` với ERR-16-005 và trạng thái vẫn `IN_REVIEW`

  @BR-16-008 @FR-16-028
  Kịch bản: Chỉ tiêu bắt buộc thiếu số thì không gửi duyệt
    Biết báo cáo `PERIODIC` kỳ `M-2026-11` có chỉ tiêu bắt buộc `NO_DATA`
    Khi gọi `POST /reports/{reportCode}:submit`
    Thì trả `422` với ERR-16-029 và không phát EVT-16-07

  @BR-16-009 @FR-16-030
  Kịch bản: Sửa trực tiếp báo cáo đã công bố bị chặn
    Biết báo cáo `bc-thang-2026-10` ở `PUBLISHED`
    Khi gọi `PATCH /reports/bc-thang-2026-10`
    Thì trả `409` với ERR-16-032 và hướng dùng `:correct`

  @BR-16-007 @FR-16-020
  Kịch bản: Thiếu nguồn thì gắn PARTIAL, không điền số kỳ trước
    Biết nguồn của `ty-le-ket-noi` ở `FAILED` và kỳ `M-2026-11` không có quan sát
    Khi chạy tổng hợp kỳ
    Thì lần tổng hợp `PARTIAL` kèm cờ `MISSING_SOURCE`, chỉ tiêu `NO_DATA`, không điền 0

  @BR-16-011 @FR-16-024
  Kịch bản: Mở lại kỳ cần lý do đủ dài
    Biết kỳ `M-2026-10` ở `CLOSED`
    Khi TA gọi `POST /periods/M-2026-10:reopen` với lý do 20 ký tự
    Thì trả `422` với ERR-16-007 và kỳ vẫn `CLOSED`

  @BR-16-012 @FR-16-010
  Kịch bản: Quan sát trùng tham chiếu khác giá trị bị từ chối
    Biết quan sát (`src-dq`, `ref-001`) đã ghi giá trị 90
    Khi nhận lại cùng `idempotencyRef` với giá trị 95
    Thì ERR-16-103 và giá trị 90 không đổi
```

### 7.2. Kiểm thử hợp đồng

| Cặp (dùng → cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-16 → PH-08 `dq.kpi.published` | Pact message hoặc Apicurio BACKWARD | Bản tin nguồn khớp `schemaRef` của hợp đồng nguồn |
| PH-16 → PH-02, PH-19 (quan sát qua sự kiện) | Apicurio BACKWARD | Không phá vỡ lược đồ EVT-02-13, EVT-19-07 |
| PH-17, PH-18, PH-13 → PH-16 (EVT-16-*) | Apicurio BACKWARD | Lược đồ EVT-16-01…14 tương thích ngược |
| PH-17 → PH-16 `feed/indicator-values` | Pact HTTP | Trả đủ trạng thái, độ đầy đủ |
| PH-16 → PH-14 (gói) | WireMock, Microcks giả lập NDXP | Gói đạt lược đồ mẫu; biên nhận cập nhật đúng trạng thái |
| OpenAPI `openapi-kpi.yaml` | Spectral + oasdiff | Lint sạch, không phá vỡ |

### 7.3. Kịch bản sẵn có

Thư mục [`gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph16/gherkin/): 36 tệp `ts-16-01…36.feature` và `uat-bao-cao-chi-tieu.feature`. Tiêu biểu: TS-16-14 (gửi duyệt và duyệt báo cáo bốn mắt, gồm TC-16-058 và TC-16-059). Bộ ca tổng hợp ở [D05-02-PH16](../../../datahub-docs/05-kiem-thu/test-case/ph16/D05-02-PH16-test-case.xlsx).

## 8. Bắt đầu phát triển

Cấu trúc module theo SDD §3.1: `kpi.api`, `kpi.events`, `kpi.internal.{catalog, ingestevent, ingestpull, manual, engine, period, report, rendersign, exportdist, dashboard, national, admin}` và `arch.{api, events, internal.{registry, compliance}}`. Quy tắc quan trọng: `arch` không import `kpi`; chỉ `engine` biên dịch CEL và ghi `kpi_indicator_value`; chỉ `rendersign` ghi chữ ký; không đọc bảng của phân hệ khác. ArchUnit và `ApplicationModules.verify()` kiểm các quy tắc này.

ADR: ADR-160 (lưu PostgreSQL phân vùng) và bốn ADR đề xuất trong SDD ghi bằng số, chưa có tệp: ADR 161 (CEL), ADR 162 (công bố bất biến, WORM), ADR 163 (gói quốc gia qua PH-14), ADR 164 (hai mô-đun không chu trình); ADR-001, ADR-003, ADR-004 là nền. Lưu ý: bốn ADR đầu SDD ghi là đề xuất, chưa có tệp riêng (D00-02).

Task đầu tiên (D04-03): TK-SPEC-16-001 (gói đặc tả), TK-SPEC-16-002 (khóa hợp đồng), TK-BE-16-000 (khung mô-đun trong `dh-platform`), TK-DB-16-001 (khung schema, RLS), TK-SEC-16-001 (quyền PERM-16-*), rồi TK-BE-16-001 trở đi theo FR. Cổng CI: CI-1…9 của D04-02, RG-1…5 của D05-01.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng các EVT-16-* chưa nêu trong AsyncAPI đã đọc; bảng 4.3 đề xuất mã đối tượng, cần xác nhận với `asyncapi-kpi.yaml`.
- Giả định wiki: hành vi PH-16 khi nghe EVT-20-03, 12, 13 chưa thấy ở FRS PH-16; chỉ biết PH-16 là bên nghe theo FRS PH-20 §9.
- D03-02-PH16 §13.6 liệt kê điểm lệch giữa CSDL 0.1 và FRS; SDD theo FRS. Khi lệch, FRS đúng.
- FRS đặt ERR-16-001…061 và runtime ERR-16-101…114; SDD §8.5 dùng cả hai dải.
- Năm ADR 160 đến 164 (chỉ ADR-160 có mã tra được) ở trạng thái đề xuất (D00-02 mục 3).
