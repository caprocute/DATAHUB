---
trang: bc/PH04
ten: Lõi tích hợp và trình thiết kế luồng
phan_he: PH-04
ngu_canh: Integration
nguon: D02-03-PH04 (BR, FR, EN, EVT, ERR), D03-02-PH04 (SDD §1.4, §2.1, §2.3, §3.1, §3.2, §4.6, §5.5, §6.1, §9, §10), D03-03-PH04 (CSDL), D03-04-PH04, openapi-integration.yaml, openapi-integration-internal.yaml, asyncapi-integration.yaml, D04-03-01
cap_nhat: 2026-12-01
---

# PH-04 · Lõi tích hợp và trình thiết kế luồng (bounded context `Integration`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH04-frs-tich-hop.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH04-sdd-tich-hop.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH04-csdl-tich-hop.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH04-api-tich-hop.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration.yaml) · [OpenAPI nội bộ](../../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration-internal.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph04/asyncapi-integration.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-04 là nơi kỹ sư tích hợp của tỉnh thiết kế, chạy thử, duyệt bốn mắt và phát hành các luồng Apache Camel nối HTTT với nhau và với Nền tảng chia sẻ, điều phối dữ liệu quốc gia (NDXP). Phân hệ thay Bus (Camel agent qua JMX) và Productivity Tooling (kéo thả sinh XML) của hệ cũ. Bốn điểm chốt: luồng chỉ vào runtime qua kho Git của tenant và Argo CD (BR-04-012); trình thiết kế tự làm theo mô hình Kaoto và dùng catalog đúng phiên bản runtime (ADR-060, 061); chạy thử bằng Camel thật trong sandbox (ADR-064); khung chín chặng là thư viện, không phải quy ước (ADR-062).

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 2.0 Tích hợp và sự kiện |
| Đơn vị triển khai (DU) | `dh-integration` (control plane) cộng `dh-runtime` (data plane); thêm `dh-runtime-sandbox`; trình thiết kế ở `dh-console` (`features/integration`) |
| Module Modulith, package | `flow`, `vn.datahub.integration.flow` (control); `vn.datahub.runtime.*` (runtime: `control`, `sql`) |
| Schema | `ph04` trên `pg-core` (RLS theo `tenant_id`) |
| Nhóm REST | `/api/integration/v1` (người dùng qua BFF), `/internal/v1` (trong cụm, mTLS) |
| Miền topic | `{tenant}.integration.*`; topic nền tảng `dh.integration.runtime.*`; nhật ký kết nối `{tenant}.audit.connection-log.v1` |
| Đợt | Giả định wiki: phần soạn, duyệt, phát hành ở PD2; nhân bản, quản lý không gian, một số tích hợp (PH-09, PH-11) ở PD4 theo D04-03 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Không gian làm việc | `Workspace` (EN-04-01) | Nhóm luồng và thành viên, giới hạn quyền sửa, duyệt (BR-04-021) | Tenant |
| Luồng | `Flow` (EN-04-02), `flowCode` | Một luồng tích hợp, mã bất biến trong tenant (BR-04-001) | Route Camel; luồng nghiệp vụ PH-11 |
| Phiên bản luồng | `FlowVersion` (EN-04-03) | Đơn vị duyệt và phát hành, bất biến từ lúc gửi duyệt (BR-04-016) | Phiên bản API ở PH-02 |
| Khung chín chặng | Kamelet nền, `routeConfiguration` | `receive` tới `respond`: tiếp nhận, kiểm tra lược đồ, ủy quyền, chuyển đổi, làm giàu, định tuyến, gửi đích, ghi vết, phản hồi (BR-04-002) | Chuỗi chốt của gateway PH-03 |
| Cây tài nguyên | `ResourceTree`, `StepNode` | Nguồn sự thật trong trình duyệt, theo mô hình Kaoto (ADR-060) | Cây DOM, nút XYFlow |
| Quay vòng YAML | `YamlCanonicalizer`, băm SHA-256 | Mở YAML lên sơ đồ rồi lưu lại, băm không đổi (BR-04-006) | Chuyển XML hệ cũ |
| Catalog | `CatalogService`, `catalogVersion` | Danh mục thành phần sinh cho đúng phiên bản Camel Quarkus của runtime (BR-04-020) | Danh mục dịch vụ PH-02 |
| Hồ sơ runtime | `ProfileResolver` (`native`, `legacy-jvm`) | Tập thành phần biên dịch vào một ảnh `dh-runtime` | Hồ sơ quy mô `QM-*` |
| Sandbox | `dh-runtime-sandbox`, `TestRun` (EN-04-07) | Chạy thử Camel thật, đích bị thay bằng mô phỏng (ADR-064) | Mô phỏng trong trình duyệt (`SIMULATED`) |
| Triển khai | `Deployment` (EN-04-06) | Một phiên bản lên một môi trường `TEST`, `STAGING`, `PROD` | Triển khai hạ tầng |
| Lệnh điều khiển | `RuntimeCommand` (EN-04-10) | `PAUSE`, `RESUME`, `EMERGENCY_STOP` ký Ed25519 qua Kafka (ADR-065) | Lệnh API thường |
| Truy cập CSDL có kiểm soát | Kamelet `dh-sql-ro-source`, `dh-sql-ro-action` | Đọc trực tiếp CSDL nghiệp vụ theo Q359, chỉ đọc, có kiểm toán (ADR-067, BR-04-015) | SQL vào CSDL control plane (cấm) |
| Kho cấu hình | `dh-flows-{tenant}` | Kho Git YAML luồng theo tenant, nguồn của Argo CD (ADR-068) | Kho mã nguồn dự án |

## 3. Mô hình miền

### 3.1. Aggregate

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán |
|---|---|---|---|
| `Workspace` | `WorkspaceMember` | Quyền sửa, duyệt giới hạn khi `04.workspace.enforce` bật; TA, PA không bị giới hạn (BR-04-021); mã không gian duy nhất (ERR-04-028) | `version`, `If-Match` |
| `Flow` | chỉ mục `flow_route_index`, `flow_endpoint_index`, `flow_reference` (EN-04-04); trạng thái tổng hợp | Mã duy nhất trong tenant, không đổi, mã đã gỡ giải phóng sau 30 ngày (BR-04-001); mã route duy nhất trong namespace runtime, đường dẫn HTTP duy nhất trong tenant (BR-04-011); gỡ kiểm phụ thuộc (ERR-04-017) | `version`; trạng thái luồng tính lại sau mỗi sự kiện phiên bản, triển khai, lệnh |
| `FlowVersion` | định nghĩa YAML, `flow_mapping`, `flow_version_contributor`, `Review` (EN-04-05), `EditSession` (EN-04-09) | Tối đa một phiên bản mở, đã gửi duyệt là bất biến (BR-04-016); không bí mật (BR-04-003, ERR-04-010); chín chặng cho luồng đối ngoại (BR-04-002, ERR-04-012); có lần chạy thử `PASSED` không mô phỏng trên đúng băm (BR-04-004, ERR-04-014); bốn mắt (BR-04-005, ERR-04-015); catalog đúng phiên bản (BR-04-020, ERR-04-042) | `If-Match` lúc lưu nháp (ERR-04-006); `UPDATE … WHERE status = …` cho chuyển trạng thái; phiên soạn mềm trong Valkey |
| `Deployment` | `desiredState`, `syncStatus`, `healthStatus`, hồ sơ runtime | Chỉ phiên bản `APPROVED` (BR-04-012); môi trường cao hơn cần `SYNCED` và khỏe ở môi trường trước, trừ quay lui (BR-04-019, ERR-04-023); không phát hành, thăng cấp PROD khi đóng băng (BR-04-022, ERR-04-041) | `SELECT … FOR UPDATE` phiên bản khi phát hành; lũy đẳng bằng `Idempotency-Key` |
| `TestRun` | `TestCase`, vết từng chặng `test_run_step` (EN-04-08) | Log, vết không chứa giá trị trường Hạn chế, Nhạy cảm (BR-04-013); dưới hạn mức tenant (ERR-04-019) | Trạng thái cuối bất biến |
| `RuntimeCommand` | `command_ack`, `heartbeat_latest` | Có lý do với tạm dừng, gỡ, quay lui (BR-04-017); lệnh khẩn đối soát vào Git ≤ 5 phút (BR-04-018) | `commandId` lũy đẳng; runtime nhớ 10 phút |
| `ComponentPolicy` (EN-04-11) | đề xuất thành phần, khuôn mẫu `template` | Chỉ thành phần được phép; không native thì chỉ hồ sơ JVM được phép (BR-04-014, ERR-04-011) | `version` |

Bốn aggregate chính của kiến trúc là `Flow`, `FlowVersion`, `Deployment`, `RuntimeCommand`; `FlowVersion` là gốc của vòng đời duyệt và phát hành, `Flow` chỉ giữ nhận diện.

```mermaid
classDiagram
  class Workspace
  class Flow
  class FlowVersion
  class Review
  class Deployment
  class TestRun
  class RuntimeCommand
  class ComponentPolicy
  Workspace "1" o-- "*" Flow
  Flow "1" o-- "*" FlowVersion
  FlowVersion "1" *-- "*" Review
  FlowVersion "1" o-- "*" TestRun
  FlowVersion "1" o-- "*" Deployment
  Deployment "1" o-- "*" RuntimeCommand
  FlowVersion ..> ComponentPolicy : kiểm thành phần
```

Đường liền là sở hữu; đường kim cương rỗng là tham chiếu bằng mã và có khóa riêng. Dữ liệu trình thiết kế (bố cục sơ đồ, bản tin mẫu, ghi chú dán) không đi vào YAML triển khai (BR-04-007).

### 3.2. Vòng đời

Vòng đời `FlowVersion` (SDD §9.1, ADR-069).

```mermaid
stateDiagram-v2
  [*] --> DRAFT : tạo luồng hoặc phiên bản mới
  DRAFT --> PENDING_REVIEW : submit
  CHANGES_REQUESTED --> PENDING_REVIEW : submit
  PENDING_REVIEW --> DRAFT : withdraw
  PENDING_REVIEW --> CHANGES_REQUESTED : REQUEST_CHANGES
  PENDING_REVIEW --> APPROVED : APPROVE
  DRAFT --> DISCARDED : hủy
  CHANGES_REQUESTED --> DISCARDED : hủy
  APPROVED --> SUPERSEDED : phiên bản khác lên PROD SYNCED
  APPROVED --> ROLLED_BACK : quay lui khỏi PROD
  SUPERSEDED --> APPROVED : quay lui về phiên bản này
```

Gửi duyệt cần kiểm tra mức `SUBMIT` không còn `ERROR` và có lần chạy thử đạt trên đúng băm; duyệt cần `FourEyesGuard` (người duyệt không thuộc người tạo, người đóng góp, người gửi) và băm lúc duyệt bằng `submitted_hash`.

Vòng đời `Deployment` (SDD §9.3):

```mermaid
stateDiagram-v2
  [*] --> PENDING : release, promote, rollback
  PENDING --> SYNCING : Argo CD Progressing
  PENDING --> FAILED : ghi Git lỗi sau 3 lần
  SYNCING --> SYNCED : đủ bản sao báo version và contentHash
  SYNCING --> OUT_OF_SYNC : quá sync-timeout
  SYNCING --> FAILED : loadError hoặc quá deploy.timeout
  OUT_OF_SYNC --> SYNCED : đủ bản sao về sau
  SYNCED --> OUT_OF_SYNC : nhịp tim lệch Git
```

`SYNCED` có thể quay lại `OUT_OF_SYNC`; sức khỏe (`HEALTHY`, `DEGRADED`, `DOWN`) tính riêng từ nhịp tim.

Trạng thái tổng hợp của `Flow` (SDD §9.2): `DRAFT`, `IN_REVIEW`, `APPROVED`, `ACTIVE`, `DEGRADED`, `PAUSED`, `RETIRED` (cuối). Lần chạy thử: `QUEUED` → `RUNNING` → `PASSED`, `FAILED`, `TIMED_OUT`, `CANCELLED`, và `SIMULATED` ghi từ trình duyệt. Lệnh điều khiển: `ISSUED` → `DELIVERED` → `ACKNOWLEDGED` hoặc `PARTIAL` → `RECONCILED`, hoặc `REJECTED` (SDD §9.4).

### 3.3. Value object và kiểu chuẩn

| VO | Ý nghĩa | Ghi chú |
|---|---|---|
| `FlowCode` | `T-FLOW-CODE`, mẫu `^[a-z][a-z0-9-]{2,62}$` | Riêng PH-04 |
| `Environment` | `T-ENV` = `TEST`, `STAGING`, `PROD` | |
| `ContentHash`, `SubmittedHash` | SHA-256 của YAML chuẩn hóa | Chốt gắn lần chạy thử, duyệt, triển khai với đúng nội dung |
| `CatalogVersion` | Phiên bản catalog khớp ảnh runtime | VR-17; ERR-04-042 |
| `ConnectionRef` | `{{conn:…}}`, `{{vault:…}}`, `#bean` | Định nghĩa chỉ chứa tham chiếu (BR-04-003) |
| `TenantGuard` | Thuộc tính khóa tenant ở chặng tiếp nhận | Bất biến suốt luồng (BR-04-010) |
| `SignedCommand` | Lệnh ký Ed25519, hạn ngắn | `BAD_SIGNATURE` sinh cảnh báo ATTT |

Kiểu chuẩn D00-01 §5: `T-ID`, `T-NAME`, `T-TEXT`, `T-TS`, `T-ENUM`, `T-JSON`, `T-TENANT`, `T-TRACE`; kiểu riêng của PH-04: `T-FLOW-CODE`, `T-YAML`, `T-ENV`, `T-INT`.

## 4. Hành vi

### 4.1. Lệnh

Danh mục đầy đủ: [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo luồng và phiên bản 1 | `POST /flows` (API-04-011) | `Flow`, `FlowVersion` | Mã duy nhất (BR-04-001); HTTT hợp lệ khi tạo từ API PH-02 | EVT-04-01 | ERR-04-002, 043 |
| Lưu nháp | `PUT …/versions/{versionNo}/draft` (API-04-022) | `FlowVersion` | `If-Match`; không bí mật (BR-04-003) | (không) | ERR-04-006, 007, 010 |
| Tạo phiên bản mới | `POST /flows/{flowCode}/versions` (API-04-021) | `FlowVersion` | Chỉ một phiên bản mở (BR-04-016) | EVT-04-02 | ERR-04-016 |
| Nhập YAML | `POST …:import-yaml` (API-04-027) | `FlowVersion` | Cú pháp, giới hạn kích thước | (không) | ERR-04-008, 033, 046 |
| Kiểm tra hợp lệ | `POST …:validate` (API-04-030) | `FlowVersion` | VR-01…20 theo mức | (không) | ERR-04-009, 011, 031 |
| Chạy thử | `POST …/test-runs` (API-04-040) | `TestRun` | Hạn mức tenant, bản tin mẫu ≤ giới hạn | EVT-04-10 | ERR-04-019, 020, 021 |
| Gửi duyệt | `POST …:submit` (API-04-050) | `FlowVersion` | VR mức `SUBMIT`, có lần chạy `PASSED` trên đúng băm (BR-04-004) | EVT-04-03 | ERR-04-009, 012, 014, 042 |
| Rút lại yêu cầu | `POST …:withdraw` (API-04-051) | `FlowVersion` | Người gửi hoặc TA | (không) | ERR-04-005 |
| Quyết định duyệt | `POST …:review` (API-04-052) | `FlowVersion`, `Review` | Bốn mắt, băm bằng `submitted_hash` (BR-04-005) | EVT-04-04 hoặc EVT-04-05 | ERR-04-015 |
| Phát hành | `POST /flows/{flowCode}/deployments` (API-04-104) | `Deployment` | `APPROVED`, thứ tự môi trường, không đóng băng, hồ sơ runtime (BR-04-012, 019, 022) | EVT-04-06, 07 | ERR-04-005, 009, 022, 023, 029, 041 |
| Nâng môi trường | `POST …/deployments:promote` (API-04-056) | `Deployment` | Như trên | EVT-04-06 | ERR-04-023, 041 |
| Quay lui | `POST …/deployments:rollback` (API-04-055) | `Deployment` | Không dùng thành phần đã bị cấm; còn được khi đóng băng | EVT-04-06 | ERR-04-040 |
| Tạm dừng, tiếp tục, dừng khẩn | `POST …/runtime/commands` (API-04-061) | `RuntimeCommand` | Lý do (BR-04-017); chữ ký, hạn | EVT-04-11, rồi EVT-04-08 | ERR-04-024, 025 |
| Gửi lại lệnh | `POST …/commands/{commandId}:resend` (API-04-108) | `RuntimeCommand` | Lệnh chưa đủ xác nhận | EVT-04-11 | ERR-04-024 |
| Gỡ luồng | `POST /flows/{flowCode}:retire` (API-04-015) | `Flow` | Không còn phụ thuộc (ERR-04-017) | EVT-04-09 | ERR-04-017, 034 |
| Quyết định đề xuất thành phần | `POST /catalog/proposals/{proposalId}:decide` (API-04-111) | `ComponentPolicy` | SO duyệt (BR-04-014) | (không) | ERR-04-011, 035 |
| Chuyển XML hệ cũ | `POST /legacy-imports` (API-04-028) | `FlowVersion` | Tệp ≤ 2 MiB, Camel XML hợp lệ | EVT-04-01 | ERR-04-032 |

### 4.2. Truy vấn và mô hình đọc

33 API GET phục vụ danh sách, chi tiết, so sánh hai phiên bản (FR-04-043), tình trạng runtime tổng hợp từ nhịp tim (`HeartbeatProjector`, `heartbeat_latest`), điểm kết nối và số liệu (FR-04-052), lịch sử kiểm toán (qua PH-13, API-04-091). `FlowQueryApi` (gói `flow.api`) cho module khác cùng DU tra luồng theo mã, luồng dùng topic hoặc kết nối. Mô hình đọc từ BC khác: bản sao `ph04.external_system` từ EVT-01-03, 04, 11 của PH-01; kết nối từ `ConnectionDirectory` của `adapter` (PH-05); topic và quyền publish, subscribe từ `TopicDirectory` của `event` (PH-10). Trong trình duyệt, `ResourceTree` là nguồn sự thật cho sơ đồ, Inspector và YAML; sinh YAML ≤ 100 ms (NFR-04-005). Catalog phục vụ theo `catalogVersion` từ chỉ mục sinh ở CI.

### 4.3. Sự kiện miền

Khóa phân vùng giả định là `flowCode` (lệnh dùng khóa `tenant/flow`, SDD §10.2); AsyncAPI là nguồn chính xác.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-04-01 | `{tenant}.integration.flow.created.v1` | Tạo luồng | `flowCode` | PH-16, PH-18 |
| EVT-04-02 | `{tenant}.integration.flow.updated.v1` | Sửa thông tin luồng | `flowCode` | PH-02 |
| EVT-04-03 | `{tenant}.integration.version.submitted.v1` | Gửi duyệt | `flowCode` | PH-18 |
| EVT-04-04 | `{tenant}.integration.version.approved.v1` | Duyệt | `flowCode` | PH-02, PH-18 |
| EVT-04-05 | `{tenant}.integration.version.changes-requested.v1` | Yêu cầu sửa | `flowCode` | PH-18 |
| EVT-04-06 | `{tenant}.integration.deployment.requested.v1` | Yêu cầu triển khai, gỡ, quay lui | `flowCode` | (nội bộ) |
| EVT-04-07 | `{tenant}.integration.deployment.status-changed.v1` | Trạng thái triển khai đổi | `flowCode` | PH-02, PH-16, PH-18 |
| EVT-04-08 | `{tenant}.integration.flow.runtime-state-changed.v1` | Tạm dừng, tiếp tục đã xác nhận | `flowCode` | PH-13 |
| EVT-04-09 | `{tenant}.integration.flow.retired.v1` | Luồng đã gỡ | `flowCode` | PH-10, PH-16 |
| EVT-04-10 | `{tenant}.integration.testrun.completed.v1` | Lần chạy thử kết thúc | `flowCode` | PH-18 |
| EVT-04-11 | `dh.integration.runtime.command.v1` | Lệnh điều khiển có ký | `tenant/flow` | `dh-runtime` |
| EVT-04-12 | `dh.integration.runtime.heartbeat.v1` | Nhịp tim bản sao runtime | bản sao | `Reconciler` |
| EVT-04-13 | `dh.integration.runtime.command-ack.v1` | Xác nhận lệnh | `commandId` | `Reconciler` |
| EVT-04-14 | `{tenant}.audit.connection-log.v1` | Chặng `audit` ghi nhật ký kết nối (chủ quản topic: PH-13) | `tenant` | PH-13, PH-05 |

Sự kiện đi qua outbox `ph04.outbox` cùng giao dịch (ADR-004, ADR-042 chung nền).

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-01-03, 04, 11 (PH-01) | Cập nhật bản sao `external_system`; HTTT chưa `ACTIVE` coi như nội bộ và cảnh báo (ERR-04-043) | Chống trùng theo `ce_id` |
| EVT-20-* tenant mới (PH-20) | Tạo không gian `DEFAULT`, kho `dh-flows-{tenant}`, ApplicationSet | SDD §2.3 |
| Nhịp tim EVT-04-12 và xác nhận EVT-04-13 | `Reconciler` tính `syncStatus`, `healthStatus`, trạng thái lệnh | Đủ bản sao: `ACKNOWLEDGED`; 30 giây chưa đủ: `PARTIAL` |
| Argo CD báo `Progressing`, `Synced` | `DeploymentTracker` chuyển `SYNCING`, `SYNCED` | Cần cả `version` và `contentHash` từ nhịp tim |
| Chính sách che của PH-09 (EVT-09-07, 08, 12) | Runtime làm tươi chính sách đệm; không có thì đóng an toàn | Chặng che dữ liệu (FR-04-067) |
| Thay đổi bảng ánh xạ ở PH-07 | Thư viện `dh_map` tải lại ảnh chụp | Dùng ảnh chụp gần nhất khi PH-07 ngừng |
| Quy trình PH-11 (EVT-11-17, 18, 19) | Luồng tiếp nhận bất đồng bộ từ quy trình (FR-04-062) | Tích hợp ở PD4 (`TK-INT-04-004`) |

Điều khiển luồng ở PROD đi hai đường: bền qua Git (`flow.dh.yaml`, `desiredState`) và nhanh qua lệnh có ký; trạng thái mong muốn trong Git là nguồn sự thật (BR-04-018).

```mermaid
sequenceDiagram
  participant IA as Người duyệt hoặc TO
  participant CS as CommandService
  participant K as Kafka
  participant RT as dh-runtime
  participant G as Kho Git
  IA->>CS: EMERGENCY_STOP kèm lý do
  CS->>K: lệnh ký Ed25519, khóa tenant/flow
  CS->>CS: ghi runtime_command ISSUED
  K->>RT: CommandListener kiểm chữ ký, hạn, tenant
  RT->>RT: dừng route, bản tin đang xử lý vào DLQ dừng khẩn
  RT->>K: command-ack
  CS->>G: ghi flow.dh.yaml desiredState PAUSED, thử lại ở nền
  Note over CS,G: quá 5 phút chưa khớp Git và nhịp tim thì cảnh báo TA và SO
```

Dừng khẩn gửi lệnh trước rồi mới ghi Git để cắt nhanh; đối soát bảo đảm Git không bị bỏ lại với trạng thái cũ.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-05 Bộ điều hợp | Cùng DU, hai chiều | Shared Kernel hẹp (`ConnectionDirectory`) cộng Customer–Supplier | Java API trong tiến trình, API-05-014, 031, EVT-04-14 | PH-05 khai tài khoản SQL chỉ đọc cho luồng (BR-04-015) |
| PH-10 Sự kiện | Cùng DU | Customer–Supplier | `TopicDirectory`, API-04-016, EVT-04-09 | Luồng chỉ publish, subscribe topic được cấp quyền (BR-04-009) |
| PH-02 Danh mục dịch vụ | Hai chiều | Customer–Supplier | REST OpenAPI, API-02-017, EVT-04-02, 04, 07 | Tạo luồng từ API; khung route chín chặng (ADR-061) |
| PH-01 Onboarding | Thượng nguồn | Conformist | EVT-01-03, 04, 11, API-01-063, 064 | Bản sao HTTT |
| PH-07 Danh mục, PH-06 Dữ liệu chủ | PH-04 gọi | Anticorruption Layer (`dh_map`, lược đồ cho trình ánh xạ) | Chuyển mã, ảnh chụp ánh xạ | |
| PH-09 Quyền riêng tư | PH-04 gọi | Conformist | EVT-09-07, 08, 12 | Chính sách che |
| PH-11 Quy trình | PH-04 gọi | Customer–Supplier | EVT-11-17, 18, 19 | Luồng tiếp nhận |
| PH-12 Định danh, phân quyền | PH-04 gọi | Open Host Service (OPA, Keycloak) | Chặng ủy quyền | |
| PH-13 Giám sát, kiểm toán | PH-04 phát | Published Language | Outbox kiểm toán, API-04-091 | |
| PH-14 Kết nối quốc gia | PH-04 nhắc | Customer–Supplier | API-14-089 | Luồng tới NDXP |
| PH-18 Vận hành | Hai chiều | Conformist | API-18-188, EVT-18-09, DLQ `{tenant}.ops.dlq.v1`, tham số `04.*` | |
| PH-03 Cổng API | PH-04 là upstream | Open Host Service | APISIX tiếp nhận HTTP, SOAP | Chặng tiếp nhận đồng bộ (FR-04-061) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). Luồng: [L06 Thiết kế và phát hành luồng](../../02-luong/L06-thiet-ke-phat-hanh-luong.md), [L05 Tra cứu CSDL quốc gia](../../02-luong/L05-tra-cuu-csdl-quoc-gia.md), [L11 Xử lý bản tin lỗi](../../02-luong/L11-xu-ly-ban-tin-loi.md).

## 6. Hợp đồng

- OpenAPI: [openapi-integration.yaml](../../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration.yaml), đường gốc `https://console.{tenantHost}.datahub.example.vn/api/integration/v1`; [openapi-integration-internal.yaml](../../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration-internal.yaml), `https://dh-integration.dh-control.svc/internal/v1` (mTLS, trong cụm).
- AsyncAPI: [asyncapi-integration.yaml](../../../datahub-docs/03-thiet-ke/api/ph04/asyncapi-integration.yaml), EVT-04-01…14.
- Dải lỗi: `ERR-04-001…049` ở control plane; `ERR-04-101…112` ở runtime (như ERR-04-101 sai lược đồ bản tin, ERR-04-108 vượt giới hạn SQL).
- Quy tắc riêng: `Idempotency-Key` cho lệnh tạo, phát hành (ERR-04-018); `If-Match` cho lưu nháp, ETag là `version` (ERR-04-006, 007); trang tối đa 100 dòng (ERR-04-026); lệnh điều khiển ký Ed25519, hạn ngắn, trùng bị bỏ; chuyển trạng thái trái bảng trả ERR-04-005.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Vòng đời FlowVersion, Deployment, RuntimeCommand (mức aggregate, dữ liệu giả lập)

  @BR-04-005 @FR-04-041
  Kịch bản: Người gửi duyệt không được duyệt chính phiên bản của mình
    Biết phiên bản v2 của luồng `tiepnhan-hotich` tenant T68 ở `PENDING_REVIEW`, gửi bởi U-T68-IE1
    Khi U-T68-IE1 quyết định `APPROVE`
    Thì lệnh bị từ chối với ERR-04-015 và trạng thái vẫn là `PENDING_REVIEW`

  @BR-04-004 @FR-04-040
  Kịch bản: Gửi duyệt cần lần chạy thử đạt trên đúng băm định nghĩa
    Biết phiên bản `DRAFT` có lần chạy thử `PASSED` trên băm cũ, định nghĩa đã sửa sau đó
    Khi IE gửi duyệt
    Thì lệnh trả ERR-04-014 và không phát EVT-04-03

  @BR-04-016 @FR-04-011
  Kịch bản: Mỗi luồng chỉ một phiên bản mở
    Biết luồng `tiepnhan-hotich` đã có bản nháp v3 do U-T68-IE2 tạo
    Khi U-T68-IE1 tạo phiên bản mới
    Thì lệnh trả ERR-04-016

  @BR-04-019 @FR-04-045
  Kịch bản: Không nâng lên PROD khi STAGING chưa đồng bộ và khỏe
    Biết phiên bản v2 `APPROVED`, triển khai STAGING ở `OUT_OF_SYNC`
    Khi IA nâng v2 lên PROD
    Thì lệnh trả ERR-04-023 và không tạo `Deployment` PROD

  @BR-04-022 @FR-04-084
  Kịch bản: Đóng băng thay đổi chặn phát hành nhưng cho quay lui
    Biết tenant đang trong khoảng đóng băng thay đổi
    Khi IA phát hành phiên bản mới lên PROD
    Thì lệnh trả ERR-04-041
    Và khi IA quay lui về phiên bản đã duyệt trước thì lệnh được chấp nhận

  @BR-04-003 @FR-04-023
  Kịch bản: Định nghĩa không được chứa bí mật
    Biết định nghĩa có chuỗi giống khóa API ở chặng `deliver`
    Khi IE lưu nháp
    Thì ValidationEngine báo ERR-04-010 và phiên bản không được gửi duyệt

  @BR-04-018 @FR-04-050
  Kịch bản: Dừng khẩn phải khớp Git trong 5 phút
    Biết luồng ở PROD `ACTIVE`, lệnh `EMERGENCY_STOP` đã `ACKNOWLEDGED`
    Khi quá 5 phút mà `flow.dh.yaml` và nhịp tim chưa khớp
    Thì phát cảnh báo tới TA và SO và lệnh chưa sang `RECONCILED`
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-04 → PH-05 (`ConnectionDirectory`) | Kiểm thử Modulith, ArchUnit (cùng DU) | Chỉ qua Java API, không đọc bảng của `adapter` |
| PH-04 → PH-02 (OpenAPI để tạo luồng, API-02-017) | Pact HTTP | Khớp `flow-apis` PUT lũy đẳng |
| PH-02, PH-18, PH-16 → PH-04 (EVT-04-*) | Apicurio BACKWARD | Chỉ thêm trường tùy chọn trong `v1` |
| `CommandService` → `dh-runtime` (EVT-04-11, 13) | Pact message | Chữ ký Ed25519, `EXPIRED`, `BAD_SIGNATURE`, `TENANT_MISMATCH` |
| Luồng chín chặng ↔ giả lập NDXP, HTTT | Microcks hoặc WireMock; Testcontainers (Kafka, PostgreSQL); sandbox Camel thật | Đúng thứ tự chặng, DLQ, chống trùng bằng `ce_id` |
| Trình thiết kế (quay vòng YAML) | Kiểm thử thuộc tính | Băm YAML chuẩn hóa không đổi khi mở rồi lưu (BR-04-006) |

### 7.3. Kịch bản sẵn có

[Thư mục Gherkin PH-04](../../../datahub-docs/05-kiem-thu/test-case/ph04/gherkin/): 33 tệp (32 TS `ts-04-01…32` và một tệp nghiệm thu tương đương Bus tích hợp và Productivity Tooling), 214 kịch bản. Tiêu biểu: TS-04-07 quay vòng YAML, TS-04-11 VR-01…20, TS-04-12 chạy thử sandbox, TS-04-15 duyệt bốn mắt, TS-04-16 phát hành GitOps, TS-04-18 lệnh runtime có ký, TS-04-22 truy cập CSDL có kiểm soát (Q359), TS-04-23 rò rỉ chéo tenant.

## 8. Bắt đầu phát triển

Control plane `vn.datahub.integration.flow` (SDD §3.1): `api/` (`FlowQueryApi`, sự kiện miền), `internal/{web,workspace,flow,version,session,validation,testrun,review,release,runtime,catalog,template,legacy,mapping,params,audit,outbox}`. Runtime `dh-runtime`: Kamelet nền (`dh-sql-ro-source`, `dh-sql-ro-action`, chín chặng), `FlowLoader`, `CommandListener`, `HeartbeatPublisher`. Trình thiết kế: `features/integration/designer/model/` (`ResourceTree`, `Command`, `UndoStack`), `@xyflow/react`, dagre.

- ADR: ADR-001, 002 (Camel Quarkus native, JVM khi cần), 003, 004, 009 (Argo CD), 010 (Camel YAML DSL), 012, 013, 060 (trình thiết kế theo Kaoto), 061, 062, 063, 064, 065, 066 (trình ánh xạ sinh JQ), 067 (CSDL trực tiếp có kiểm soát), 068, 069.
- Lane và task đầu: `TK-SPEC-04-001…005`, `TK-DB-04-001…008`, `TK-SEC-04-001`, `TK-BE-04-000` (khung `dh-integration`, `dh-runtime`), rồi `TK-BE-04-001…`; tích hợp `TK-INT-04-001` (PH-02), `TK-INT-04-002` (PH-05).
- Cổng CI: CI-3 (Modulith, ArchUnit), CI-5 (hợp đồng), kiểm catalog khớp phiên bản runtime (ADR-061); Testcontainers cho PostgreSQL, Kafka; kiểm thử thuộc tính cho quay vòng YAML.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng EVT-04-01…10 suy từ đối tượng chính; cột "Đợt" suy từ phase PD2, PD3, PD4 của D04-03.
- Lệch nhỏ: SDD §2.1 ghi "ba đơn vị triển khai" nhưng bảng liệt kê bốn dòng (`dh-integration`, `dh-runtime`, `dh-runtime-sandbox`, `dh-console`); lấy bảng làm chuẩn. Namespace sandbox `dh-sandbox` còn là đề xuất (Q04-20).
- Lệch: brief gốc nêu "SQL trực tiếp có kiểm soát (ADR-067)", còn FRS gắn BR-04-015 với "Q359"; hai tên chỉ cùng một quyết định, dùng ADR-067 khi cần quyết định, BR-04-015 khi cần quy tắc.
- PH-04 nhắc API-04-016 (PH-10 nhắc) và API-04-091 (lịch sử qua PH-13); chưa đối chiếu ở trang này, kiểm khi lập tích hợp.
- Câu hỏi mở ở SDD §16 (không đọc hết ở trang này).
