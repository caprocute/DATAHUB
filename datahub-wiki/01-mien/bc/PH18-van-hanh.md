---
trang: bc/PH18
ten: Vận hành và xử lý lỗi
phan_he: PH-18
ngu_canh: Operations
nguon: D02-03-PH18 (FRS), D03-02-PH18 (SDD), D03-03-PH18 (CSDL), D03-04-PH18 (API), api/ph18/openapi-ops.yaml, api/ph18/asyncapi-ops.yaml, test-case/ph18/gherkin
cap_nhat: 2026-12-01
---

# PH-18 · Vận hành và xử lý lỗi (bounded context `Operations`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH18-frs-van-hanh.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH18-sdd-van-hanh.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH18-csdl-van-hanh.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH18-api-van-hanh.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph18/openapi-ops.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph18/asyncapi-ops.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-18 là phân hệ "hậu cần" của Datahub. Phân hệ giữ kho tham số tập trung theo tenant cho mọi phân hệ (ADR-180), gom bản tin lỗi về hàng đợi lỗi DLQ hợp nhất `{tenant}.ops.dlq.v1` để tìm, sửa có kiểm soát, phát lại qua lối vào của nguồn hoặc bỏ qua có lý do (ADR-181, ADR-182), gửi thư và SMS (ADR-184), cấp "Việc của tôi" và lịch ngày làm việc, mở hồ sơ sự cố, theo dõi sao lưu, khôi phục và xuất dữ liệu tenant, di trú hệ cũ (ADR-183). PH-18 vắng không được chặn phân hệ khác (BR-18-007, BR-18-011).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `dh-platform`; việc nặng chạy Job Kubernetes `dh-ops-worker` (`dh-tenant-restore`, `dh-tenant-export`, `dh-migrate`) ở namespace `dh-batch` |
| Module Modulith | `vn.datahub.platform.ops` cha, tám module con `param`, `dlq`, `notify`, `task`, `incident`, `backup`, `migration`, `report` và lõi `common` |
| Schema | `ph18_ops` trên `pg-core` (57 bảng; EN-18-01…55 và `outbox_event`, `inbox_event`) |
| Nhóm REST | `/api/ops/v1` (người dùng) và `/ops/internal/v1` (phân hệ khác, danh tính dịch vụ) |
| Miền topic | `{tenant}.ops.*`; DLQ `{tenant}.ops.dlq.v1` |
| Đợt | Theo kế hoạch D04-03, PH-18 mở ở PD3 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Tham số | `ParamDefinition`, `ParamValue`, `ParamValueVersion` | Khóa cấu hình thuộc một không gian tên, giá trị theo tenant có phiên bản bất biến (BR-18-001, BR-18-005) | Cấu hình triển khai Helm |
| Khóa ★ | `securityFlag` | Tham số bảo mật, đổi cần bốn mắt (BR-18-004) | Bí mật OpenBao |
| Trần nền tảng | mức `PLATFORM` | Giới hạn do PA đặt, tenant không vượt (BR-18-003) | Hạn mức PH-17 |
| Cờ tính năng | `FeatureFlag` (`ff.{module}.{tính-năng}`) | Có chủ sở hữu, ngày gỡ ≤ 365 ngày (BR-18-008) | Cờ Spring profile |
| Danh sách egress | `egress-allowlist` | Đích ngoài tenant cho phép gọi (FQDN, HTTPS) (BR-18-009) | Tuyến `ai-proxy` |
| Mục DLQ | `DlqMessage` (`dlqKey = sourceCode:flow:messageId:stage`) | Bản tin lỗi đã lập chỉ mục kèm ngữ cảnh (BR-18-015) | Dead-letter của PH-10 |
| POISON | `status = POISON` | Thiếu ngữ cảnh bắt buộc, không phát lại được (BR-18-013, BR-18-023) | Bản tin sai nghiệp vụ |
| Bản sửa | `DlqRevision` | Payload đã sửa, lưu riêng, gốc bất biến (BR-18-012) | Phiên bản tham số |
| Cổng phát lại | `ReplayPort` (SPI) | Điểm nhận phát lại do nguồn khai báo (BR-18-019) | API đích |
| Lượt phát lại | `ReplayJob` | Phát lại loạt, tốc độ giới hạn, bốn mắt khi vượt ngưỡng (BR-18-021) | Job di trú |
| Việc | `TaskItem` (`sourceRef`) | Mục trong "Việc của tôi", phân hệ nguồn là chủ trạng thái (BR-18-032) | Hồ sơ PH-11 |
| Sự cố | `Incident` | Hồ sơ sự cố, đóng cần nguyên nhân gốc và bài học (BR-18-037) | Cảnh báo PH-13 |
| Khôi phục tenant | `TenantRestoreRequest` | Quy trình tám bước RBK-04 (BR-18-038) | PITR toàn cụm |
| Chạy song song, cắt chuyển | `ParallelRunGroup` | Nhóm dịch vụ chạy song song hệ cũ rồi cắt chuyển (BR-18-044) | Triển khai canary |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt mười bốn aggregate, mỗi aggregate một service ghi. Khóa đồng thời: `version` (ETag) với `If-Match`; mọi `POST` đổi dữ liệu nhận `Idempotency-Key` (BR-18-049).

| Aggregate (gốc) | Thực thể, VO bên trong | Bất biến | Ranh giới nhất quán |
|---|---|---|---|
| `ParamDefinition` | `ParamValue`, `ParamValueVersion`, `ParamChangeRequest` | Mỗi khóa thuộc đúng một không gian tên (BR-18-001); kiểm kiểu, miền, trần khi ghi (BR-18-002); mức `PLATFORM` chỉ PA ghi (BR-18-003); khóa ★ cần bốn mắt (BR-18-004); mỗi lần ghi là phiên bản mới (BR-18-005) | Một khóa và giá trị theo tenant; lược đồ chỉ ở dòng `COMMON` |
| `FeatureFlag` | chủ sở hữu, `retireBy` | Có chủ, ngày gỡ ≤ 365 ngày (BR-18-008) | Một cờ |
| `DlqSource` | `ReplayPort`, `rateCap` | Phát lại chỉ qua cổng của nguồn (BR-18-019) | Một nguồn |
| `DlqMessage` | `DlqPayloadRef`, `DlqRevision`, `DlqAssignment` | Gốc bất biến (BR-18-012); khử trùng theo `dlqKey` (BR-18-015); payload > 256 KB ở Garage (BR-18-014); xem payload cần phiếu và lý do (BR-18-017); sửa chạm trường Hạn chế cần bốn mắt (BR-18-018) | Một mục DLQ; `DlqStateMachine` |
| `DlqGroup` | dấu hiệu lỗi | Gom theo nguồn, luồng, mã lỗi, vị trí | Một nhóm |
| `ReplayJob` | `ReplayItem` | Khóa lũy đẳng `dlqId:revision` (BR-18-020); vượt ngưỡng cần bốn mắt, vượt trần bị từ chối (BR-18-021); tự dừng khi lỗi vượt ngưỡng (BR-18-022) | Một lượt; danh sách chốt khi tạo |
| `NotificationTemplate` | phiên bản | Không chứa biến mức Hạn chế, Nhạy cảm (BR-18-027) | Một mẫu |
| `NotificationMessage` | `NotificationDelivery` | Lũy đẳng 24 giờ (BR-18-028); chỉ PH-18 phân giải địa chỉ (BR-18-029) | Một thông báo |
| `TaskItem` | loại việc | Lũy đẳng theo `sourceRef` và loại (BR-18-032) | Một việc |
| `WorkCalendar` | ngày lễ | Thiếu lịch tenant dùng `COMMON` (BR-18-034) | Một lịch năm |
| `Incident` | mốc, liên kết | Mốc chỉ thêm; đóng cần nguyên nhân gốc và bài học ≥ 30 ký tự (BR-18-037); một sự cố mở mỗi `sourceRef` (BR-18-036) | Một sự cố |
| `TenantRestoreRequest` | bước | TA tạo, PA duyệt, khác người (BR-18-038); một tác vụ nặng mỗi tenant (BR-18-039) | Một yêu cầu |
| `MigrationRun` | kết quả mục, bản ghi lỗi, đối chiếu | Chạy thật cần chạy thử và bốn mắt (BR-18-041); khóa `legacySystem:objectType:legacyKey` | Một lần chạy |
| `ParallelRunGroup` | danh sách kiểm, sổ cắt chuyển, mẫu bóng | Cắt chuyển cần danh sách đạt và bốn mắt (BR-18-044) | Một nhóm |

```mermaid
classDiagram
  ParamDefinition "1" --> "*" ParamValue
  ParamValue "1" --> "*" ParamValueVersion
  ParamDefinition "1" --> "*" ParamChangeRequest
  DlqSource "1" --> "*" DlqMessage
  DlqMessage "1" --> "*" DlqRevision
  DlqMessage "*" --> "0..1" DlqGroup : cùng dấu hiệu
  ReplayJob "1" --> "*" ReplayItem
  ReplayItem ..> DlqMessage : tham chiếu ID
  Incident ..> DlqMessage : liên kết
  Incident ..> ReplayJob : liên kết
```

Quan hệ chéo aggregate chỉ qua ID (ví dụ `ReplayItem` giữ `dlqId`, `Incident` giữ liên kết).

### 3.2. Vòng đời

Aggregate rủi ro nhất là mục DLQ (SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> NEW
  [*] --> POISON
  NEW --> TRIAGED
  NEW --> REPLAY_PENDING
  TRIAGED --> REPLAY_PENDING
  REPLAY_PENDING --> REPLAYING
  REPLAYING --> RESOLVED
  REPLAYING --> REPLAY_FAILED
  REPLAY_FAILED --> REPLAY_PENDING
  NEW --> DISCARDED
  TRIAGED --> DISCARDED
  POISON --> DISCARDED
  POISON --> TRIAGED: bản sửa được duyệt
  DISCARDED --> TRIAGED: mở lại trong hạn
  RESOLVED --> EXPIRED
  DISCARDED --> EXPIRED
```

`POISON` chỉ bỏ qua hoặc sửa, không phát lại (BR-18-023); `DISCARDED` mở lại được tới khi `EXPIRED` (BR-18-024); mục đóng giữ payload 90 ngày rồi chỉ còn siêu dữ liệu (BR-18-025).

| Đối tượng | Chuyển chính |
|---|---|
| `ReplayJob` | `DRAFT` → `PENDING_APPROVAL` hoặc `APPROVED` → `RUNNING` ⇄ `PAUSED` → `COMPLETED`, `PARTIAL`, `FAILED`; `CANCELLED` |
| Giá trị tham số | `PENDING_APPROVAL` → `ACTIVE` hoặc `REJECTED`; `ACTIVE` → `SUPERSEDED` |
| Mẫu thông báo | `DRAFT` → `IN_REVIEW` → `ACTIVE` → `RETIRED` |
| Sự cố | `OPEN` → `INVESTIGATING` → `MITIGATED` → `RESOLVED` → `CLOSED` |
| Yêu cầu khôi phục | `DRAFT` → `PENDING_APPROVAL` → `APPROVED` → `RUNNING` → `SUCCEEDED`, `FAILED`, `ROLLED_BACK` |
| Lần chạy di trú | `DRY_RUN` hoặc `REAL`: `QUEUED` → `RUNNING` → `SUCCEEDED`, `SUCCEEDED_WITH_ERRORS`, `FAILED`, `CANCELLED` |
| Nhóm chạy song song | `PARALLEL` ⇄ `SHADOW_OK` → `PARTIAL_CUTOVER` → `CUT_OVER` → `ROLLED_BACK` |

### 3.3. Value object và kiểu chuẩn

| Value object | Nội dung | Mã |
|---|---|---|
| `dlqKey` | `sourceCode:flow:messageId:stage`, khử trùng | BR-18-015 |
| Khóa lũy đẳng phát lại | `dlqId:revision` | BR-18-020 |
| Khóa di trú | `legacySystem:objectType:legacyKey` | BR-18-041 |
| Khóa thông báo từ quy tắc | `eventId:ruleId` | BR-18-028 |
| `recipientRef` | Tham chiếu người nhận, không phải địa chỉ | BR-18-029 |
| Không gian tên tham số | Tiền tố như `07.rdm.`, `18.`; `19.*` không lưu giá trị bí mật | BR-18-001 |
| Phiếu xem payload | Hạn `18.dlq.reveal.ttl-minutes`, lý do ≥ 10 ký tự | BR-18-017 |
| `approvalRef` | Tham chiếu duyệt của phân hệ chủ khóa ★ | BR-18-004 |
| Tổng kiểm tra | SHA-256 cho gói tham số, gói xuất, biên bản | BR-18-048 |

Kiểu chuẩn T-* của D00-01 §5 áp dụng cho `id`, `tenant_id`, `version`, thời gian.

## 4. Hành vi

### 4.1. Lệnh

Chọn lọc; đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Lỗi nền ERR-00-428 (thiếu `If-Match`), ERR-00-403; dải ERR-18-001…124 trong FRS.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Ghi giá trị tham số | API-18-006 `PUT /api/ops/v1/params/{key}` | `ParamDefinition` | BR-18-002, BR-18-003; khóa ★ tạo đề nghị | EVT-18-01 hoặc EVT-18-02 | ERR-00-428 |
| Duyệt đề nghị đổi tham số | API-18-010 `…/param-change-requests/{requestId}:approve` | `ParamDefinition` | BR-18-004 | EVT-18-01 | ERR-00-403 |
| Khôi phục phiên bản tham số | API-18-015 `…/versions/{versionNo}:restore` | `ParamDefinition` | BR-18-005 | EVT-18-01 | ERR-00-403 |
| Khai báo lược đồ khóa | API-18-027 `PUT /ops/internal/v1/param-namespaces/{ns}/schema` | `ParamDefinition` | BR-18-001 | không | ERR-00-403 |
| Ghi mặc định tenant mới | API-18-030 `POST …/tenants/{tenant}/params:seed-defaults` | `ParamDefinition` | BR-18-010 chỉ thêm khóa chưa có | EVT-18-01 | ERR-00-403 |
| Khai báo cờ | API-18-021 `POST /api/ops/v1/feature-flags` | `FeatureFlag` | BR-18-008 | EVT-18-03 | ERR-00-403 |
| Thêm đích egress | API-18-025 `POST /api/ops/v1/egress-allowlist` | `FeatureFlag` | BR-18-009 | EVT-18-04 | ERR-00-403 |
| Nguồn tự đăng ký | API-18-034 `POST /ops/internal/v1/dlq-sources:register` | `DlqSource` | Cổng phát lại hợp lệ | không | ERR-00-403 |
| Ghi mục DLQ | API-18-035 `POST /ops/internal/v1/dlq/messages` | `DlqMessage` | BR-18-013, BR-18-015 | EVT-18-05, EVT-18-06 | ERR-00-403 |
| Mở xem payload | API-18-047 `…/dlq/messages/{dlqId}/payload:reveal` | `DlqMessage` | BR-18-017 (kiểm toán trước) | không | ERR-00-403 |
| Phân loại mục | API-18-049 `…/dlq/messages/{dlqId}:triage` | `DlqMessage` | `NEW` → `TRIAGED` | EVT-18-07 | ERR-00-403 |
| Tạo bản sửa | API-18-053 `…/dlq/messages/{dlqId}/revisions` | `DlqMessage` | BR-18-012 | EVT-18-07 | ERR-00-403 |
| Phát lại một mục | API-18-064 `…/dlq/messages/{dlqId}:replay` | `DlqMessage` | BR-18-019, BR-18-020 | EVT-18-09, EVT-18-07 | ERR-00-403 |
| Bỏ qua mục | API-18-077 `…/dlq/messages/{dlqId}:discard` | `DlqMessage` | BR-18-023 lý do ≥ 10 ký tự | EVT-18-07 | ERR-00-403 |
| Gửi lượt phát lại loạt | API-18-069 `…/replay-jobs/{jobId}:submit` | `ReplayJob` | BR-18-021 | EVT-18-10 | ERR-00-403 |
| Nguồn báo kết quả phát lại | API-18-076 `POST /ops/internal/v1/replay-results` | `ReplayJob` | BR-18-020 kết quả cuối ghi một lần | EVT-18-10, EVT-18-07 | ERR-00-403 |
| Gửi thông báo | API-18-091 `POST /ops/internal/v1/notifications` | `NotificationMessage` | BR-18-027, BR-18-028 | EVT-18-13 khi lỗi | ERR-00-403 |
| Duyệt mẫu thông báo | API-18-088 `…/versions/{versionNo}:approve` | `NotificationTemplate` | BR-18-027 | không | ERR-00-403 |
| Tạo hoặc cập nhật việc | API-18-109 `PUT /ops/internal/v1/tasks/{sourceRef}` | `TaskItem` | BR-18-032 | EVT-18-14 | ERR-00-403 |
| Tạo cửa sổ bảo trì | API-18-119 `POST /api/ops/v1/maintenance-windows` | `WorkCalendar` | BR-18-035 | EVT-18-16 | ERR-00-403 |
| Đóng sự cố | API-18-131 `…/incidents/{incidentCode}:close` | `Incident` | BR-18-037 | EVT-18-18 | ERR-00-403 |
| Chuyển sự cố sang PH-09 | API-18-130 `…:escalate-privacy` | `Incident` | BR-18-036 | EVT-18-18 | ERR-00-403 |
| Duyệt khôi phục tenant | API-18-142 `…/tenant-restores/{requestId}:approve` | `TenantRestoreRequest` | BR-18-038 | EVT-18-21 | ERR-00-403 |
| Duyệt chạy di trú thật | API-18-167 `…/migration-runs/{runId}:approve` | `MigrationRun` | BR-18-041 | EVT-18-25 | ERR-00-403 |
| Cắt chuyển | API-18-175 `…/parallel-groups/{groupCode}:transition` | `ParallelRunGroup` | BR-18-044 | EVT-18-27 | ERR-00-403 |
| Chuyển dữ liệu sáp nhập (PH-20 gọi) | API-18-150 `POST /api/ops/v1/merge-transfers` | `TenantRestoreRequest` (tác vụ nặng) | BR-18-039, BR-18-045 | EVT-18-24 | ERR-00-403 |

: Lệnh chính của PH-18

Giả định wiki: cột lỗi dùng ERR-00-403 và ERR-00-428 vì digest không liệt kê ERR-18 theo lệnh; tra mã ERR-18-nnn cụ thể ở FRS và `openapi-ops.yaml`.

### 4.2. Truy vấn và mô hình đọc

Có 77 API `GET`. Thư viện khách `dh-ops-client` giữ ảnh chụp tham số theo không gian tên trong Caffeine tối đa `18.param.cache-ttl-seconds` (≤ 60 giây), làm mới ngay khi nghe EVT-18-01; PH-18 vắng thì dùng bản đệm rồi mặc định đóng gói (BR-18-007). Đọc lô qua API-18-028 `POST /ops/internal/v1/params:batch-get`. API đọc DLQ cho PH-17 và PH-13 (FR-18-026, `ops:dlq-read` không có thao tác ghi; API-18-061, API-18-062). Thống kê DLQ, nhóm lỗi, "Việc của tôi", báo cáo vận hành (EVT-18-28 cho PH-16). DLQ tầng sự kiện của PH-10 chỉ hiển thị siêu dữ liệu, không sao chép nội dung (BR-18-016). Tốc độ phát lại dùng thùng token ở Valkey. PA, PO xem liên tenant qua chế độ nền tảng có lý do và kiểm toán (BR-18-047).

### 4.3. Sự kiện miền

FRS định 29 sự kiện (EVT-18-01…29) và có cột khóa phân vùng. Bảng chọn các sự kiện mà phân hệ khác phụ thuộc.

| EVT | Topic (`{tenant}.ops.` +) | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-18-01 | `param.changed.v1` | Tham số đổi; không mang giá trị khóa ★ (BR-18-006) | `ns` | Mọi DU dùng `dh-ops-client`, PH-13, PH-10, PH-20 |
| EVT-18-02 | `param.approval-requested.v1` | Đề nghị đổi khóa ★ | `requestId` | PH-18 (Việc của tôi), PH-13 |
| EVT-18-03 | `feature-flag.changed.v1` | Cờ đổi | `flagKey` | Mọi DU, `dh-console` |
| EVT-18-04 | `egress.changed.v1` | Danh sách egress đổi | `tenantId` | PH-13, `dh-platform`, `dh-runtime` |
| EVT-18-05, 06 | `dlq.received.v1`, `dlq.poison-detected.v1` | Nhận mục DLQ, phát hiện POISON | `sourceCode` | PH-13, chủ nguồn |
| EVT-18-07 | `dlq.state-changed.v1` | Mục DLQ đổi trạng thái | `dlqId` | PH-13, PH-17 |
| EVT-18-08 | `dlq.threshold-crossed.v1` | Vượt ngưỡng sâu, tuổi, POISON, lỗi phát lại | `sourceCode` | PH-13 (luật cảnh báo) |
| EVT-18-09 | `replay.requested.v1` | Yêu cầu phát lại tới cổng `KAFKA_TOPIC` | `sourceCode` | PH-04, PH-05, PH-06, PH-07, PH-08 |
| EVT-18-10 | `replay-job.state-changed.v1` | Lượt phát lại đổi trạng thái | `jobId` | PH-13, `dh-console` |
| EVT-18-11 | `error-guide.changed.v1` | Hướng dẫn mã lỗi đổi | `errorCode` | PH-17 |
| EVT-18-12, 13 | `notification.bounced.v1`, `notification.failed.v1` | Thư trả lại, gửi lỗi | `recipientRef`, `notificationId` | PH-12, PH-01, PH-13, phân hệ gọi |
| EVT-18-14 | `task.state-changed.v1` | Việc đổi trạng thái | `taskId` | `dh-console`, PH-16 |
| EVT-18-15, 16 | `calendar.changed.v1`, `maintenance-window.changed.v1` | Lịch, cửa sổ bảo trì đổi | `year`, `windowId` | PH-01, 02, 09, 12, 16; PH-02, 04, 10, 15, 20 |
| EVT-18-17, 18 | `incident.opened.v1`, `incident.state-changed.v1` | Sự cố mở hoặc đổi | `incidentId` | PH-13, PH-09, PH-16 |
| EVT-18-19, 20 | `backup.failed.v1`, `restore-verification.completed.v1` | Sao lưu lỗi, kiểm khôi phục xong | `objectRef` | PH-13, PH-16 |
| EVT-18-21, 22 | `tenant-restore.state-changed.v1`, `tenant.restored.v1` | Khôi phục đổi trạng thái, xong | `restoreId`, `tenantId` | PH-13, PH-20; mọi DU xóa đệm |
| EVT-18-23, 24 | `tenant-export.completed.v1`, `merge-transfer.state-changed.v1` | Xuất xong, chuyển sáp nhập đổi | `exportId`, `mergePlanId` | PH-20, PH-13 |
| EVT-18-25, 26, 27 | `migration.run-completed.v1`, `migration.credential-reissue-required.v1`, `cutover.state-changed.v1` | Di trú xong, cần cấp lại thông tin xác thực, cắt chuyển | `runId`, `systemCode`, `groupCode` | PH-13, PH-16, PH-01, PH-03, PH-10 |
| EVT-18-28, 29 | `report.published.v1`, `health.changed.v1` | Báo cáo vận hành, sức khỏe thành phần | `period`, `component` | PH-16, PH-13 |

Sự kiện qua outbox cùng giao dịch, Debezium chuyển lên Kafka (CC-TX-03). Topic lỗi chung `{tenant}.ops.dlq.v1` là đường vào của bản tin lỗi từ phân hệ nguồn (FR-18-013).

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| Bản tin trên `{tenant}.ops.dlq.v1` | `DlqTopicConsumer` kiểm hợp đồng ngữ cảnh, khử trùng, lập chỉ mục; thiếu ngữ cảnh ghi `POISON` | Commit offset chỉ sau khi chỉ mục bền (BR-18-011); chống trùng theo `dlqKey` |
| `{tenant}.event.delivery.dead-lettered.v1` (PH-10) | Liên thông siêu dữ liệu DLQ tầng sự kiện | Không sao chép nội dung (BR-18-016); đề nghị phát lại gọi API-10 |
| EVT-16-03, 04, 05, 07, 09, 14 (PH-16) | Tạo việc duyệt trong "Việc của tôi" hoặc mở sự cố theo quy tắc | Lũy đẳng `eventId:ruleId` (BR-18-028) |
| EVT-17-01 (PH-17) | Cập nhật bộ đệm tham số `17.*` | PH-17 lưu tham số ở PH-18 |
| EVT-19-01, 02, 17 (PH-19) | Mở sự cố hoặc tạo việc về nhà cung cấp thanh toán, chênh lệch đối soát | Một sự cố mở mỗi `sourceRef` (BR-18-036) |
| Sự kiện lỗi, cảnh báo từ PH-13, PH-09 | `IncidentEventConsumer` mở hoặc cập nhật sự cố (API-18-132 `POST /ops/internal/v1/incidents`) | Sự cố có DLCN chuyển PH-09 (`INCIDENT_PH18`) |
| Yêu cầu từ PH-20 (khởi tạo tenant, sáp nhập) | Ghi mặc định tham số (API-18-030), chuyển dữ liệu (API-18-150) | PH-20 điều phối (BR-18-045); EVT-18-21, EVT-18-24 báo ngược |
| EVT-20-01, EVT-20-02, EVT-20-04, EVT-20-06, EVT-20-10, EVT-20-14, EVT-20-15, EVT-20-16 (PH-20) | PH-18 là bên nghe (FRS PH-20 §9): tạo việc, sự cố, thông báo theo quy tắc; ghi mặc định tham số qua API-18-030 | Chạy lại không đổi gì (BR-18-010); hành vi chi tiết là Giả định wiki |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu DDD | Qua | Ghi chú |
|---|---|---|---|---|
| Mọi phân hệ (01…20) | Hạ nguồn của kho tham số | Open Host Service + Published Language (`dh-ops-client`, EVT-18-01) | API-18-027, API-18-028, EVT-18-01 | Mỗi PH sở hữu một không gian tên (ADR-180) |
| PH-04, 05, 06, 07, 08 (nguồn DLQ) | Hai chiều | Customer–Supplier (PH-18 là khách của ngữ cảnh lỗi, nguồn là chủ phát lại) | API-18-035, API-18-076, EVT-18-09 | PH-18 không gọi thẳng đích (ADR-182) |
| PH-10 Sự kiện | Hai chiều | Customer–Supplier | `event.delivery.dead-lettered.v1`, API-10-064 | Liên thông siêu dữ liệu |
| PH-13 Giám sát kiểm toán | Hạ nguồn | Customer–Supplier | EVT-18-05, 08, 17, 19 | Luật cảnh báo, kênh thuộc PH-13 (BR-18-026) |
| PH-17 Trợ lý AI | Hạ nguồn | Open Host Service | API-18-061, API-18-062, EVT-18-11 | `ops:dlq-read`, chỉ đọc |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Customer–Supplier | EVT-18-14, 18, 20, 25, 28 | Chỉ số vận hành; PH-16 phát EVT-16-* mà PH-18 nghe |
| PH-20 Quản trị tenant | Hai chiều | Shared Kernel (tenant, vòng đời) | API-18-030, API-18-150, EVT-18-21, 22, 23, 24; API-20-097, API-20-167 | PH-20 điều phối sáp nhập |
| PH-09 Quyền riêng tư | Hạ nguồn | Customer–Supplier | API-18-130 | Đồng hồ 72 giờ do PH-09 giữ |
| PH-12 Định danh | Hạ nguồn và thượng nguồn | Conformist | EVT-18-12 | Phân giải người nhận, đánh dấu liên hệ |
| PH-03 Cổng API | Hạ nguồn | Customer–Supplier | EVT-18-26, EVT-18-27 | Tuyến cắt chuyển, cấp lại thông tin xác thực |
| Hệ cũ | Thượng nguồn | Anticorruption Layer (`dh-migrate` đọc JDBC chỉ đọc, ghi qua API nhập) | `legacy-sources`, `migration-runs` | BR-18-040, BR-18-043 |
| Máy chủ thư, SMS gateway | Thượng nguồn | Anticorruption Layer (`MailChannel`, `SmsChannel`) | API-18-106 | Thư trả lại phản hồi qua API |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-ops.yaml`](../../../datahub-docs/03-thiet-ke/api/ph18/openapi-ops.yaml); gốc `https://api.{tenantHost}.datahub.example.vn`, nội bộ `https://dh-platform.dh-platform.svc:8443`. Hai nhóm đường: `/api/ops/v1` (người dùng) và `/ops/internal/v1` (danh tính dịch vụ của phân hệ).
- AsyncAPI: [`asyncapi-ops.yaml`](../../../datahub-docs/03-thiet-ke/api/ph18/asyncapi-ops.yaml); EVT-18-01…29, kênh `{tenant}.ops.dlq.v1` và các kênh `{tenant}.event.*` của PH-10 chỉ để tham chiếu.
- Dải lỗi: ERR-18-001…124 (FRS).
- Quy tắc riêng: `Idempotency-Key` cho mọi `POST` đổi dữ liệu, `If-Match` cho `PUT`, `PATCH`, chuyển trạng thái (BR-18-049); lô DLQ tối đa 500 mục, bỏ qua và phân loại hàng loạt tối đa 1.000 mục; bí mật chỉ là tham chiếu OpenBao `kv/dh/{tenant}/...` (BR-18-048); API-18-187 `POST /api/ops/v1/degraded-mode` là API ghi duy nhất còn dùng được ở chế độ chỉ đọc; sự kiện và báo cáo của PH-18 không chứa payload hay dữ liệu cá nhân (BR-18-050).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Aggregate ParamDefinition, DlqMessage, ReplayJob của PH-18

  @BR-18-004 @FR-18-004
  Kịch bản: Khóa bảo mật đổi phải qua bốn mắt
    Biết khóa ★ `18.dlq.reveal.ttl-minutes` đang `ACTIVE` ở tenant `T90`
    Khi `U-T90-TA1` gọi `PUT /api/ops/v1/params/18.dlq.reveal.ttl-minutes`
    Thì tạo đề nghị `PENDING_APPROVAL` và phát EVT-18-02, giá trị hiệu lực chưa đổi

  @BR-18-006 @FR-18-006
  Kịch bản: Đổi tham số phát sự kiện làm mới bộ đệm
    Biết khóa thường `07.rdm.sync-batch` có giá trị 100
    Khi TA ghi giá trị 200 kèm lý do
    Thì tạo phiên bản mới `ACTIVE` và phát EVT-18-01 không mang giá trị khóa ★

  @BR-18-013 @FR-18-015
  Kịch bản: Bản tin thiếu ngữ cảnh thành POISON
    Biết bản tin trên `T90.ops.dlq.v1` thiếu trường bắt buộc của hợp đồng ngữ cảnh
    Khi `DlqTopicConsumer` xử lý
    Thì mục có `status = POISON` kèm danh sách trường thiếu và phát EVT-18-06

  @BR-18-015 @FR-18-016
  Kịch bản: Bản tin trùng khóa chỉ tăng bộ đếm
    Biết mục chưa đóng có `dlqKey` `src-a:flow-1:m-001:ROUTE`
    Khi nhận lại bản tin cùng `dlqKey`
    Thì không tạo mục mới và bộ đếm lần gặp tăng 1

  @BR-18-020 @FR-18-030
  Kịch bản: Kết quả phát lại chỉ ghi một lần theo khóa lũy đẳng
    Biết mục ở `REPLAYING` với khóa `dlqId:1`
    Khi nguồn gọi `POST /ops/internal/v1/replay-results` hai lần cùng khóa
    Thì mục `RESOLVED` một lần và lần hai bị bỏ qua

  @BR-18-021 @FR-18-028
  Kịch bản: Lượt phát lại vượt ngưỡng cần người thứ hai duyệt
    Biết lượt phát lại có số mục vượt `18.dlq.replay.approval-threshold`
    Khi người tạo gọi `POST …/replay-jobs/{jobId}:submit`
    Thì lượt chuyển `PENDING_APPROVAL` và người tạo không tự duyệt được
```

### 7.2. Kiểm thử hợp đồng

| Cặp (dùng → cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| Mọi DU → PH-18 (`params:batch-get`, EVT-18-01) | Pact HTTP và Apicurio BACKWARD | Đọc lô đúng lược đồ; đệm làm mới khi nghe EVT-18-01 |
| Nguồn DLQ → PH-18 (`dlq/messages`, `ops.dlq.v1`) | Pact HTTP, Apicurio BACKWARD | Hợp đồng ngữ cảnh (bảng 4.1b FRS) |
| PH-18 → cổng phát lại của nguồn (EVT-18-09, HTTP) | Pact message, Pact HTTP | Khóa lũy đẳng `dlqId:revision` truyền đủ |
| PH-17 → PH-18 (`error-guides:feed`, DLQ đọc) | Pact HTTP | Scope `ops:dlq-read`, không có thao tác ghi |
| PH-20 → PH-18 (`merge-transfers`, `seed-defaults`) | Pact HTTP | Lũy đẳng `mergePlanId:module:mode` |
| Máy chủ thư, SMS gateway | WireMock | Thư trả lại cứng đưa vào danh sách chặn |
| Hệ cũ (JDBC) | Testcontainers | Tài khoản chỉ `SELECT`, ghi chỉ qua API nhập |
| `openapi-ops.yaml`, `asyncapi-ops.yaml` | Spectral, oasdiff, Apicurio BACKWARD | Lint sạch, không phá vỡ |

### 7.3. Kịch bản sẵn có

Thư mục [`gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph18/gherkin/): `ts-18-01…46.feature` và `uat-van-hanh.feature` (47 tệp). Ma trận ca trong thư mục [`ph18`](../../../datahub-docs/05-kiem-thu/test-case/ph18/).

## 8. Bắt đầu phát triển

Cấu trúc theo SDD §3.1, gốc `apps/platform/src/main/java/vn/datahub/platform/ops`: lõi `common` (`FourEyesGuard`, `HeavyTaskLock`, `OutboxWriter`, `InboxGuard`) và tám module con, mỗi module có `api`, `events`, `internal`. SPI `ReplayPort` ở `dlq.api` có ba hiện thực `KafkaTopicReplayPort`, `HttpReplayPort`, `EventLayerReplayPort`. Job nặng ở ảnh `dh-ops-worker`.

ADR: ADR-180 (kho tham số tập trung), ADR-181 (DLQ hợp nhất, chỉ mục PostgreSQL, payload ở Garage), ADR-182 (phát lại qua lối vào nguồn), ADR-183 (khung di trú `dh-migrate`), ADR-184 (thông báo outbox, SMTP/TLS, SMS); ADR-042 (outbox).

Task đầu tiên (D04-03): TK-SPEC-18-001, TK-SPEC-18-002, TK-DB-18-001, TK-DB-18-002, TK-SEC-18-001, TK-BE-18-000 (khung mô-đun), TK-BE-18-001 (đăng ký lược đồ khóa), TK-BE-18-002 (đọc tham số có đệm); TK-BE-18-026 (API đọc DLQ cho PH-17, PH-13). Vì mọi phân hệ phụ thuộc kho tham số, nên làm nhóm `param` trước. Cổng CI: CI-1…9, RG-1…5.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: danh sách lỗi trong bảng 4.1 chỉ dẫn ERR-00-403, ERR-00-428; mã ERR-18-nnn chi tiết tra ở FRS.
- Giả định wiki: hành vi PH-18 với từng EVT-20-* chỉ biết PH-18 là bên nghe theo FRS PH-20 §9; API-18-030 do PH-20 gọi.
- Giả định wiki: chi tiết việc chọn sự kiện nào mở sự cố tự động (EVT-16-*, EVT-19-*) do quy tắc cấu hình, digest chỉ nêu PH-18 "nhắc" các mã đó.
- CSDL ghi 55 thực thể EN-18-01…55 trong đó EN-18-55 `merge_transfer` theo hợp đồng với PH-20, ngoài EN-18-01…54 của brief chung PH-18 (D03-03-PH18 mục 0).
- ADR-180…184 ở trạng thái đề xuất (D00-02).
