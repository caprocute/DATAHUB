---
trang: bc/PH05
ten: Bộ điều hợp và kết nối
phan_he: PH-05
ngu_canh: Adapter
nguon: D02-03-PH05 (BR, FR, EN, EVT, ERR), D03-02-PH05 (SDD §2.3, §3.1, §4.1, §4.3, §4.5, §4.6, §4.12, §8.1), D03-03-PH05 (CSDL), D03-04-PH05, openapi-adapter.yaml, asyncapi-adapter.yaml, D04-03-01
cap_nhat: 2026-12-01
---

# PH-05 · Bộ điều hợp và kết nối (bounded context `Adapter`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH05-frs-bo-dieu-hop.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH05-sdd-bo-dieu-hop.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH05-csdl-bo-dieu-hop.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH05-api-bo-dieu-hop.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph05/openapi-adapter.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph05/asyncapi-adapter.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-05 quản lý cách Datahub nói chuyện kỹ thuật với từng HTTT: kết nối nguồn theo ba môi trường (TEST, STAGING, PROD) với bí mật chỉ ghi một chiều vào OpenBao; bộ điều hợp (adapter) có phiên bản, mô tả các thao tác REST, SOAP, hàng đợi, tệp, thư, CSDL, LDAP và sinh ra Kamelet mỏng; tài khoản CSDL động theo luồng (Q359); CDC bằng Debezium; sức khỏe kết nối. Bộ điều hợp chỉ làm giao tiếp kỹ thuật và chuyển định dạng, không chứa logic nghiệp vụ hay ánh xạ ngữ nghĩa (BR-05-005, thuộc PH-04).

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 2.0 Tích hợp và sự kiện |
| Đơn vị triển khai (DU) | `dh-integration` (control plane) cộng `dh-runtime` (thư viện và Kamelet giao thức); bộ chạy `probe` ở hồ sơ `probe-jvm` |
| Module Modulith, package | `adapter`, `vn.datahub.integration.adapter`; runtime `vn.datahub.runtime.adapter` |
| Schema | Schema PH-05 trên `pg-core` (RLS theo `tenant_id`); bảng cụ thể ở D03-03-PH05 |
| Nhóm REST | `/api/adapter/v1` |
| Miền topic | `{tenant}.adapter.*`, `{tenant}.cdc.{adapterCode}.{schema}.{table}.v1` |
| Đợt | Giả định wiki: phần kết nối và bộ điều hợp lõi ở PD2; CDC, Kamelet của tỉnh ở PD4, PD5 theo D04-03 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Loại kết nối | `ConnectionType` (EN-05-01) | Lược đồ tham số theo giao thức, nạp từ `conntypes/*.json` | Loại HTTT (nhóm 1 đến 4) |
| Kết nối nguồn | `Connection` (EN-05-02), `connectionCode` | Cấu hình kết nối tới một HTTT; mã bất biến (BR-05-004) | Kết nối mạng, pool |
| Giá trị môi trường | `ConnectionEnvironment` (EN-05-03) | Tham số và phiên bản bí mật theo TEST, STAGING, PROD | Cấu hình tenant `05.*` |
| Cấp kết nối | `ConnectionGrant` (EN-05-04) | Cho không gian làm việc hoặc luồng dùng kết nối | Quyền PERM của PH-12 |
| Bí mật | `secretVersion`, đường dẫn OpenBao | Chỉ ghi một chiều, không API nào trả (BR-05-001) | `secret_ref` của PH-01 (định danh của HTTT gọi vào) |
| Bộ điều hợp | `Adapter` (EN-05-10), `AdapterVersion` (EN-05-11) | Gói cấu hình có phiên bản mô tả giao tiếp với một HTTT; một phiên bản hiệu lực (BR-05-016) | Luồng PH-04 |
| Thao tác | `AdapterOperation` (EN-05-12), `direction` `INBOUND` hoặc ra | Một lời gọi, một lượt quét hay một truy vấn khai báo; có `sideEffect` | API ở PH-02 |
| Kamelet | `Kamelet` (EN-05-16), `KameletVersion` (EN-05-17) | Khối dùng lại YAML; `BASE`, `COMMON`, `TENANT`; sinh từ bộ điều hợp hoặc tự viết | Kamelet nền chín chặng (PH-04) |
| Tài khoản CSDL cho luồng | `FlowDbAccount` (EN-05-08) | Role OpenBao động, đọc hoặc ghi, theo luồng và môi trường (BR-05-018, 019, 020) | Tài khoản người dùng |
| CDC | `CdcConfig` (EN-05-14), `CdcSchemaChange` (EN-05-15) | Bắt thay đổi dữ liệu nguồn bằng Debezium trên Kafka Connect | Sự kiện miền của PH-10 |
| Sức khỏe | `HealthState` (EN-05-06) | `HEALTHY`, `DEGRADED`, `UNHEALTHY`, `UNKNOWN` từ thăm dò và lưu lượng thật | Sức khỏe luồng PH-04 |
| Egress | danh sách đích ra ngoài của tenant | Chỉ đích trong danh sách mới kiểm tra, gọi được (BR-05-013) | Cửa vào của PH-03 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt ba aggregate chính; `CdcConfig` thuộc `Adapter` nhưng nạp riêng vì trạng thái vận hành cập nhật thường xuyên.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán |
|---|---|---|---|
| `Connection` | `ConnectionEnvironment` (tối đa 3, EN-05-03), `ConnectionGrant` (EN-05-04), `ConnectionTest` (EN-05-05), `SecretRotation` (EN-05-07), `FlowDbAccount` (EN-05-08), `DbAccessRecord` (EN-05-09), `HealthSample`, `HealthState` (EN-05-06) | Mã duy nhất kể cả `RETIRED` (BR-05-004); môi trường chỉ `ENABLED` khi có kiểm tra đạt trong 24 giờ khớp `paramsHash` và `secretVersion` (BR-05-006, ERR-05-009); PROD bật qua `approve` với người duyệt khác người đề nghị và người ghi bí mật (BR-05-009, ERR-05-011); sửa giá trị PROD đang bật không gián đoạn (BR-05-010); không trỏ tới CSDL control plane hay `pg-payment` (BR-05-017, ERR-05-016); TLS ≥ 1.2, ngoại lệ ≤ 180 ngày (BR-05-011); đích phải trong egress (BR-05-013) | `version`, `If-Match` (ERR-05-007); lệnh hệ thống thử lại tối đa 3 lần |
| `Adapter` | `AdapterVersion`, `AdapterOperation`, `AdapterTest`, `AdapterComparison` (EN-05-13), `CdcConfig` (EN-05-14), `CdcSchemaChange` (EN-05-15) | Tối đa một phiên bản `DRAFT` và một `APPROVED` hiệu lực (BR-05-016); kết nối cùng HTTT với bộ điều hợp (BR-05-015); gửi duyệt cần mọi thao tác kiểm thử đạt trong 24 giờ (BR-05-006); kiểm thử có tác dụng phụ không chạy trên PROD (BR-05-030); `INBOUND` chỉ chạy khi có luồng phát hành dùng nó (BR-05-024); CDC dừng khi lược đồ đổi phá vỡ (BR-05-022) | `version`; mỗi lượt quét và mỗi tệp chỉ một bản sao runtime xử lý (BR-05-026) |
| `Kamelet` | `KameletVersion` (EN-05-17) | Tên duy nhất trên `BASE`, `COMMON`, `TENANT` của tenant; số phụ tương thích ngược; bất biến sau duyệt (BR-05-016); Kamelet sinh từ bộ điều hợp đã duyệt không cần duyệt lần hai (BR-05-027) | `version`; `WITHDRAWN` chặn phát hành luồng dùng nó |

Phụ trợ: `LegacyImportJob` (EN-05-18, nhập kết nối hệ cũ, không mang bí mật, BR-05-025); `ConnectionType` (EN-05-01) là dữ liệu tham chiếu nạp từ classpath.

```mermaid
classDiagram
  class Connection
  class ConnectionEnvironment
  class ConnectionGrant
  class FlowDbAccount
  class Adapter
  class AdapterVersion
  class Operation
  class CdcConfig
  class Kamelet
  class KameletVersion
  Connection "1" *-- "0..3" ConnectionEnvironment
  Connection "1" *-- "*" ConnectionGrant
  Connection "1" o-- "*" FlowDbAccount
  Adapter "1" *-- "*" AdapterVersion
  AdapterVersion "1" *-- "*" Operation
  Adapter "*" --> "1" Connection : connectionCode
  Adapter "1" o-- "0..1" CdcConfig
  Kamelet "1" *-- "*" KameletVersion
  Operation ..> KameletVersion : sinh
```

`Adapter` tham chiếu `Connection` bằng mã, không sở hữu. Kamelet sinh từ thao tác là sản phẩm dẫn xuất của phiên bản bộ điều hợp đã duyệt. Sơ đồ lớp đầy đủ ở SDD §4.1.

### 3.2. Vòng đời

Vòng đời giá trị môi trường của `Connection` (SDD §8.1; trạng thái kết nối `DRAFT`, `ACTIVE`, `SUSPENDED`, `RETIRED`).

```mermaid
stateDiagram-v2
  [*] --> CONFIGURED : khai báo tham số và bí mật
  CONFIGURED --> ENABLED : enable TEST hoặc STAGING
  CONFIGURED --> PENDING_APPROVAL : enable PROD
  PENDING_APPROVAL --> ENABLED : approve bốn mắt
  PENDING_APPROVAL --> CONFIGURED : reject
  ENABLED --> DISABLED : disable
  DISABLED --> ENABLED : enable lại
```

`enable` cần kiểm tra kết nối đạt trong 24 giờ trên đúng phiên bản tham số, bí mật (ERR-05-009). `Connection.status`: `DRAFT` chuyển `ACTIVE` khi có môi trường `ENABLED`; `ACTIVE` ⇄ `SUSPENDED`; `retire` sang `RETIRED` khi không còn nơi dùng (ERR-05-010), bí mật hủy sau 30 ngày (BR-05-012).

Vòng đời `AdapterVersion` (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> DRAFT : tạo bản nháp
  DRAFT --> SUBMITTED : submit
  SUBMITTED --> APPROVED : approve bốn mắt
  SUBMITTED --> DRAFT : reject
```

Phiên bản `APPROVED` bất biến; thay đổi phá vỡ tăng số chính và sinh Kamelet mới (BR-05-016). `Adapter` ở mức bộ điều hợp: `ACTIVE`, `SUSPENDED`, `RETIRED`.

Vòng đời `CdcConfig` (SDD §8.1, §4.12):

```mermaid
stateDiagram-v2
  [*] --> STOPPED
  STOPPED --> SNAPSHOTTING : start
  SNAPSHOTTING --> STREAMING : chụp xong
  STREAMING --> PAUSED_SCHEMA : thay đổi lược đồ BREAKING
  PAUSED_SCHEMA --> STREAMING : resume sau khi xử lý
  STREAMING --> FAILED : mất nhật ký giao dịch
```

`start` đòi điều kiện CDC đạt trong 24 giờ và phiên bản `APPROVED`. Thay đổi `BREAKING`: pause qua REST ngay, commit `state: paused` vào GitOps; dừng hẳn phải giải phóng replication slot (BR-05-022).

Trạng thái khác: `KameletVersion` `DRAFT` → `SUBMITTED` → `APPROVED` → `DEPRECATED` → `WITHDRAWN`; `FlowDbAccount` `REQUESTED` → `CONSENTED` (nếu ghi, SO đồng ý) → `ISSUED` (duyệt, ≤ 90 ngày, BR-05-020), rồi thu hồi hoặc hết hạn.

### 3.3. Value object và kiểu chuẩn

| VO | Ý nghĩa | Ghi chú |
|---|---|---|
| `ConnectionCode`, `AdapterCode`, `KameletName` | Mã bất biến, không dùng lại | BR-05-004 |
| `Environment` | `TEST`, `STAGING`, `PROD` | |
| `ParamsHash`, `SecretVersion` | Gắn kiểm tra đạt với đúng nội dung | Chốt BR-05-006 |
| `SecretRef` | Đường dẫn OpenBao KV v2 | `T-SECRET-REF`; không có giá trị trong CSDL |
| `GrantScope` | Không gian làm việc, luồng, `API` | `05.dbflow.allow-workspace-scope` (BR-05-018) |
| `AccessMode` | `READ`, `WRITE` | WRITE cần SO đồng ý, IA duyệt, văn bản của đơn vị chủ quản (BR-05-020) |
| `SideEffect` | Thao tác có tác dụng phụ hay không | Quyết định kiểm thử trên PROD (BR-05-030) |
| `HealthLevel` | `HEALTHY`, `DEGRADED`, `UNHEALTHY`, `UNKNOWN` | Có cửa sổ chống dao động (`HysteresisWindow`) |
| `CdcSnapshotMode` | Chế độ chụp ảnh ban đầu | |

Kiểu chuẩn D00-01 §5: `T-ID`, `T-CODE`, `T-NAME`, `T-TS`, `T-ENUM`, `T-JSON`, `T-TENANT`, `T-URI`, `T-SECRET-REF`.

## 4. Hành vi

### 4.1. Lệnh

Danh mục đầy đủ: [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo kết nối | `POST /connections` (API-05-004) | `Connection` | Loại hợp lệ, HTTT `ACTIVE` (ERR-05-005), mã mới | EVT-05-02 | ERR-05-002, 004, 005 |
| Ghi bí mật một chiều | `PUT …/environments/{env}/secret` (API-05-012) | `ConnectionEnvironment` | Chỉ ghi OpenBao, không trả giá trị (BR-05-001) | EVT-05-02 | ERR-05-006, 028 |
| Chạy kiểm tra kết nối | `POST …/environments/{env}/tests` (API-05-017) | `ConnectionTest` | Không tác dụng phụ; egress; giới hạn số lần | (không) | ERR-05-018, 019, 029 |
| Bật môi trường | `POST …/environments/{env}:enable` (API-05-013) | `ConnectionEnvironment` | Kiểm tra đạt 24 giờ khớp phiên bản (BR-05-006) | EVT-05-01 | ERR-05-009, 014, 031 |
| Duyệt, từ chối bật PROD | `:approve` (API-05-015), `:reject` (API-05-016) | `ConnectionEnvironment` | Bốn mắt (BR-05-009) | EVT-05-01 | ERR-05-011 |
| Xoay vòng bí mật | `:rotate-secret` (API-05-020) | `SecretRotation` | Không đang chuyển tiếp; runtime thử bí mật mới trước (BR-05-007) | EVT-05-03 | ERR-05-036, 028 |
| Tạm ngừng, tiếp tục, ngừng dùng | `:suspend` (API-05-007), `:resume` (API-05-008), `:retire` (API-05-009) | `Connection` | Lý do; không còn nơi dùng | EVT-05-04 | ERR-05-008, 010, 038 |
| Cấp, thu hồi quyền dùng | `POST …/grants` (API-05-023), `DELETE …/grants/{grantId}` (API-05-024) | `ConnectionGrant` | Không gian, luồng tồn tại ở PH-04; `apiCode` ở PH-02 | EVT-05-05 | ERR-05-013, 033 |
| Xin tài khoản CSDL cho luồng | `POST …/flow-accounts` (API-05-036) | `FlowDbAccount` | Không CSDL control plane; chỉ đọc không có quyền ghi (BR-05-017, 019) | EVT-05-15 | ERR-05-015, 016, 017 |
| SO đồng ý, duyệt tài khoản ghi | `:consent` (API-05-037), `:approve` (API-05-038) | `FlowDbAccount` | SO rồi IA; hạn ≤ 90 ngày; văn bản đồng ý (BR-05-020) | EVT-05-15 | ERR-05-011, 037 |
| Thu hồi tài khoản CSDL | `:revoke` (API-05-039) | `FlowDbAccount` | Xóa role và lease ở OpenBao | EVT-05-15 | ERR-05-028 |
| Gửi duyệt, duyệt phiên bản bộ điều hợp | `…/versions/{version}:submit` (API-05-055), `:approve` (API-05-056) | `AdapterVersion` | Kiểm thử đạt 24 giờ, bốn mắt | EVT-05-07 | ERR-05-009, 011 |
| Tạm dừng, ngừng dùng bộ điều hợp | `POST /adapters/{adapterCode}:suspend` (API-05-058), `:retire` (API-05-060) | `Adapter` | Lý do | EVT-05-08 | ERR-05-008, 010 |
| Chạy, tạm dừng CDC | `…/cdc:start` (API-05-070), `:pause` (API-05-071) | `CdcConfig` | Điều kiện nguồn đạt, phiên bản `APPROVED` | EVT-05-12 | ERR-05-025, 026 |
| Xử lý thay đổi lược đồ | `POST /cdc/schema-changes/{changeId}:resolve` (API-05-075) | `CdcSchemaChange` | Còn thay đổi chờ thì không resume | EVT-05-11 | ERR-05-026 |
| Duyệt Kamelet | `…/kamelets/{kameletName}/versions/{version}:approve` (API-05-083) | `KameletVersion` | Kiểm tra tĩnh đạt, bốn mắt | EVT-05-09 | ERR-05-020, 021, 022 |
| Thu hồi Kamelet | `…:withdraw` (API-05-086) | `KameletVersion` | Lý do | EVT-05-10 | ERR-05-040 |
| Xác minh tham chiếu cho PH-04 | `POST /internal/connection-references:verify` (API-05-031) | (đọc) | Kết nối tồn tại, đúng loại, được cấp, có giá trị môi trường | (không) | ERR-05-013, 014 |

### 4.2. Truy vấn và mô hình đọc

37 API GET phục vụ danh sách, chi tiết, lịch sử, nơi dùng (`UsageIndex`, chỉ mục nơi dùng từ PH-04), sức khỏe tổng quan (`UNHEALTHY` đứng đầu, rồi `DEGRADED`, BR-05-014), báo cáo sử dụng. Giao diện công bố cho PH-04 là `AdapterReferenceApi` và `KameletCatalogApi` (gói `adapter.api`), có bản REST nội bộ (API-05-031, 089) cho hồ sơ triển khai tách DU. Runtime phân giải kết nối bằng cấu hình không bí mật (FR-05-015) và đọc bí mật trực tiếp từ OpenBao bằng xác thực Kubernetes; `dh-integration` chỉ có quyền ghi (BR-05-003). Mô hình đọc từ BC khác: bản sao HTTT `system_replica` từ EVT-01-03, 04; không gian làm việc, luồng từ `FlowQueryApi` của PH-04 (cùng DU); `apiCode` từ API-02-002 của PH-02; danh mục topic CDC từ PH-10; tham số `05.*` qua `ParameterApi` đệm 60 giây. Sức khỏe tính mỗi phút bằng `HealthEvaluator` (ShedLock) từ ba nguồn: thăm dò 5 phút gần nhất, chỉ số Prometheus `dh_adapter_calls_total`, `dh_adapter_call_duration_seconds`, `dh_adapter_pool_wait_seconds`, và đường nền p95 7 ngày; Prometheus im lặng 15 phút thì `UNKNOWN`.

### 4.3. Sự kiện miền

Khóa phân vùng giả định là `connectionCode` hoặc `adapterCode`; AsyncAPI là nguồn chính xác.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-05-01 | `{tenant}.adapter.connection.enabled.v1` | Giá trị môi trường được bật | `connectionCode` | `dh-runtime`, PH-04 |
| EVT-05-02 | `{tenant}.adapter.connection.changed.v1` | Tham số không bí mật đổi ở giá trị đang bật | `connectionCode` | `dh-runtime` |
| EVT-05-03 | `{tenant}.adapter.connection.secret-rotated.v1` | Bí mật mới có hiệu lực | `connectionCode` | `dh-runtime` |
| EVT-05-04 | `{tenant}.adapter.connection.state-changed.v1` | Tạm ngừng, tiếp tục, ngừng dùng, tắt môi trường | `connectionCode` | `dh-runtime`, PH-04, PH-13 |
| EVT-05-05 | `{tenant}.adapter.connection.grant-changed.v1` | Cấp, thu hồi | `connectionCode` | PH-04 |
| EVT-05-06 | `{tenant}.adapter.health.changed.v1` | Mức sức khỏe đổi | `connectionCode` hoặc `adapterCode` | PH-04, PH-13 |
| EVT-05-07 | `{tenant}.adapter.adapter.version-approved.v1` | Phiên bản bộ điều hợp được duyệt | `adapterCode` | PH-04, `dh-runtime` |
| EVT-05-08 | `{tenant}.adapter.adapter.state-changed.v1` | Tạm dừng, tiếp tục, ngừng dùng | `adapterCode` | `dh-runtime`, PH-04, PH-16 |
| EVT-05-09 | `{tenant}.adapter.kamelet.published.v1` | Kamelet được duyệt (`COMMON` đi topic `common.adapter.kamelet.published.v1`) | `kameletName` | PH-04 |
| EVT-05-11 | `{tenant}.adapter.cdc.schema-changed.v1` | Phát hiện thay đổi lược đồ | `adapterCode` | PH-10, PH-13 |
| EVT-05-13 | `{tenant}.cdc.{adapterCode}.{schema}.{table}.v1` | Thay đổi dữ liệu (Debezium) | khóa bản ghi nguồn | Luồng PH-04, PH-06 |
| EVT-05-14 | `{tenant}.adapter.db.access-recorded.v1` | Mỗi câu lệnh CSDL của luồng | `flowCode` | `dh-integration`, PH-13 |
| EVT-05-15 | `{tenant}.adapter.flow-account.changed.v1` | Cấp, thu hồi, hết hạn tài khoản CSDL | `connectionCode` | PH-04, PH-13 |

Còn lại: EVT-05-10 (Kamelet ngừng khuyến nghị, thu hồi), EVT-05-12 (trạng thái CDC); hai topic thăm dò `{tenant}.adapter.probe.command.v1`, `{tenant}.adapter.probe.result.v1` có trong AsyncAPI nhưng chưa có mã EVT.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-01-03, 04 (PH-01) | Cập nhật `system_replica`; HTTT không còn `ACTIVE` thì chặn tạo, bật kết nối mới (ERR-05-005) | Chống trùng theo `ce_id` |
| Kết quả thăm dò `probe.result` | `ProbeResultConsumer` lưu `ConnectionTest`, cập nhật `lastPassedAt` | Chỉ chạy ở `probe-jvm` cùng tenant (BR-05-003) |
| Bản ghi truy cập CSDL từ runtime (EVT-05-14) | `DbAccessLogConsumer` ghi `DbAccessRecord` | Đệm 10.000 bản ghi phía runtime; đầy thì cảnh báo mức cao |
| Luồng phát hành, gỡ ở PH-04 | `UsageIndex` cập nhật nơi dùng; chặn `retire` khi còn dùng (ERR-05-010) | Qua `FlowQueryApi` và sự kiện nội bộ |
| Thay đổi lược đồ từ `SchemaWatcher` hoặc SMT `DhSchemaGate` | Thay đổi `BREAKING` thì dừng CDC, phát EVT-05-11 | BR-05-022 |
| Hết hạn tài khoản ghi (90 ngày) | `FlowDbAccount` hết hạn, thu role ở OpenBao | EVT-05-15 |
| Ngừng dùng kết nối quá 30 ngày | Xóa mọi phiên bản bí mật ở OpenBao | BR-05-012 |

Chuỗi runtime gọi HTTT khi xoay bí mật giữa chừng (BR-05-007, BR-05-008): runtime thử bí mật mới trước, bị từ chối thì dùng bí mật cũ và ghi `dh_adapter_secret_fallback_total`; lỗi xác thực không thử lại tự động quá một lần trong 5 phút cho cùng kết nối và môi trường để không làm hệ đích khóa tài khoản.

```mermaid
sequenceDiagram
  participant FL as Luồng PH-04
  participant RT as dh-runtime
  participant BAO as OpenBao
  participant DB as CSDL của HTTT
  FL->>RT: gọi Kamelet SQL chỉ đọc
  RT->>BAO: xin tài khoản database creds flow-tenant-flow
  BAO-->>RT: role tạm TTL 1 giờ
  RT->>DB: giao dịch READ ONLY, set app.tenant_id nếu rls
  DB-->>RT: tối đa max-rows dòng
  RT-->>FL: kết quả
  RT-)BAO: gia hạn trước khi hết hạn 10 phút
  Note over RT,DB: ghi EVT-05-14 sha256 câu lệnh, số dòng, thời gian
```

Quyền ở CSDL là chốt chặn thật (role `NOSUPERUSER`, `NOBYPASSRLS`, `default_transaction_read_only = on`); kiểm tra tĩnh VR ở PH-04 chỉ là lớp phụ (ADR-067, BR-04-015).

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-04 Tích hợp | Cùng DU, hai chiều; PH-05 là nhà cung cấp kết nối, Kamelet | Customer–Supplier (PH-04 khách) cộng Open Host Service | `AdapterReferenceApi`, API-05-014 (theo FRS PH-04), API-05-031, EVT-05-01, 04, 05, 07, 09; PH-05 nghe EVT-04-14 | PH-04 cấp khung chín chặng, PH-05 cấp Kamelet giao thức |
| PH-01 Onboarding | Thượng nguồn | Conformist | EVT-01-03, 04, API-01-063, 064; PH-01 nhắc API-05-039 | Bản sao HTTT |
| PH-02 Danh mục dịch vụ | PH-05 gọi | Customer–Supplier | API-02-002; PH-02 nhắc API-05-031 | Kiểm `apiCode` khi cấp kết nối phạm vi `API` |
| PH-06 Dữ liệu chủ | PH-05 nhắc | Customer–Supplier | API-06-022, 071 | Đối tượng phục vụ CDC, nguồn dữ liệu |
| PH-10 Sự kiện | PH-05 phát | Published Language | EVT-05-11, REST `/api/event/v1/topics` | Topic CDC đăng ký ở PH-10, lược đồ ở Apicurio |
| PH-14 Kết nối quốc gia | Hai chiều | Customer–Supplier | API-14-075, 089; PH-14 nhắc API-05-012, 020 | Bí mật chứng thư, xoay vòng |
| PH-12 Định danh | PH-05 dùng OpenBao, Keycloak | Conformist | OpenBao (ADR-012) | |
| PH-13 Giám sát | PH-05 phát | Published Language | EVT-05-04, 06, 10, 11, 14, 15 | |
| PH-16 Báo cáo chỉ tiêu | PH-16 nghe | Published Language | EVT-05-08, API-05-092 | |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). Luồng: [L06 Thiết kế và phát hành luồng](../../02-luong/L06-thiet-ke-phat-hanh-luong.md), [L13 Di trú hệ cũ](../../02-luong/L13-di-tru-he-cu.md).

## 6. Hợp đồng

- OpenAPI: [openapi-adapter.yaml](../../../datahub-docs/03-thiet-ke/api/ph05/openapi-adapter.yaml), đường gốc `https://console.{tenantHost}.datahub.example.vn/api/adapter/v1`; API `/internal` (như API-05-031) bằng token dịch vụ.
- AsyncAPI: [asyncapi-adapter.yaml](../../../datahub-docs/03-thiet-ke/api/ph05/asyncapi-adapter.yaml), EVT-05-01…15 cùng hai topic thăm dò.
- Dải lỗi: control plane `ERR-05-001…040`; runtime `ERR-05-101…120` (không có mã HTTP, như ERR-05-102 hệ đích từ chối xác thực, ERR-05-116 CDC dừng do lược đồ phá vỡ).
- Quy tắc riêng: lệnh tạo nhận `Idempotency-Key` (ERR-05-039); sửa dùng `If-Match` (ERR-05-007); ghi bí mật chỉ qua `PUT …/secret`, không API nào trả bí mật; xác minh tham chiếu bằng API nội bộ; đối tượng `COMMON` chỉ PA ghi (ERR-05-040); đóng băng PROD thì ERR-05-031 (423).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Vòng đời Connection, AdapterVersion, FlowDbAccount (mức aggregate, dữ liệu giả lập)

  @BR-05-006 @FR-05-007
  Kịch bản: Không bật môi trường khi kiểm tra đã quá 24 giờ
    Biết kết nối `dkkd-doc` tenant T68, môi trường STAGING `CONFIGURED`, lần kiểm tra đạt cách đây 30 giờ
    Khi IE gửi lệnh `enable`
    Thì lệnh trả ERR-05-009 và không phát EVT-05-01

  @BR-05-009 @FR-05-007
  Kịch bản: Bật PROD cần người duyệt khác người ghi bí mật
    Biết môi trường PROD ở `PENDING_APPROVAL`, bí mật do U-T68-IE1 ghi
    Khi U-T68-IE1 gửi `approve`
    Thì lệnh trả ERR-05-011 và môi trường vẫn `PENDING_APPROVAL`

  @BR-05-001 @FR-05-011
  Kịch bản: Bí mật không đi qua trường thường
    Biết kết nối `dkkd-doc` đang khai tham số
    Khi IE gửi tham số có giá trị giống mật khẩu ở trường không phải bí mật
    Thì lệnh trả ERR-05-006 và không lưu giá trị

  @BR-05-017 @FR-05-024
  Kịch bản: Không cấp tài khoản vào CSDL control plane
    Biết kết nối loại `db-flow` có địa chỉ trỏ tới schema `ph04` của `pg-core`
    Khi IE xin tài khoản CSDL cho luồng
    Thì lệnh trả ERR-05-016

  @BR-05-020 @FR-05-026
  Kịch bản: Tài khoản ghi cần SO đồng ý rồi IA duyệt
    Biết `FlowDbAccount` `WRITE` ở `REQUESTED`
    Khi IA gửi `approve` khi SO chưa `consent`
    Thì lệnh trả ERR-05-017 và tài khoản không được cấp

  @BR-05-022 @FR-05-051
  Kịch bản: CDC dừng khi lược đồ nguồn đổi phá vỡ
    Biết `CdcConfig` ở `STREAMING`
    Khi SchemaWatcher phát hiện thay đổi `BREAKING`
    Thì `CdcConfig` sang `PAUSED_SCHEMA` và phát EVT-05-11
    Và lệnh `resume` trả ERR-05-026 cho tới khi thay đổi được xử lý
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-04 → PH-05 (`AdapterReferenceApi`, API-05-031) | Kiểm thử Modulith, Pact HTTP cho bản REST | VR-07 nhận kết quả xác minh; không import `adapter.internal` |
| PH-04, `dh-runtime` → PH-05 (EVT-05-01, 03, 07) | Apicurio BACKWARD, Pact message | Chỉ thêm trường tùy chọn trong `v1` |
| PH-05 → PH-02 (API-02-002) | Pact HTTP | Kiểm `apiCode` khi cấp kết nối `API` |
| PH-05 → OpenBao (ghi một chiều, database engine) | Testcontainers | `dh-integration` không đọc được bí mật; role bị thu hồi đủ |
| Runtime → HTTT đích (REST, SOAP, SFTP, hàng đợi) | WireMock, Microcks giả lập, Testcontainers | Phân loại ERR-05-102…110, hành vi xoay bí mật có chuyển tiếp |
| CDC | Testcontainers (PostgreSQL, Kafka Connect, Debezium) | Dừng khi `BREAKING`; giải phóng replication slot |

### 7.3. Kịch bản sẵn có

[Thư mục Gherkin PH-05](../../../datahub-docs/05-kiem-thu/test-case/ph05/gherkin/): 37 tệp (36 TS `ts-05-01…36` và một tệp nghiệm thu tương đương Bus tích hợp, Productivity Tooling), 165 kịch bản. Tiêu biểu: TS-05-04 bật môi trường và duyệt PROD, TS-05-05 xoay vòng bí mật, TS-05-11 và TS-05-12 tài khoản CSDL chỉ đọc và quyền ghi, TS-05-25 và TS-05-26 CDC, TS-05-29 runtime phân giải kết nối, TS-05-31 không lộ bí mật, TS-05-32 cách ly tenant.

## 8. Bắt đầu phát triển

Control plane `vn.datahub.integration.adapter` (SDD §3.1): `api/` (`AdapterReferenceApi`, `KameletCatalogApi`), `web/`, `internal/{conntype,connection,secret,probe,health,dbaccess,adapterdef,cdc,kamelet,legacy,usage,settings}`, `events/`. Runtime `vn.datahub.runtime.adapter` và bộ Kamelet giao thức. Luật Modulith: `adapter` không import `flow.internal`; `flow` chỉ import `adapter.api` (CI-3).

- ADR: ADR-001, 002 và 010 (Camel Quarkus, YAML), 003, 004, 009 và 068 (GitOps), 012 (OpenBao: KV, database engine, PKI), 013, 061, 062, 063, 067 (CSDL trực tiếp có kiểm soát); thêm ADR-059 (CDC Debezium trên Kafka Connect).
- Lane và task đầu: `TK-SPEC-05-001…005`, `TK-DB-05-001…009`, `TK-SEC-05-001`, `TK-BE-05-000` (khung `dh-integration`, `dh-runtime`), rồi `TK-BE-05-001…`; tích hợp `TK-INT-05-001` (PH-02), `TK-INT-05-002`, `003` (PH-04), `TK-INT-05-006` (PH-14).
- Cổng CI: CI-3, CI-5; Testcontainers (OpenBao, PostgreSQL, Kafka Connect); kiểm thử "không lộ bí mật" bằng canary trên log, vết, phản hồi (TS-05-31).

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng EVT-05-* suy từ đối tượng chính; cột "Đợt" suy từ phase PD2, PD4, PD5 của D04-03; tên schema PH-05 chưa chép vì chưa đọc chương 1 của D03-03-PH05.
- Lệch: FRS PH-04 (mục tại dòng "Màn hình, API" của FR-04-016) ghi API-05-014 là "xác minh tham chiếu của PH-05", trong khi FRS PH-05 định nghĩa API-05-014 là `:disable` giá trị môi trường và API xác minh là API-05-031 (`POST /internal/connection-references:verify`); theo PH-05, dùng API-05-031.
- Lệch nhỏ: hai topic `probe.command` và `probe.result` có trong AsyncAPI nhưng không có mã EVT ở FRS §9.3.
- ADR-059 được SDD PH-05 gọi là "mới" nhưng tệp ADR-059 đã có trong `00-chung/adr/`; coi là đã chốt.
