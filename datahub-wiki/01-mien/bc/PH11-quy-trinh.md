---
trang: bc/PH11
ten: Quy trình liên thông
phan_he: PH-11
ngu_canh: Workflow
nguon: D02-03-PH11 (FRS), D03-02-PH11 (SDD §2.3, §4.1, §4.10, §8, §12, §13.4), D03-03-PH11 (CSDL §8.1), D03-04-PH11 (API §1, §4, §5, §6, §7), ph11/openapi-bpm.yaml, ph11/asyncapi-bpm.yaml, D05-02-PH11 và test-case/ph11/gherkin
cap_nhat: 2026-12-01
---

# PH-11 · Quy trình liên thông (bounded context `Workflow`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH11-frs-quy-trinh.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH11-sdd-quy-trinh.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH11-csdl-quy-trinh.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH11-api-quy-trinh.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph11/openapi-bpm.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph11/asyncapi-bpm.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-11 là nơi một hồ sơ liên cơ quan được **điều phối từ đầu đến cuối**: mô hình quy trình BPMN 2.0 do người thiết kế vẽ và được duyệt bốn mắt, phiên chạy trên engine Flowable nhúng, việc giao cho cán bộ với hạn theo lịch làm việc, và Saga bù trừ khi một bước liên cơ quan lỗi. PH-11 chỉ nói "làm gì" (ý định nghiệp vụ); "làm bằng cách nào" thuộc PH-04 (BR-11-002, ADR 112 đề xuất trong SDD §13.4).

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `dh-platform` (engine Flowable chạy trong cùng JVM, không có dịch vụ engine riêng) |
| Module Modulith | `bpm`, package `vn.datahub.platform.bpm` (`api`, `events`, `internal`) |
| Schema | `ph11_bpm` (RLS, bản chiếu, outbox) và `ph11_flowable` (bảng `ACT_*` của engine) |
| Nhóm REST | `/api/bpm/v1` |
| Miền topic | `{tenant}.bpm.*` (20 topic đăng ký ở PH-10, cộng `audit.recorded`) |
| Đợt | PD4 trong D04-03; POC Flowable với Spring Boot 4 chốt ở Q11-20 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Mô hình quy trình | `ProcessModel`, `processKey` | Đối tượng nghiệp vụ có mã ổn định, gồm nhiều phiên bản | Luồng tích hợp (`flow`) của PH-04 |
| Phiên bản mô hình | `ProcessVersion` | Một bản BPMN XML có checksum SHA-256; chỉ `PUBLISHED` được triển khai lên engine | Phiên bản API `v1` |
| Phiên quy trình | `ProcessInstanceView`, `businessKey` | Một lần chạy mô hình cho một hồ sơ; `businessKey` là mã hồ sơ | Phiên đăng nhập của PH-12 |
| Việc người dùng | `UserTask`, bảng `task_index` | Bước chờ cán bộ xử lý, hiện ở hộp "Việc của tôi" | Task kế hoạch `TK-*` của D04-03 |
| Ý định nghiệp vụ | `ServiceIntent`, `intentCode` | Tên hành động (ví dụ `guiTuPhap`) ánh xạ sang luồng PH-04 theo môi trường | Địa chỉ hay giao thức HTTT (PH-11 không biết) |
| Lệnh service task | `ServiceCall`, `commandId` | Lệnh gửi PH-04 qua Kafka, idempotent theo `commandId` (UUID v5, Q11-23) | Lời gọi HTTP đồng bộ |
| Saga, bù trừ | `Saga`, `SagaStep`, `CompensationAction` | Chuỗi hành động nghiệp vụ chạy ngược khi lỗi, không dùng 2PC (BR-11-010) | Rollback giao dịch CSDL |
| Hạn xử lý | `DueTracking`, `WorkingTimeCalculator` | Hạn tính theo ngày làm việc của tenant, giờ `Asia/Ho_Chi_Minh` (BR-11-017) | Timer ISO 8601 của Flowable |
| Lịch làm việc | `BusinessCalendar`, `calendar_day` | Ngày nghỉ, ngày làm bù theo năm và theo tenant | Lịch dương |
| Bốn mắt | `PublishApprovalService` | Người duyệt khác người gửi và khác người sửa cuối (BR-11-004, ADR-046) | Duyệt một bước trong một phân hệ |
| Sự cố engine | `Incident` | Job hết lượt thử, kết quả không tương quan được, phiên tắc | Sự cố vận hành chung của PH-18 |
| Tiến độ công khai | `ProgressService`, `PublicStepMapper` | Chỉ `publicName`, trạng thái công khai, hạn, một câu thông điệp (BR-11-015) | Trạng thái nội bộ của phiên |
| Bản chiếu | `instance_index`, `task_index` | Bản sao đọc của engine để truy vấn; không dùng để quyết định bước kế tiếp | Nguồn sự thật (là engine) |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 nêu "bốn aggregate" xoay quanh mô hình, phiên và việc. Wiki đọc thành các aggregate dưới đây. Cột bất biến chỉ lấy mã BR có trong FRS.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `ProcessModel` | `process_model` (EN-11-01) | BR-11-001, 027 (mẫu `COMMON` chỉ PA quản lý) | `version` của mô hình; `If-Match` ETag |
| `ProcessVersion` (gốc của vòng đời phát hành) | `process_version` (EN-11-02), `publish_request` (EN-11-20), `compensation_action` (EN-11-05), `variable_definition` (EN-11-07), `test_run` (EN-11-26) | BR-11-003, 004, 005, 008, 028; tối đa một bản `PUBLISHED` mỗi mô hình | `DesignerLockService` khóa soạn thảo (ERR-11-016); trigger `tg_frozen` chặn sửa bản đã gửi duyệt |
| `ProcessInstanceView` (phiên) | `instance_index` (EN-11-08), `instance_step` (EN-11-28), `service_call` (EN-11-25), `instance_change` (EN-11-27), `due_tracking` (EN-11-15), `incident` (EN-11-18) | BR-11-006, 007, 021, 022, 036 | `uq_instance_index_live_key` (một hồ sơ một phiên chưa kết thúc), `uq_instance_index_correlation`, `uq_service_call_command` |
| `UserTask` | `task_index` (EN-11-09), `task_comment` (EN-11-10), `task_attachment` (EN-11-11) | BR-11-016, 020, 033, 037 | `version` + `If-Match`; ERR-11-021 khi hai người cùng nhận |
| `Delegation` | `delegation` (EN-11-12) | BR-11-020 (không vòng, tối đa `11.delegation.maxDays`, cùng tenant) | Theo `id` |
| `Saga` | `saga_log` (EN-11-16), `saga_step` (EN-11-17), `saga_skip_request` (EN-11-29) | BR-11-008, 009, 011, 012, 013 | Khóa theo `instance_id`; `ck_saga_step_state` và trigger bất biến |
| `BusinessCalendar` | `business_calendar` (EN-11-13), `calendar_day` (EN-11-14) | BR-11-017, 018 | Theo (`tenant`, năm) |
| `ServiceIntent`, `FormDefinition`, `ProcessTemplate`, `DecisionTable` | `service_intent` (EN-11-04), `form_definition` (EN-11-03), `process_template` (EN-11-06), `decision_table` (EN-11-24) | BR-11-002, 003, 027 | Mỗi bảng một khóa nghiệp vụ; sửa bằng `PUT` kèm `If-Match` |
| `MigrationPlan` | `migration_plan` (EN-11-19) | BR-11-006, 021 | Qua bốn mắt trước khi chạy |

Ngoài ra có hạ tầng nhắn tin: `outbox_event` (EN-11-21), `inbox_message` (EN-11-22), `tenant_setting` (EN-11-23). Wiki coi chúng là hạ tầng của module, không phải aggregate (xem §9).

```mermaid
classDiagram
  class ProcessModel
  class ProcessVersion {
    +status
    +checksum
  }
  class PublishRequest
  class ProcessInstanceView {
    +state
    +businessKey
  }
  class ServiceCall {
    +commandId
  }
  class UserTask
  class DueTracking
  class Saga
  class SagaStep
  class Incident
  ProcessModel "1" --> "*" ProcessVersion
  ProcessVersion "1" --> "*" PublishRequest
  ProcessVersion "1" --> "*" ProcessInstanceView : processVersionId
  ProcessInstanceView "1" --> "*" ServiceCall
  ProcessInstanceView "1" --> "*" UserTask
  ProcessInstanceView "1" --> "*" DueTracking
  ProcessInstanceView "1" --> "*" Saga
  Saga "1" --> "*" SagaStep
  ProcessInstanceView "1" --> "*" Incident
```

Sơ đồ phản ánh SDD §4.1: mọi thực thể vận hành treo vào đúng một phiên, và phiên treo vào đúng một phiên bản đã phát hành. Trong cơ sở dữ liệu, tham chiếu chéo là khóa ngoại cùng schema `ph11_bpm`; sang BC khác chỉ qua mã (ví dụ `businessKey`).

Điểm cần nhớ: nguồn sự thật về trạng thái thực thi là **engine Flowable**; `instance_index` và `task_index` là bản chiếu để truy vấn và báo cáo. Hai nguồn kết nối `ph11_bpm` và `ph11_flowable` không chung giao dịch, nên sự kiện tiến độ phát từ `ProjectionListener` sau khi engine cam kết, có đối soát (SDD §8.2, Q11-21).

### 3.2. Vòng đời

Phiên bản mô hình (SDD §8.1, dòng "Phiên bản mô hình"):

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> IN_REVIEW : submit (kiểm tra FULL không lỗi)
  IN_REVIEW --> PUBLISHED : approve (bốn mắt, triển khai engine thành công)
  IN_REVIEW --> DRAFT : reject, withdraw, triển khai lỗi
  PUBLISHED --> DEPRECATED : bản mới thay thế hoặc deprecate
  DEPRECATED --> RETIRED : không còn phiên chạy (ERR-11-037)
  RETIRED --> [*]
```

Chỉ bản `PUBLISHED` nhận phiên mới (BR-11-006, 028); bản đã gửi duyệt không sửa được, muốn sửa phải tạo nháp mới (BR-11-005).

Phiên (SDD §8.1, dòng "Phiên"):

```mermaid
stateDiagram-v2
  [*] --> RUNNING
  RUNNING --> SUSPENDED : suspend
  SUSPENDED --> RUNNING : resume
  RUNNING --> COMPENSATING : lỗi bước hoặc hủy kèm bù trừ
  SUSPENDED --> COMPENSATING
  COMPENSATING --> COMPENSATED : Saga SUCCEEDED
  COMPENSATING --> FAILED : Saga PARTIAL
  RUNNING --> COMPLETED : hết quy trình
  RUNNING --> CANCELLED : hủy
```

Khi `COMPENSATING`, mọi thao tác khác bị từ chối bằng ERR-11-030. Bước Saga có máy trạng thái riêng: `PENDING → RUNNING → DONE | FAILED`; `FAILED → RUNNING` khi còn lượt thử hoặc `→ MANUAL` khi hết `11.saga.maxRetries`; `MANUAL → DONE` (kèm `evidence[]`) hoặc `SKIPPED` (người khác duyệt đề nghị bỏ qua, BR-11-012). Việc có `UNASSIGNED → ASSIGNED → DELEGATED → COMPLETED`; hạn có `ON_TIME → DUE_SOON | OVERDUE | PAUSED` (SDD §8.1).

### 3.3. Value object và kiểu chuẩn

| VO | Ghi chú |
|---|---|
| `processKey`, `businessKey`, `intentCode`, `commandId` | Định danh nghiệp vụ; `commandId` xác định, sinh bởi `CommandIdFactory` |
| `Due` = `{value, unit}` | `unit` theo ngày làm việc hoặc ngày lịch; giờ ISO 8601 có múi `+07:00` (API §1) |
| Phân loại biến | `SENSITIVE` mã hóa envelope theo ADR-032, `RESTRICTED` che với người thiếu quyền (BR-11-014, DD-08) |
| `checksum` | SHA-256 của BPMN XML (BR-11-005) |
| `ProgressPublic` | Dạng chiếu công khai: `publicName`, trạng thái, hạn, thông điệp (BR-11-015) |
| Tham số `11.*` | 32 tham số theo tenant, có trần nền tảng đặt ở `COMMON` (BR-11-024) |

Kiểu chuẩn T-* của D00-01 §5 dùng cho mã tenant, thời điểm và định danh trong hợp đồng; xem OpenAPI cho kiểu cụ thể.

## 4. Hành vi

### 4.1. Lệnh

Chọn các lệnh đổi trạng thái aggregate. Số API theo `API-11-nnn`; đường dẫn dưới `/api/bpm/v1`.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Gửi duyệt phát hành | API-11-016 `POST /models/{processKey}/versions/{version}:submit` | `ProcessVersion` | Kiểm tra tĩnh `FULL` không lỗi; BR-11-003, 008 | EVT-11-21 (kiểm toán) | ERR-11-010, 012, 013 |
| Duyệt phát hành, triển khai | API-11-020 `POST /publish-requests/{id}:approve` | `ProcessVersion` | BR-11-004, 005 | EVT-11-01 | ERR-11-005, 046 |
| Từ chối phát hành | API-11-021 `…:reject` | `ProcessVersion` | Lý do bắt buộc (BR-11-033) | EVT-11-21 | ERR-11-007 |
| Ngừng dùng phiên bản | API-11-022 `…:deprecate` | `ProcessVersion` | BR-11-028 | EVT-11-21 | ERR-11-037, 038 |
| Thu hồi phiên bản | API-11-023 `…:retire` | `ProcessVersion` | Không còn phiên chạy | EVT-11-02 | ERR-11-037 |
| Khởi tạo phiên | API-11-049 `POST /instances` | `ProcessInstanceView` | BR-11-007 (idempotent), BR-11-006 | EVT-11-03 | ERR-11-017, 018, 019, 020, 041, 051 |
| Tạm dừng, tiếp tục phiên | API-11-056 `:suspend`, API-11-057 `:resume` | `ProcessInstanceView` | BR-11-018 (dừng tính hạn) | EVT-11-07 | ERR-11-006, 023 |
| Hủy phiên | API-11-058 `:cancel` | `ProcessInstanceView` | Có thể kèm bù trừ | EVT-11-06, EVT-11-13 | ERR-11-024, 030 |
| Đề nghị sửa biến, chuyển bước | API-11-059 `POST /instances/{instanceId}/changes`, duyệt API-11-061 | `ProcessInstanceView` | BR-11-021 (bốn mắt, lý do) | EVT-11-21 | ERR-11-005, 032, 033 |
| Duyệt và chạy di trú | API-11-066 `POST /migration-plans/{id}:approve` | `ProcessInstanceView` | BR-11-006, 021 | EVT-11-21 | ERR-11-026, 031 |
| Nhận việc | API-11-074 `POST /tasks/{taskId}:claim` | `UserTask` | BR-11-016 | EVT-11-09 | ERR-11-021, 022 |
| Hoàn thành việc | API-11-076 `POST /tasks/{taskId}:complete` | `UserTask` | BR-11-016, 020, 033; `Idempotency-Key` | EVT-11-10, EVT-11-04 | ERR-11-007, 022, 023 |
| Chuyển việc | API-11-078 `POST /tasks/{taskId}:transfer` | `UserTask` | BR-11-020 | EVT-11-09 | ERR-11-024 |
| Tạo ủy quyền | API-11-080 `POST /delegations` | `Delegation` | BR-11-020 | EVT-11-21 | ERR-11-025 |
| Trả về, yêu cầu bổ sung | API-11-087 `:return`, API-11-088 `:request-supplement` | `UserTask` | BR-11-018, 033 | EVT-11-09 | ERR-11-026, 007 |
| Kích hoạt bù trừ thủ công | API-11-098 `POST /instances/{instanceId}:compensate` | `Saga` | BR-11-009, 011 | EVT-11-13, 14, 15 | ERR-11-030, 110, 112 |
| Thử lại, xử lý thủ công bước bù trừ | API-11-099 `:retry`, API-11-100 `:resolve-manual`, API-11-101 `:skip`, API-11-132 `:approve-skip` | `Saga` | BR-11-012; người duyệt bỏ qua khác người đề nghị | EVT-11-14, EVT-11-15 | ERR-11-005, 110 |
| Thử lại, bỏ qua sự cố | API-11-111 `:retry`, API-11-112 `:ignore` | `Incident` | Lý do bỏ qua từ 20 ký tự | EVT-11-16 | ERR-11-006 |
| Gửi thông điệp tương quan | API-11-069 `POST /messages` | `ProcessInstanceView` | Khóa tương quan | EVT-11-04 | ERR-11-049 |

Danh mục đầy đủ (137 operation) ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

### 4.2. Truy vấn và mô hình đọc

- Bản chiếu `instance_index`, `task_index` phục vụ danh sách, tìm kiếm, hộp việc, báo cáo đúng hạn (FR-11-021, 035, 050). `ProjectionReconciler` đối soát với engine.
- Tiến độ cho Cổng DVC: `GET /progress/{businessKey}` (API-11-104), đệm Valkey, qua `PublicStepMapper` và `PiiMaskGuard` nên không lộ ý định, mã luồng, lỗi kỹ thuật, tên cán bộ (BR-11-015). Client không được phép nhận 404 để không lộ tồn tại (ERR-11-035).
- Truy vấn engine luôn lọc `tenantId` Flowable; bảng `ACT_*` không truy cập ngoài dịch vụ PH-11 (BR-11-032).
- Phạm vi xem: TA, TO, AU, VW cả tenant; cán bộ chỉ phiên có việc của mình hoặc đơn vị mình (BR-11-031).
- Nhà cung cấp việc cho hộp "Việc của tôi" của PH-00: API-11-125 (không mang giá trị biến).

### 4.3. Sự kiện miền

Tất cả qua outbox cùng giao dịch `ph11_bpm` (BR-11-023, ADR-042, ADR-059), khóa phân vùng theo bảng.

| EVT | Topic | Phát khi | Khóa | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-11-01 | `{tenant}.bpm.model.published.v1` | Phát hành mô hình | `processKey` | PH-13, PH-10 |
| EVT-11-02 | `{tenant}.bpm.model.retired.v1` | Thu hồi phiên bản | `processKey` | PH-13 |
| EVT-11-03 | `{tenant}.bpm.instance.started.v1` | Phiên khởi tạo | `businessKey` | DVC, HTTT một cửa, PH-13 |
| EVT-11-04 | `{tenant}.bpm.instance.step.completed.v1` | Hoàn thành một bước | `businessKey` | DVC (tiến độ), HTTT một cửa |
| EVT-11-05 | `{tenant}.bpm.instance.completed.v1` | Phiên hoàn thành | `businessKey` | DVC, PH-01, PH-07, PH-19 |
| EVT-11-06 | `{tenant}.bpm.instance.cancelled.v1` | Phiên bị hủy | `businessKey` | DVC, phân hệ khởi tạo |
| EVT-11-08 | `{tenant}.bpm.task.created.v1` | Tạo việc | `businessKey` | Hộp việc, HTTT một cửa |
| EVT-11-10 | `{tenant}.bpm.task.completed.v1` | Hoàn thành việc | `businessKey` | Hộp việc, PH-13 |
| EVT-11-12 | `{tenant}.bpm.task.overdue.v1` | Việc quá hạn | `businessKey` | PH-13, thông báo |
| EVT-11-14 | `{tenant}.bpm.saga.compensation.completed.v1` | Bù trừ xong | `businessKey` | PH-13, DVC |
| EVT-11-15 | `{tenant}.bpm.saga.compensation.failed.v1` | Bù trừ thất bại (mức P1) | `businessKey` | PH-13 |
| EVT-11-16 | `{tenant}.bpm.incident.opened.v1` | Mở sự cố | `businessKey` | PH-13 |
| EVT-11-17 | `{tenant}.bpm.service.requested.v1` | Gửi lệnh service task | `businessKey` | PH-04 |
| EVT-11-18, EVT-11-19 | `{tenant}.bpm.service.completed.v1`, `{tenant}.bpm.service.failed.v1` | PH-04 trả kết quả (PH-04 phát, PH-11 nhận) | `businessKey` | PH-11 |
| EVT-11-20 | `{tenant}.bpm.notification.requested.v1` | Yêu cầu gửi thông báo (BR-11-030) | `businessKey` | Kênh thông báo, PH-03 |
| EVT-11-21 | `{tenant}.bpm.audit.recorded.v1` | Ghi dấu kiểm toán | `objectId` | PH-13 |

Còn EVT-11-07 (`instance.suspended`), EVT-11-09 (`task.assigned`), EVT-11-11 (`task.due-soon`), EVT-11-13 (`saga.compensation.started`) cùng quy ước. Payload không bao giờ có giá trị biến (BR-11-014); ràng buộc `ck_outbox_event_no_value` chặn ở CSDL.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-11-18 (PH-04 hoàn thành) | `ResultConsumer` tương quan theo `commandId`, đẩy phiên đi tiếp | Chống trùng bằng `inbox_message` khóa (`tenant`, `consumer`, `messageId`); trùng ghi ERR-11-104 rồi bỏ qua |
| EVT-11-19 (PH-04 thất bại) | Nhánh biên BPMN, hoặc `SagaCoordinator` bù trừ, hoặc mở `incident` | Lỗi kỹ thuật PH-04 tự thử, PH-11 không thử lại để khỏi nhân đôi lệnh (SDD §8.4) |
| Thông điệp đến trước khi phiên chờ | Giữ `UNCORRELATED` tới `expires_at` | Quá hạn thành sự cố, không xóa lặng lẽ (ERR-11-103) |
| Sự kiện khởi tạo từ PH-10 (FR-11-019) | `StartCoordinator` khởi tạo phiên | Sai dạng ghi ERR-11-120; idempotent theo (`tenant`, `processKey`, `businessKey`) |
| Job Flowable hết lượt thử | Mở `incident` `JOB_FAILED` | Giãn `PT30S`, `PT2M`, `PT10M`; ERR-11-107 |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| [PH-04 Tích hợp](PH04-tich-hop.md) | Hạ nguồn (PH-04 thực thi) | Customer–Supplier; PH-11 là khách hàng | EVT-11-17, EVT-11-18, EVT-11-19 | Chỉ truyền ý định, không biết HTTT (BR-11-002); BR-11-003 yêu cầu luồng đã phát hành |
| [PH-12 Định danh và phân quyền](PH12-dinh-danh-phan-quyen.md) | Thượng nguồn | Conformist | OIDC, OPA, `PERM-11-*`, scope `bpm.*` | Giải ứng viên, đơn vị, quản lý để leo thang; nhóm dự phòng `11.task.fallbackGroup` (ERR-11-113) |
| [PH-10 Sự kiện](PH10-su-kien.md) | Hai chiều | Open Host Service + Published Language | 20 topic `{tenant}.bpm.*`, API-11-126 | Khởi tạo phiên từ sự kiện (FR-11-019) |
| [PH-13 Giám sát và kiểm toán](PH13-giam-sat-kiem-toan.md) | Hạ nguồn | Published Language | EVT-11-01, 02, 03, 05, 10, 12, 13…16, 21; OTLP | EVT-11-15 mức P1 |
| [PH-01 Kết nạp HTTT](PH01-ket-nap-httt.md), [PH-07](PH07-danh-muc.md), [PH-19](PH19-thanh-toan.md) | Hạ nguồn | Customer–Supplier; PH-11 là nhà cung cấp | API-11-049, EVT-11-05, 06 | Duyệt nhiều cấp `DUYET_KET_NAP_HTTT` |
| [PH-03 Cổng API](PH03-cong-api.md) | Hai chiều | Open Host Service | Token máy, EVT-11-20 | Cổng DVC và HTTT một cửa vào qua APISIX |
| [PH-17 Trợ lý AI](PH17-tro-ly-ai.md) | Thượng nguồn | Customer–Supplier | API-11-124 (gọi API-17-190, 191) | Gợi ý, quá `11.ai.timeoutSeconds` trả rỗng (BR-11-029) |
| [PH-09 Quyền riêng tư](PH09-quyen-rieng-tu.md) | Thượng nguồn | Conformist | `PERM-09-unmask`, phân loại biến | Che biến theo phân loại |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-bpm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph11/openapi-bpm.yaml), 137 operation (`API-11-001…137`). Đường gốc `/api/bpm/v1`.
- AsyncAPI: [`asyncapi-bpm.yaml`](../../../datahub-docs/03-thiet-ke/api/ph11/asyncapi-bpm.yaml), 21 kênh, CloudEvents, tương thích BACKWARD (ADR-070).
- Ba mặt giao tiếp: người dùng qua BFF (OIDC + PKCE, quyền `PERM-11-*`); máy công khai trong TTDL (`client_credentials`, scope `bpm.*`, client nằm trong `allowedStarters`); Kafka (mTLS, ACL theo tiền tố tenant, scope `bpm.service.worker`).
- ERR: dải 001…051 trả qua API, dải 101…125 là lỗi runtime ghi nhật ký, không trả cho người gọi. Lỗi nền dùng ERR-00-401, 403, 428.
- Quy tắc riêng: `Idempotency-Key` (UUID, giữ 24 giờ) cho tạo, khởi tạo, hoàn thành việc, xuất, giao lại hàng loạt; cùng khóa khác thân trả ERR-11-051. `If-Match` bắt buộc trên `PUT`, `PATCH` và hành động có phiên bản. Phân trang `page`/`size` (≤ 100), không phải con trỏ. Tác vụ dài trả `202` kèm `jobId`.
- Hạn mức khởi tạo `11.instance.startRatePerClient` (mặc định 50 lượt/s mỗi client), vượt trả ERR-11-041 kèm `Retry-After`.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Vòng đời mô hình và phiên (mức aggregate)

  @BR-11-004 @FR-11-008
  Kịch bản: Người gửi không tự duyệt phát hành
    Biết phiên bản `LT_KHAI_SINH` v3 ở `IN_REVIEW` do `ie.t68.01` gửi duyệt
    Khi `ie.t68.01` gọi `POST /publish-requests/{id}:approve`
    Thì trả 403 ERR-11-005 và phiên bản vẫn `IN_REVIEW`

  @BR-11-005 @BR-11-006 @FR-11-008
  Kịch bản: Phát hành bản mới không đổi phiên đang chạy
    Biết phiên `HS-01` đang chạy trên v2 và v3 đã được người khác duyệt
    Khi v3 chuyển `PUBLISHED`
    Thì v2 thành `DEPRECATED` và phát EVT-11-01
    Và `HS-01` vẫn chạy trên v2

  @BR-11-007 @FR-11-018
  Kịch bản: Khởi tạo trùng hồ sơ
    Biết hồ sơ `HS-02` ở tenant T90 đã có phiên chưa kết thúc trên `LT_KHAI_SINH`
    Khi gọi lại `POST /instances` cùng `businessKey` với `Idempotency-Key` mới
    Thì trả phiên đang có hoặc ERR-11-018, không tạo phiên thứ hai

  @BR-11-016 @FR-11-036
  Kịch bản: Hai người cùng nhận một việc
    Biết việc `UNASSIGNED` có hai ứng viên
    Khi cả hai gọi `:claim` cùng lúc
    Thì đúng một người thành công, người kia nhận ERR-11-021

  @BR-11-011 @BR-11-012 @FR-11-051
  Kịch bản: Bù trừ thất bại chuyển thủ công
    Biết bước `guiBHYT` đã `COMPLETED` có bù trừ và PH-04 trả lỗi mỗi lần bù
    Khi hết `11.saga.maxRetries` lượt thử
    Thì bước Saga thành `MANUAL`, phát EVT-11-15 và phiên thành `FAILED`

  @BR-11-014 @FR-11-016
  Kịch bản: Biến Nhạy cảm không lộ trong sự kiện
    Biết phiên có biến `cccd` phân loại `SENSITIVE`
    Khi việc hoàn thành và phát EVT-11-10
    Thì payload không có khóa `variables` hay `formData`
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-04 → PH-11 (EVT-11-17) và PH-11 → PH-04 (EVT-11-18, 19) | Apicurio BACKWARD + Pact message (cặp rủi ro cao, theo QT-CT-03) | Chỉ thêm trường tùy chọn trong `v1`; `commandId` trùng là cùng lệnh (Q11-23) |
| Cổng DVC, PH-01, PH-07, PH-19 → PH-11 (API-11-049, 104) | Spectral + oasdiff; Pact HTTP cho PH-01 | Không phá vỡ trong `v1` (CI-5) |
| PH-11 → PH-12 (nhóm, đơn vị) | Pact HTTP | Rơi về đệm 5 phút khi PH-12 chậm |
| PH-11 → PH-04 (danh mục luồng khi kiểm tra tĩnh) | Microcks/WireMock giả lập danh mục luồng | ERR-11-012 khi luồng chưa phát hành |

### 7.3. Kịch bản sẵn có

[`test-case/ph11/gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph11/gherkin/) có 35 tệp `ts-11-01…35.feature` và `uat-quy-trinh.feature` (tệp sinh từ D05-02-PH11, không sửa tay). Tiêu biểu: TS-11-05 phát hành bốn mắt, TS-11-07 thực thi bước tự động qua PH-04, TS-11-18 điều phối bù trừ Saga, TS-11-25 cô lập tenant, TS-11-28 idempotency, TS-11-31 hạn theo lịch (bộ 200 ca), TS-11-35 nghiệm thu đầu cuối `LT_KHAI_SINH` và `DUYET_KET_NAP_HTTT`.

## 8. Bắt đầu phát triển

Cấu trúc module (SDD §3.1) tại `apps/platform/src/main/java/vn/datahub/platform/bpm`:

| Gói | Nội dung |
|---|---|
| `api`, `events` | `BpmStartApi`, `BpmTaskApi`, `BpmProgressApi`; sự kiện EVT-11-01…17, 20 |
| `internal/model`, `resource` | `ModelService`, `VersionService`, `StaticCheckEngine` (mỗi `ruleCode` một lớp), `PublishApprovalService`, `IntentService`, `CompensationRegistry` |
| `internal/engine`, `runtime` | `TenantEngineFacade`, `VariableCipher`, `StartCoordinator`, `ProjectionListener` |
| `internal/bridge` | `ServiceTaskBehavior`, `CommandIdFactory`, `ResultConsumer` |
| `internal/task`, `due`, `saga`, `progress`, `ops` | Việc, hạn, Saga, tiến độ công khai, sự cố |
| `internal/web`, `persistence` | Controller RFC 9457, `OutboxWriter`, `InboxStore` |

`package-info.java` khai `@ApplicationModule(allowedDependencies = {"shared", "iam::api", "notify::api"})`; module khác chỉ import `api` và `events` (CC-MOD-01…05, ArchUnit).

- ADR: ADR-001 (Modulith), ADR-003 (RLS), ADR-007 (Flowable), ADR-032 (mã hóa envelope), ADR-041, ADR-042 (idempotency, inbox, outbox), ADR-046 (bốn mắt), ADR-059 (Debezium). Đề xuất 110 đến 114 chỉ nằm trong SDD §13.4, chưa có tệp ADR.
- Task đầu tiên trong D04-03: `TK-SPEC-11-001`, `TK-SPEC-11-002` (khóa hợp đồng), `TK-SPEC-11-003`, rồi `TK-DB-11-001` đến `TK-DB-11-004` (khung schema, mô hình, phiên), `TK-BE-11-000` (khung module), `TK-SEC-11-001` (PERM-11), `TK-BE-11-018` (khởi tạo phiên), `TK-BE-11-028`, `TK-BE-11-029` (cầu nối PH-04), `TK-BE-11-051` (Saga), `TK-INT-11-001` (tích hợp PH-10).
- Cổng CI: CI-1 (kiểm mã), CI-5 (hợp đồng), cùng RG-1…5 của D05-01.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: coi `ProcessVersion` là gốc aggregate của vòng đời phát hành (SDD §4.1 gom chung với `ProcessModel`); tách như vậy khớp bất biến "tối đa một bản `PUBLISHED`" và trigger `tg_frozen`. Cần xác nhận với nhóm PH-11.
- Giả định wiki: `Delegation`, `BusinessCalendar`, `MigrationPlan` được tách aggregate riêng vì có khóa và vòng đời riêng trong CSDL; SDD không gọi tên chúng là aggregate.
- Lệch số lượng: FRS đếm 20 sự kiện (SDD §1.6, API §4 nói "20 topic đăng ký" nhưng 21 EVT); SDD §8.2 ghi EVT-11-01…17, 20, 21; D03-04 §1.6 nói 127 operation còn §7 báo 137 mã. Lấy D03-04 §7 (137) làm chuẩn.
- Lệch số bảng: SDD §1.6 nói 27 bảng, CSDL §3 có 32 bảng, EN-11-01…28 cộng EN-11-29…31 (`saga_skip_request`, `legal_hold`, `compliance_sample_run`), `shedlock` không có mã EN.
- Lệch tên miền lỗi: D03-04-PH11 §1 ghi `type = https://datahub.example.vn/errors/{code}`; quy ước D00-04 §4 là `https://datahub.gov.vn/errors/ERR-{PH}-{nnn}`. Theo D00-04.
- Tên module: wiki dùng `bpm` theo SDD; tên bounded context `Workflow` là tên wiki.
- Câu hỏi mở nên theo dõi: Q11-20 (Flowable với Spring Boot 4), Q11-22 (tách async executor), Q11-27 (WS-BPEL thật), Q11-28 (độ trễ outbox ≤ 10 giây), Q11-29 (nguồn lịch nghỉ lễ).
