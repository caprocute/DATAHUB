---
trang: bc/PH10
ten: Sự kiện
phan_he: PH-10
ngu_canh: EventGovernance
nguon: D02-03-PH10 FRS (§4, §9.3, Phụ lục A, BR-10, ERR-10), D03-02-PH10 SDD (§2 đến §4.1, §8, §13), D03-03-PH10 CSDL, D03-04-PH10 API, ph10/openapi-event.yaml, ph10/asyncapi-event.yaml, gherkin ph10
cap_nhat: 2026-12-01
---

# PH-10 · Sự kiện (bounded context `EventGovernance`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH10-frs-su-kien.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH10-sdd-su-kien.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH10-csdl-su-kien.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH10-api-su-kien.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph10/openapi-event.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph10/asyncapi-event.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-10 là **ngữ cảnh quản trị sự kiện** của Datahub: dự án tích hợp, topic, lược đồ có phiên bản (Apicurio), bên phát và bên nhận, publication và subscription, duyệt bốn mắt, giao nhận đẩy (webhook ký HMAC) và kéo, hàng đợi lỗi tầng sự kiện (DLQ), phát lại, theo dõi consumer lag, và di trú từ Pulsar của hệ cũ. PH-10 quyết định ai được phát, ai được nhận, theo lược đồ nào; nó không phải là hạ tầng vận chuyển.

**Phân biệt với Kafka hạ tầng.** Cụm Kafka (KRaft, Strimzi, ba broker, `replicas 3`, `min.insync.replicas 2`) và Apicurio là hạ tầng nền tảng; PH-13 giám sát sức khỏe cụm. Vai trò của PH-10 là lớp quản trị trên đó: nó **ghi khai báo vào kho Git của tenant** (`KafkaTopic`, `KafkaUser`) để Strimzi và Argo CD cấp phát, không có quyền quản trị cụm (ADR-072). Cơ chế outbox + Debezium chuyển sự kiện của mọi phân hệ (kể cả 16 sự kiện của chính PH-10) cũng là hạ tầng chung, không thuộc PH-10.

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 2.0 Tích hợp và sự kiện |
| DU | `dh-integration` (control plane) + `dh-runtime` (data plane) + Kafka (Strimzi) |
| Module Modulith, package | `event`, `vn.datahub.integration.event`; data plane `vn.datahub.runtime.event` |
| Schema | `ph10_event` (RLS theo `tenant_id`) |
| Nhóm REST | `/api/event/v1` (control plane, qua APISIX); API nội bộ `runtime/*` cho `dh-runtime` |
| Miền topic | `{tenant}.event.{thực-thể}.{sự-kiện}.v1` (sự kiện của PH-10); topic nghiệp vụ do PH-10 cấp phát theo `{tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}` |
| Đợt | Bước 1 đến 4 trong W2 đến W4 (song song PH-04, PH-05), bước 5 đến 6 ở W5 đến W6; FR-10-048, 071 là "đợt sau" |
| Quy mô | 76 FR, 36 BR, EN-10-01…20, API-10-001…121, 16 EVT (EVT-10-01…16) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Dự án tích hợp | `EventProject` (EN-10-01) | Nhóm các topic thuộc một đơn vị chủ quản | Dự án phần mềm |
| Topic | `Topic` (EN-10-02), `topicName` | Kênh sự kiện đã khai báo, duyệt, cấp phát; loại `BUSINESS`, `CDC`, `SYSTEM`, `DLQ` | Topic Kafka vật lý |
| Lược đồ, phiên bản lược đồ | `EventSchema`, `SchemaVersion` (EN-10-03, 04) | Hợp đồng dữ liệu của topic, lưu ở Apicurio, mỗi topic đúng một lược đồ (BR-10-011) | Lược đồ CSDL |
| Bên phát, bên nhận | `Publisher`, `Subscriber` (EN-10-05, 06) | Bên tham gia: `SYSTEM` (HTTT), `INTERNAL_SERVICE` (DU), `FLOW` (luồng PH-04) | Producer, consumer Kafka |
| Publication | `Publication` (EN-10-07) | Quyền phát của một bên phát trên một topic, sau duyệt | Hành động phát một bản tin |
| Subscription | `Subscription` (EN-10-08) | Quyền nhận của một bên nhận trên một topic, kèm kiểu giao nhận | Subscription Pulsar |
| Kiểu giao tiếp, kiểu giao nhận | `CommType` (EN-10-15), `deliveryMode` | Tổ hợp hợp lệ (`partyType`, `commType`, `deliveryMode`) theo phụ lục A.2.8 (BR-10-017): đẩy webhook, kéo API, Kafka ngoài, nội bộ | Giao thức mạng |
| Khóa ký webhook | `SigningKey` (EN-10-09) | Bí mật HMAC-SHA256 của subscription, ở OpenBao, hiển thị một lần (BR-10-027) | Khóa mật mã PH-09 |
| Yêu cầu duyệt | `ApprovalRequest` (EN-10-10) | Bản ghi duyệt bốn mắt cho topic, lược đồ, publication, subscription, phát lại | Quy trình PH-11 |
| DLQ tầng sự kiện | `DlqEntry` (EN-10-12) | Mục bản tin giao thất bại, giữ cho đến khi xử lý (BR-10-024) | DLQ của luồng PH-04, DLQ nội bộ outbox |
| Lượt phát lại | `ReplayRequest` (EN-10-13) | Phát lại theo khoảng offset, thời gian, đặt lại offset hoặc mục DLQ, có lý do và duyệt (BR-10-028) | Retry giãn dần |
| Consumer lag | `LagSample` (EN-10-14) | Độ chậm của nhóm tiêu thụ; cảnh báo theo ngưỡng | Độ trễ mạng |
| Cầu nối di trú | `MigrationBridge`, `LegacyMapping` (EN-10-19, 18) | Cầu Pulsar sang Kafka tạm thời trong giai đoạn di trú (ADR-073) | Cầu nối bộ điều hợp PH-05 |
| Phiên bản chính của topic | `.v{n}` | Thay đổi phá vỡ phải tạo topic `.v{n+1}` (BR-10-013, ADR-070) | Phiên bản lược đồ |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 ghi các aggregate và bất biến; mỗi aggregate có cột `version` (khóa lạc quan), lệnh từ API mang `If-Match`.

| Aggregate (gốc) | Thực thể, value object bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `EventProject` | `event_project` (EN-10-01) | Mã duy nhất trong tenant kể cả `ARCHIVED`, bất biến, không dùng lại (BR-10-003); lưu trữ chỉ khi không còn topic mở | `version`, `If-Match` |
| `Topic` | `topic` (EN-10-02), cấu hình phân vùng, lưu giữ, dọn, định tuyến | Tên theo `TopicNamePolicy` (BR-10-002); hệ số nhân bản 3, `min.insync.replicas` 2 hằng (BR-10-004); phân vùng chỉ tăng (BR-10-005); `orderingRequired` đòi `KEY_HASH` hoặc `SINGLE_PARTITION` (BR-10-006); người dùng không sửa topic `CDC`, `SYSTEM` (BR-10-030); mỗi topic một DLQ `{topicName}.dlq` (BR-10-023) | Một topic; chuyển trạng thái qua phương thức aggregate |
| `EventSchema` + `SchemaVersion` | `event_schema`, `schema_version` (EN-10-03, 04) | Một lược đồ mỗi topic (BR-10-011); `BACKWARD` mặc định, `NONE` chỉ cho topic chưa từng `ACTIVE` (BR-10-012); không sửa phiên bản `ENABLED` (BR-10-013); sự kiện chỉ mang định danh khi có DLCN (BR-10-014); không vô hiệu phiên bản mới nhất (BR-10-015) | Một lược đồ; bản đăng ký Apicurio chỉ `dh-integration` ghi |
| `Publisher`, `Subscriber` | `publisher`, `subscriber` (EN-10-05, 06) | Tổ hợp `partyType`, `commType`, `deliveryMode` hợp lệ (BR-10-017); một bên `SYSTEM` mỗi cặp (`systemCode`, `commType`) | `version` |
| `Publication` | `publication` (EN-10-07) | Duy nhất (`publisherCode`, `topicName`) khi chưa `REVOKED`; topic `RESTRICTED`, `SENSITIVE` chỉ bên `SYSTEM` đạt cấp độ ATTT (BR-10-019); topic `DEPRECATED` không nhận quan hệ mới (BR-10-016) | `version`; scope OAuth chỉ cấp khi `ACTIVE` (BR-10-020) |
| `Subscription` + `SigningKey` | `subscription`, `signing_key` (EN-10-08, 09) | Duy nhất (`subscriberCode`, `topicName`); `workerCount` ≤ min(số phân vùng, tham số tối đa) (BR-10-025); tối đa một khóa `ACTIVE` và một `PREVIOUS`; endpoint webhook chỉ HTTPS, trong egress, không chuyển hướng (BR-10-026); nhóm tiêu thụ đặt tên theo phụ lục, không tự đặt lại vị trí (BR-10-022) | `version`; bí mật ký chỉ ở OpenBao |
| `ApprovalRequest` | `approval_request` (EN-10-10) | Bốn mắt, kể cả với TA (BR-10-010); một yêu cầu `PENDING` mỗi (`targetType`, `targetCode`, `requestType`); tự duyệt chỉ cho máy và quan hệ nội bộ (BR-10-031); nhập, di trú không tạo đối tượng `ACTIVE` trực tiếp (BR-10-032) | `version` |
| `DlqEntry` | `dlq_entry`, `dlq_payload` (EN-10-12) | Chỉ `PURGED` sau `REPLAYED` hoặc `DISCARDED` và hết thời gian giữ; `NEW` không tự xóa (BR-10-024) | Một mục; nội dung mã hóa transit |
| `ReplayRequest` | `replay_request` (EN-10-13) | Một lượt `APPROVED` hoặc `RUNNING` mỗi subscription; `RESET_OFFSET` đòi `PAUSED` (BR-10-028) | `version` |
| `LegacyMapping`, `MigrationBridge` | `legacy_mapping`, `migration_bridge` (EN-10-18, 19); tác vụ nhập `ManifestImportJob` (EN-10-20) | Không hai cầu nối ngược chiều cùng cặp topic đang chạy; có hạn dùng (BR-10-033); không di trú thông tin xác thực (BR-10-034) | `version` |

: Aggregate của PH-10

Dữ liệu vận hành (không phải aggregate): `DeliveryStat` và lượt lỗi `DeliveryFailure` (EN-10-11), `CommType`, `RoutingMode` và bật tắt theo tenant (EN-10-15, 16), hạn mức `TenantEventQuota` (EN-10-17; tổng phân bổ không vượt trần, BR-10-029).

```mermaid
classDiagram
  class EventProject
  class Topic
  class EventSchema
  class SchemaVersion
  class Publisher
  class Subscriber
  class Publication
  class Subscription
  class SigningKey
  class ApprovalRequest
  class DlqEntry
  class ReplayRequest
  EventProject "1" ..> "*" Topic : projectCode
  Topic "1" *-- "1" EventSchema
  EventSchema "1" *-- "*" SchemaVersion
  Publisher "1" ..> "*" Publication : publisherCode
  Subscriber "1" ..> "*" Subscription : subscriberCode
  Topic "1" ..> "*" Publication : topicName
  Topic "1" ..> "*" Subscription : topicName
  Subscription "1" *-- "*" SigningKey
  Subscription "1" ..> "*" DlqEntry : subscriptionCode
  Subscription "1" ..> "*" ReplayRequest : subscriptionCode
  ApprovalRequest ..> Topic : targetCode
  ApprovalRequest ..> Subscription : targetCode
```

Hình cho thấy `Topic` sở hữu lược đồ, còn publication, subscription chỉ trỏ tới topic và bên tham gia bằng mã; `ApprovalRequest` là aggregate riêng trỏ tới đối tượng cần duyệt.

### 3.2. Vòng đời

Topic là aggregate chính; vòng đời có bước cấp phát bất đồng bộ qua GitOps (SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> DRAFT: tạo
  DRAFT --> PENDING_APPROVAL: submit, lược đồ v1 đạt kiểm tra
  PENDING_APPROVAL --> DRAFT: reject hoặc withdraw
  PENDING_APPROVAL --> PROVISIONING: approve bốn mắt, commit Git
  DRAFT --> PROVISIONING: tự duyệt máy CDC, SYSTEM
  PROVISIONING --> ACTIVE: Strimzi báo Ready
  PROVISIONING --> FAILED: quá hạn, lỗi
  FAILED --> PROVISIONING: retry-provisioning
  FAILED --> DRAFT: cancel-provisioning
  ACTIVE --> DEPRECATED: deprecate kèm kế nhiệm, sunsetAt
  ACTIVE --> RETIRED: retire
  DEPRECATED --> RETIRED: retire khi hết subscription
```

`ACTIVE` chỉ đến khi đối soát thấy tài nguyên `Ready`; topic `DEPRECATED` không nhận subscription mới, `RETIRED` không phát, không nhận (BR-10-016), và topic còn mục DLQ `NEW` không bị xóa khỏi cụm (BR-10-024). Subscription có vòng đời tương tự cộng nhánh vận hành.

```mermaid
stateDiagram-v2
  [*] --> PENDING_APPROVAL: đề nghị, endpoint đã xác minh 24 giờ
  PENDING_APPROVAL --> PROVISIONING: approve bốn mắt
  PENDING_APPROVAL --> REJECTED: reject
  PROVISIONING --> ACTIVE: cấp nhóm tiêu thụ
  PROVISIONING --> FAILED: lỗi, retry
  ACTIVE --> PAUSED: pause
  PAUSED --> ACTIVE: resume
  ACTIVE --> SUSPENDED: SO, PH-01, ngắt mạch, BLOCK
  SUSPENDED --> ACTIVE: resume sau khắc phục
  ACTIVE --> REVOKED: revoke
  PAUSED --> REVOKED: revoke
  SUSPENDED --> REVOKED: revoke
```

`suspendSource` ghi nguồn tạm ngừng (`SECURITY`, `PH01`, `CIRCUIT_BREAKER`, `DELIVERY_BLOCKED`, `MANUAL`) để chỉ nguồn tương ứng mới tiếp tục được; ngắt mạch có thể tự về (API-10-119). Các máy khác:

| Đối tượng | Chuyển trạng thái |
|---|---|
| `SchemaVersion` | `DRAFT` → `PENDING_APPROVAL` → `ENABLED` hoặc `REJECTED`; `ENABLED` → `DEPRECATED` → `DISABLED` |
| `Publication` | `PENDING_APPROVAL` → `ACTIVE` hoặc `REJECTED`; `ACTIVE` ↔ `SUSPENDED`; → `REVOKED` |
| `Publisher`, `Subscriber` | `ACTIVE` ↔ `SUSPENDED`; → `RETIRED` |
| `SigningKey` | `ACTIVE` → `PREVIOUS` (khi xoay) → `REVOKED`; thu hồi khẩn: `ACTIVE` → `REVOKED` và sinh khóa mới |
| `ReplayRequest` | `PENDING_APPROVAL` → `APPROVED` → `RUNNING` → `COMPLETED`, `FAILED`, `CANCELLED` |
| `DlqEntry` | `NEW` → `REPLAY_PENDING` → `REPLAYED` (hoặc về `NEW`); `NEW` → `DISCARDED`; → `PURGED` khi hết giữ |
| `MigrationBridge` | `PENDING_APPROVAL` → `RUNNING` → `STOPPED`, `ERROR`, `EXPIRED`; `LegacyMapping` `PROPOSED` → `PLANNED` → `BRIDGING` → `CUT_OVER` → `CLOSED` hoặc `ROLLED_BACK` |

: Máy trạng thái khác của PH-10

### 3.3. Value object và kiểu chuẩn

| Value object | Ghi chú |
|---|---|
| Tên topic | Chữ thường, ≤ 200 ký tự; `BUSINESS` theo mẫu `{tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}`; `CDC`, `SYSTEM` có 2 đến 4 đoạn giữa; miền dành riêng và tiền tố `dh.`, `platform.` chỉ nhận đăng ký máy (BR-10-002, 030) |
| `partitionKey`, chế độ định tuyến | `KEY_HASH`, `SINGLE_PARTITION`…; bản tin thiếu khóa bị từ chối khi `orderingRequired` (BR-10-006) |
| Phong bì CloudEvents | `id` (ULID), `source` thuộc HTTT của token (BR-10-021), `dhtenant` do nền tảng ghi đè; chế độ `CLOUDEVENTS_STRUCTURED`, `CLOUDEVENTS_BINARY` |
| Mức tương thích | `BACKWARD` mặc định (BR-10-012) |
| Cursor | Ký HMAC phía máy chủ, gắn lease; API kéo xác nhận bằng ack, nack |
| Điểm bắt đầu | Offset hoặc thời điểm, ghi khi duyệt (FR-10-040) |
| `Idempotency-Key` | 16 đến 128 ký tự, hiệu lực 24 giờ; khác thân trả ERR-10-037 |

Kiểu chuẩn T-* ở D00-01 §5; tên topic và CloudEvents theo D00-04 §4.

## 4. Hành vi

### 4.1. Lệnh

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR) |
|---|---|---|---|---|---|
| Tạo dự án, lưu trữ | API-10-002, API-10-005 | `EventProject` | BR-10-003 | không | ERR-10-010 |
| Tạo topic, gửi duyệt | API-10-009, API-10-012 | `Topic` | BR-10-002, 004, 006 | không | ERR-10-005, 011 |
| Duyệt tạo topic | API-10-059 | `ApprovalRequest`, `Topic` | BR-10-010 | EVT-10-01 khi `ACTIVE` | ERR-10-029 |
| Thử lại, hủy cấp phát | API-10-013, API-10-014 | `Topic` | — | EVT-10-01 | ERR-10-006 |
| Đề nghị đổi cấu hình topic | API-10-015 | `Topic` | BR-10-005 | EVT-10-02 | ERR-10-013, 047 |
| Ngừng khuyến nghị, ngừng dùng topic | API-10-016, API-10-017 | `Topic` | BR-10-016, 024 | EVT-10-03, EVT-10-04 | ERR-10-006 |
| Tạo phiên bản chính mới của topic | API-10-018 | `Topic` | BR-10-013 | EVT-10-01 | ERR-10-047 |
| Kiểm tra, gửi duyệt phiên bản lược đồ | API-10-026, API-10-027 | `SchemaVersion` | BR-10-012, 013, 014 | EVT-10-05 khi `ENABLED` | ERR-10-015, 017, 019 |
| Vô hiệu phiên bản lược đồ | API-10-029 | `SchemaVersion` | BR-10-015 | EVT-10-02 | ERR-10-006 |
| Đăng ký bên phát, bên nhận | API-10-033, API-10-038 | `Publisher`, `Subscriber` | BR-10-017 | không | ERR-10-021, 023 |
| Tạm ngừng, thu hồi bên tham gia | API-10-036, API-10-093 | `Publisher` | — | EVT-10-07, 09 theo quan hệ | ERR-10-006 |
| Đề nghị publication | API-10-043 | `Publication` | BR-10-016, 019 | không | ERR-10-025, 051 |
| Tạm ngừng, thu hồi publication | API-10-045, API-10-097 | `Publication` | BR-10-020 | EVT-10-07 | ERR-10-006 |
| Đề nghị subscription | API-10-047 | `Subscription` | BR-10-016, 017, 019, 026 | không | ERR-10-025, 027 |
| Tạm dừng, thu hồi subscription | API-10-050, API-10-099 | `Subscription` | — | EVT-10-09 | ERR-10-006 |
| Xoay khóa ký | API-10-054, API-10-100 | `SigningKey` | BR-10-027 | EVT-10-13 | ERR-10-117 |
| Duyệt, từ chối yêu cầu | API-10-059, API-10-101 | `ApprovalRequest` | BR-10-010 | EVT-10-06, EVT-10-08 khi kích hoạt | ERR-10-007, 029 |
| Đề nghị phát lại | API-10-064 | `ReplayRequest` | BR-10-028 | EVT-10-12 khi kết thúc | ERR-10-031, 033, 035 |
| Loại bỏ mục DLQ | API-10-062 | `DlqEntry` | BR-10-024 | không | ERR-10-036 |
| Đề nghị, dừng cầu nối di trú | API-10-113, API-10-114 | `MigrationBridge` | BR-10-033 | EVT-10-16 | ERR-10-041 |
| Chuyển hẳn, quay lui ánh xạ | API-10-078, API-10-116 | `LegacyMapping` | FR-10-075 | EVT-10-15 | ERR-10-041 |
| Phát một sự kiện (data plane) | API-10-079 | không ghi aggregate | BR-10-007, 008, 011, 020, 021 | bản tin lên topic | ERR-10-101, 103, 105, 107 |
| Xác nhận, báo lỗi lô kéo (data plane) | API-10-081, API-10-082 | `DlqEntry` (khi nack) | BR-10-022, 024 | EVT-10-11 (gộp 1 phút) | ERR-10-109 |
| Kiểm tra quyền cho luồng PH-04 | API-10-071 | đọc | BR-10-018, 020 | không | ERR-10-025 |

: Lệnh chính của PH-10

Nhóm API-10-085…090, 119 là lệnh nội bộ của `dh-runtime` (báo cáo giao nhận, tạm ngừng do ngắt mạch, nhận chạy phát lại, báo trạng thái cầu nối).

### 4.2. Truy vấn và mô hình đọc

Có 44 truy vấn GET: danh sách và chi tiết dự án, topic, lược đồ (so sánh, tải), bên tham gia, quan hệ, DLQ, lag, thống kê giao nhận, sơ đồ kết nối, dashboard sự kiện. Data plane đọc từ **ảnh chụp cấu hình runtime** (`RuntimeConfigCache`, Caffeine cộng ảnh chụp Valkey, nạp bằng API-10-073) nên cổng sự kiện và bộ giao nhận vẫn chạy khi control plane ngừng (SDD §4.12). Tra cứu lược đồ cho bên ngoài đi qua `RegistryProxy` chỉ đọc (API-10-084, FR-10-024). Bản sao chỉ đọc giữ từ BC khác: trạng thái HTTT từ PH-01 (nạp bằng API-01-063 và đối chiếu mỗi giờ, kèm EVT-01-03, EVT-01-04), danh sách luồng của PH-04 (`FlowQueryApi`), tham số `10.*` từ PH-18 (đệm 60 giây). Bộ thu lag (`LagCollector`) lấy mẫu `LagSample` bằng khóa phân tán và `AlertEvaluator` đánh giá ngưỡng.

### 4.3. Sự kiện miền

Ghi bằng outbox, `ce_type = vn.datahub.event.{thực-thể}.{sự-kiện}`, `ce_id` là ULID sinh lúc ghi outbox nên phát lại vẫn cùng `id` (SDD §8.2). Khóa theo FRS §9.3.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-10-01 | `{tenant}.event.topic.activated.v1` | Topic sang `ACTIVE` | `topicName` | PH-04, PH-05, PH-02, PH-13, PH-16 |
| EVT-10-02 | `{tenant}.event.topic.changed.v1` | Cấu hình topic, mức tương thích, trạng thái phiên bản lược đồ đổi | `topicName` | `dh-runtime`, PH-04, PH-13 |
| EVT-10-03 | `{tenant}.event.topic.deprecated.v1` | Topic sang `DEPRECATED` (kèm kế nhiệm, `sunsetAt`) | `topicName` | PH-04, PH-02, PH-18 |
| EVT-10-04 | `{tenant}.event.topic.retired.v1` | Topic sang `RETIRED` | `topicName` | PH-04, PH-05, PH-02, PH-13, PH-16 |
| EVT-10-05 | `{tenant}.event.schema.version-enabled.v1` | Phiên bản lược đồ `ENABLED` | `topicName` | `dh-runtime`, PH-04 (DataMapper), PH-05, PH-15 |
| EVT-10-06 | `{tenant}.event.publication.activated.v1` | Publication `ACTIVE` | `publicationCode` | PH-04, PH-13, PH-16 |
| EVT-10-07 | `{tenant}.event.publication.state-changed.v1` | Tạm ngừng, tiếp tục, thu hồi publication | `publicationCode` | PH-04, PH-13, PH-18 |
| EVT-10-08 | `{tenant}.event.subscription.activated.v1` | Subscription `ACTIVE` | `subscriptionCode` | `dh-runtime`, PH-04, PH-13 |
| EVT-10-09 | `{tenant}.event.subscription.state-changed.v1` | Tạm dừng, tiếp tục, tạm ngừng, thu hồi, đổi tham số có hiệu lực | `subscriptionCode` | `dh-runtime`, PH-04, PH-13, PH-18 |
| EVT-10-10 | `{tenant}.event.subscription.lag-alerted.v1` | `alertState` đổi mức | `subscriptionCode` | PH-13, PH-18 |
| EVT-10-11 | `{tenant}.event.delivery.dead-lettered.v1` | Có mục DLQ mới (gộp 1 phút) | `subscriptionCode` | PH-18, PH-13 |
| EVT-10-12 | `{tenant}.event.replay.completed.v1` | Lượt phát lại `COMPLETED`, `FAILED`, `CANCELLED` | `replayCode` | PH-18, PH-13 |
| EVT-10-13 | `{tenant}.event.signing-key.rotated.v1` | Xoay, thu hồi khóa ký (không mang giá trị khóa) | `subscriptionCode` | `dh-runtime`, PH-13 |
| EVT-10-14 | `{tenant}.event.compliance.violated.v1` | Vi phạm lược đồ của bên phát Kafka trực tiếp vượt ngưỡng trong 15 phút | `publicationCode` | PH-13, PH-18 |
| EVT-10-15 | `{tenant}.event.migration.cut-over.v1` | Ánh xạ di trú chuyển hẳn hoặc quay lui | `mappingId` | PH-13, PH-18 |
| EVT-10-16 | `{tenant}.event.bridge.state-changed.v1` | Cầu nối di trú đổi trạng thái | `bridgeCode` | PH-13, PH-18 |

: Sự kiện miền của PH-10

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-01-03, EVT-01-04 (PH-01: HTTT đổi trạng thái) | `PartySyncConsumer` tạm ngừng hoặc tiếp tục bên tham gia và quan hệ có `suspendSource = PH01` | Chỉ tiếp tục khi HTTT `ACTIVE`; ghi ảnh chụp đối chiếu hằng giờ |
| EVT-05-11 (PH-05: lược đồ CDC đổi) | `CdcSchemaChangeConsumer` đăng ký phiên bản lược đồ CDC, topic CDC tự duyệt | FR-10-066, 068; tên topic CDC do PH-10 cấp qua `TopicRegistrationApi` |
| EVT-04-09 (PH-04: luồng đổi) | Cập nhật phụ thuộc luồng, bên tham gia loại `FLOW` | `PartySyncConsumer` |
| EVT-20-01, EVT-20-04 (PH-20: tenant tạo, đổi trạng thái) | `TenantBootstrapper` khai báo nền: hạn mức, principal nội bộ, ACL tiền tố, topic hệ thống; đóng băng thay đổi khi tenant tạm ngừng (ERR-10-039) | Báo bước `S06_EVENTING` bằng API-20-166 |
| EVT-18-01 (PH-18: đổi tham số) | Làm mới ngay tham số `10.*` | Đệm 60 giây qua `dh-ops-client` |
| Kết quả giao nhận từ `dh-runtime` | `DeliveryStatIngestor` ghi thống kê theo phút; lệnh tạm ngừng do ngắt mạch mang `configVersion`, bỏ qua khi cũ | Idempotent theo (`subscriptionCode`, `windowStart`) |
| Bản tin vào `{topicName}.dlq` | `DlqIngestor` tạo `DlqEntry` và phát EVT-10-11 gộp 1 phút | Chỉ mục duy nhất theo nguồn và `attempts` |

Mọi consumer ghi `inbox_event` theo `ce_id` trong cùng giao dịch, bản trùng thì bỏ.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-04 Tích hợp | Hai chiều | Customer–Supplier; PH-10 là Open Host Service | `EventPermissionApi`, `EventCatalogApi`, API-10-071, 072, EVT-10-01…09 | VR-10 kiểm quyền luồng; Kamelet `dh-kafka-source`, `dh-kafka-sink` đọc cấu hình topic |
| PH-05 Bộ điều hợp | Hạ nguồn | Open Host Service + Published Language | `TopicRegistrationApi`, API-10-009, 023, EVT-05-11 | Topic CDC tự duyệt |
| PH-01 Kết nạp HTTT | Thượng nguồn | Conformist | `SystemRegistryApi`, EVT-01-03, EVT-01-04, API-01-063 | PH-10 theo trạng thái HTTT |
| PH-12 Định danh, phân quyền | Thượng nguồn | Customer–Supplier | Keycloak Admin API, bundle OPA | Scope `topic:{tên}:publish`, `:subscribe` (BR-10-020) |
| PH-13 Giám sát, kiểm toán | Hạ nguồn | Published Language | OTLP, outbox kiểm toán, EVT-10-* | Cũng giám sát cụm Kafka hạ tầng |
| PH-18 Vận hành | Hai chiều | Customer–Supplier | API-10-060…065 (màn DLQ chung), EVT-10-03, 07, 09…12, 14, 15; EVT-18-01 | Xử lý DLQ, phát lại ở vận hành; tham số `10.*` |
| PH-20 Quản trị tenant | Hai chiều | Customer–Supplier | EVT-20-01, 04, API-20-166 | Khai báo nền cho tenant mới |
| PH-02 Danh mục dịch vụ | Hạ nguồn | Published Language | EVT-10-01, 03, 04 | Công bố topic như dịch vụ sự kiện |
| PH-15 Cổng nhà phát triển | Hạ nguồn | Published Language | EVT-10-01, 05; tra cứu lược đồ | Hiển thị dịch vụ sự kiện |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Published Language | EVT-10-01, 04, 06 | Chỉ tiêu theo topic |
| PH-06, PH-07, PH-08, PH-09 | Hạ nguồn | Published Language | Quy ước topic, lược đồ Apicurio | Các BC này phát sự kiện miền của mình bằng outbox, đăng ký topic và lược đồ ở PH-10 (FR-10-067) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`ph10/openapi-event.yaml`](../../../datahub-docs/03-thiet-ke/api/ph10/openapi-event.yaml); gốc `/api/event/v1`, trong cụm `dh-integration.dh-control.svc:8080`. Cổng sự kiện của data plane đứng sau APISIX và định tuyến theo tiền tố `topicName` hoặc `subscriptionCode`.
- AsyncAPI: [`ph10/asyncapi-event.yaml`](../../../datahub-docs/03-thiet-ke/api/ph10/asyncapi-event.yaml), 16 kênh sự kiện, listener `internal` (mTLS, ACL tiền tố tenant) và `external` (khi bật `10.external-kafka.enabled`, SASL OAUTHBEARER hoặc mTLS), kênh webhook giả lập cho HTTT.
- Dải lỗi: ERR-10-001…054 (control plane), ERR-10-101…121 (data plane; ERR-10-111…119 chỉ ghi ở lượt lỗi, DLQ).
- Quy tắc riêng: lệnh tạo nhận `Idempotency-Key` (khác thân trả ERR-10-037); lệnh sửa dùng `If-Match`, lệch trả `412` ERR-10-007; bí mật ký (API-10-054, 100, 120) bắt buộc tiêu đề `Cache-Control` không lưu đệm (BR-10-027); webhook ký HMAC-SHA256 kèm `Webhook-Id` để bên nhận chống trùng (BR-10-009, ADR-044); phát sự kiện qua API và kéo có giới hạn hạn mức (ERR-10-107); phân quyền PERM-10-* (ví dụ `PERM-10-operate`).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Quản trị topic, lược đồ và quan hệ phát, nhận

  @BR-10-002 @FR-10-008
  Kịch bản: Tên topic phải đúng mẫu và đúng tiền tố tenant
    Biết người dùng "ie01" thuộc tenant T68
    Khi gửi lệnh tạo topic "t69.hotich.giaykhaisinh.created.v1"
    Thì hệ thống trả lỗi ERR-10-005 và không tạo topic

  @BR-10-005 @FR-10-011
  Kịch bản: Không giảm số phân vùng
    Biết topic "t68.hotich.giaykhaisinh.created.v1" đang "ACTIVE" với 6 phân vùng
    Khi gửi đề nghị đổi số phân vùng thành 3
    Thì hệ thống trả lỗi ERR-10-013

  @BR-10-010 @FR-10-009
  Kịch bản: Người tạo topic không tự duyệt
    Biết "ie01" đã tạo và gửi duyệt topic ở trạng thái "PENDING_APPROVAL"
    Khi chính "ie01" gửi lệnh duyệt
    Thì hệ thống trả lỗi theo quy tắc bốn mắt và topic vẫn "PENDING_APPROVAL"

  @BR-10-013 @FR-10-015
  Kịch bản: Thay đổi phá vỡ phải tạo phiên bản topic mới
    Biết lược đồ phiên bản 2 của topic đã "ENABLED"
    Khi gửi lược đồ mới xóa một trường bắt buộc
    Thì hệ thống trả lỗi ERR-10-047 và gợi ý tạo topic ".v2"

  @BR-10-020 @FR-10-032
  Kịch bản: Thu hồi publication chặn phát ngay từ lượt sau
    Biết publication "ACTIVE" cho HTTT "HT-YTE" trên một topic
    Khi quản trị thu hồi publication đó
    Thì EVT-10-07 được phát và lệnh phát tiếp theo của HTTT bị từ chối ERR-10-101 hoặc ERR-10-103

  @BR-10-024 @FR-10-049
  Kịch bản: Bản tin giao thất bại vào DLQ trước khi commit offset
    Biết subscription đẩy tới endpoint trả lỗi vĩnh viễn 4xx
    Khi bộ giao nhận xử lý bản tin
    Thì bản tin được ghi vào "{topicName}.dlq" chắc chắn rồi mới commit offset và EVT-10-11 được phát

  @BR-10-028 @FR-10-051
  Kịch bản: Đặt lại offset chỉ khi subscription đang tạm dừng
    Biết subscription ở trạng thái "ACTIVE"
    Khi gửi đề nghị phát lại kiểu "RESET_OFFSET"
    Thì hệ thống trả lỗi ERR-10-035 hoặc từ chối vì subscription chưa "PAUSED"
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| Lược đồ giá trị mọi topic | Apicurio BACKWARD | Tương thích ngược; thay đổi phá vỡ chỉ qua topic `.v{n+1}` (BR-10-012, 013) |
| PH-04 → PH-10 (`permissions:check`, API-10-071) | Pact HTTP | `ALLOWED`, `PENDING`, `DENIED` đúng lý do |
| PH-05 → PH-10 (đăng ký topic CDC, API-10-009, 023) | Pact HTTP | Idempotent theo `topicName`, tự duyệt đúng điều kiện |
| PH-10 → HTTT nhận (webhook ký) | Microcks/WireMock giả lập đầu nhận | Chữ ký HMAC đúng, hai chữ ký khi xoay khóa, thử lại giãn dần |
| `dh-runtime` → PH-10 (`runtime/*`) | Pact HTTP | Lệnh mang `configVersion`, bản cũ bị bỏ |
| PH-10 → PH-01 (`SystemRegistryApi`) | Pact HTTP | Đồng bộ trạng thái HTTT |
| Cổng sự kiện (API phát, API kéo) | Spectral + oasdiff, kiểm thử tải | Không phá vỡ; giới hạn hạn mức đúng (ERR-10-107) |

### 7.3. Kịch bản sẵn có

[`05-kiem-thu/test-case/ph10/gherkin/`](../../../datahub-docs/05-kiem-thu/test-case/ph10/gherkin/): 35 tệp TS-10-01…35 và một tệp nghiệm thu người dùng. Tiêu biểu: TS-10-01 (dự án), TS-10-04 (đổi cấu hình topic đang hoạt động), TS-10-07 (tương thích lược đồ Apicurio và topic `.v{n+1}`), TS-10-10 (publication: duyệt, scope, ACL), TS-10-13 (subscription, xác minh endpoint), TS-10-19 (giao nhận nội bộ và hợp đồng PH-04), TS-10-22 (độ trễ tiêu thụ), TS-10-25 (hợp đồng PH-05, CDC tự duyệt), TS-10-28 (di trú Pulsar), TS-10-34 (chịu lỗi, hỗn loạn).

## 8. Bắt đầu phát triển

Control plane: module `vn.datahub.integration.event` trong `dh-integration` (cùng DU với `flow` của PH-04 và `adapter` của PH-05, khác module Modulith): `api/` (`EventPermissionApi`, `EventCatalogApi`, `TopicRegistrationApi`), `web/` (kể cả `web/runtime` cho `dh-runtime`), `events/` (EVT-10-01…16), `internal/` gồm `project`, `topic`, `schema`, `party`, `publication`, `subscription`, `approval`, `provisioning`, `access`, `signing`, `dlq`, `replay`, `lag`, `stats`, `catalog`, `quota`, `settings`, `machine`, `tenancy`, `exchange`, `migration`, `idempotency`. Luật Modulith: `event` chỉ import `flow.api`, `adapter.api`, `platform.api`; chỉ gói `provisioning` dùng client Kubernetes (chỉ đọc) và Kafka Admin; không lớp nào ngoài `signing` có kiểu `SigningSecret`.

Data plane: `vn.datahub.runtime.event` trong `dh-runtime` với hai mô-đun `gateway` (API phát, API kéo, lease, cursor) và `delivery` (bộ giao nhận webhook: `PartitionWorker`, `WebhookSigner`, `EgressGuard`, `RetryPolicy`, `SubscriptionBreaker`, `DlqWriter`); một ảnh, hai vai `DH_EVENT_ROLE=gateway` hoặc `dispatcher` ở hồ sơ `event-native`; Kamelet `dh-kafka-source`, `dh-kafka-sink`, `dh-pulsar-bridge-*`.

ADR liên quan: ADR-004 (Kafka), ADR-044 (ký webhook HMAC), ADR-070 (tương thích lược đồ, phiên bản topic), ADR-071 (giao nhận đẩy, kéo qua `dh-runtime`), ADR-072 (cấp phát topic và ACL qua GitOps), ADR-073 (cầu nối Pulsar), ADR-001 và ADR-002 (Modulith, Camel). Theo mẫu PH-07 ([mục 8](PH07-danh-muc.md#8-bắt-đầu-phát-triển)): tenant từ token, RLS phiên, `ETag` + `If-Match`, outbox cùng giao dịch, kiểm thử rò rỉ chéo tenant (SEC-87, `LeakProbeScheduler`).

Lộ trình SDD §13.1: bước 1 dự án, topic, lược đồ, Apicurio, GitOps → 2 bên phát, bên nhận, publication, API phát → 3 subscription, giao nhận đẩy, khóa ký → 4 API kéo, Kafka ngoài, nội bộ, VR-10, đăng ký máy cho PH-05 → 5 DLQ, phát lại, lag, hạn mức → 6 xuất khai báo, di trú Pulsar. Task đầu tiên (D04-03): TK-SPEC-10-001 gói đặc tả, TK-SPEC-10-002 khóa hợp đồng, TK-DB-10-001 khung schema, TK-DB-10-003 bảng `event_project`, `topic`, `event_schema`, `schema_version`, TK-SEC-10-001 chính sách PERM-10-*, TK-BE-10-000 khung module, rồi TK-BE-10-001 trở đi; tích hợp TK-INT-10-001 (PH-01), TK-INT-10-002 (PH-04), TK-INT-10-003 (PH-05). Cổng CI-1…9 áp dụng, kèm Apicurio BACKWARD (CI) và kiểm thử rò rỉ tenant.

## 9. Giả định và điểm cần đồng bộ

- Lệch quy ước: D00-04 §4 (nêu trong brief chung) ghi DLQ `{tenant}.ops.dlq.v1`, còn PH-10 FRS BR-10-023 tạo DLQ riêng mỗi topic `{topicName}.dlq`; wiki theo PH-10 cho DLQ tầng sự kiện, `ops.dlq` có thể là DLQ của outbox nội bộ; cần đồng bộ D00-04.
- Lệch giữa các phân hệ: lỗi xung đột `If-Match` là `412` ở PH-10 (ERR-10-007) và PH-07 (ERR-07-018) nhưng `409` ở PH-06, PH-08, PH-09 (ERR-06-004, ERR-08-004, ERR-09-004); D00-04 có lỗi nền ERR-00-412.
- Lệch giữa các phân hệ: gọi lặp `Idempotency-Key` khác thân trả `422` ở PH-10 (ERR-10-037) nhưng `409` ở PH-06, PH-08, PH-09 (ERR-06-015, ERR-08-055, ERR-09-081) và PH-07 (ERR-07-022).
- Lệch quy ước: PH-10 chọn miền topic `event` trong `{tenant}.event.*`, trùng tên với khái niệm "sự kiện" chung; chỉ ảnh hưởng tên, giữ nguyên.
- Giả định wiki: kiểu quan hệ DDD mục 5 là phân loại của wiki; tài liệu gốc chỉ nêu hướng gọi (SDD §2.3).
- Lệch nhỏ: dòng PH-20 ở bảng quan hệ cần đối chiếu mã API-10 mà PH-20 gọi (seed nền do `TenantBootstrapper` xử lý từ EVT-20-01, không có API-10 riêng ghi ở SDD §2.3).
- Mở: FR-10-048 (lọc sự kiện và gộp lô khi đẩy) và FR-10-071 (nhập khai báo) thuộc "đợt sau" (PD8 ở D04-03).
