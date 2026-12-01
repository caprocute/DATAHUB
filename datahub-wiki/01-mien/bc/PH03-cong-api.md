---
trang: bc/PH03
ten: Cổng API
phan_he: PH-03
ngu_canh: ApiGateway
nguon: D02-03-PH03 (BR, FR, EN, EVT, ERR), D03-02-PH03 (SDD §2.3, §3.1, §4.1, §4.7, §4.8, §4.10, §4.11, §4.12, §4.13, §8.1, §13), D03-03-PH03 (CSDL), D03-04-PH03, openapi-gateway.yaml, asyncapi-gateway.yaml, D03-01 §7.3, D04-03-01
cap_nhat: 2026-12-01
---

# PH-03 · Cổng API (bounded context `ApiGateway`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH03-frs-cong-api.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH03-sdd-cong-api.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH03-csdl-cong-api.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH03-api-cong-api.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph03/openapi-gateway.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph03/asyncapi-gateway.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-03 là cửa duy nhất vào Datahub (BR-03-001). Phân hệ gồm hai nửa chỉ nối với nhau bằng một tệp cấu hình có chữ ký: mặt phẳng dữ liệu (data plane) là hai nhóm Apache APISIX `apisix-ext` (Internet, vùng Z1) và `apisix-int` (TSLCD và nội bộ, vùng Z2) với mười plugin Lua của Datahub, WAF Coraza, OPA cạnh pod, bộ đồng bộ `dh-sync`; mặt phẳng điều khiển (control plane) là module `gateway` của `dh-connect`, tổng hợp, kiểm tra, ký và phát cấu hình từ dữ liệu của PH-01, PH-02, PH-12, PH-20. Control plane không nằm trên đường lượt gọi: `dh-connect` ngừng thì gateway vẫn chạy ít nhất 24 giờ (NFR-03-007, ADR-013).

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 1.0 Kết nối và API |
| Đơn vị triển khai (DU) | `apisix` (data plane) cộng `dh-connect` (control plane) |
| Module Modulith, package | `gateway`, `vn.datahub.connect.gateway` (control plane); plugin Lua `plugins/dh/*` và `dh-sync` (Go) ở data plane |
| Schema | `ph03_gateway` trên `pg-core` (control plane); data plane không có CSDL, dùng Valkey và tệp `apisix.yaml` |
| Nhóm REST | `/api/gateway/v1` (control plane) |
| Miền topic | `{tenant}.gateway.*` (EVT-03-01…12) |
| Đợt | Giả định wiki: theo lộ trình SDD §13.1; một số FR (FR-03-008, FR-03-010) xếp PD4 ở D04-03 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Route | `Route` (EN-03-01), `routeCode` | Quy tắc định tuyến host, đường dẫn, phương thức tới upstream, kèm chuỗi plugin | API và phiên bản API ở PH-02 |
| Upstream | `Upstream` (EN-03-02) | Nhóm backend có cân bằng tải, kiểm tra sức khỏe | Backend khai ở PH-02 (nguồn của upstream) |
| Consumer | `Consumer` (EN-03-03), `consumerCode` = `clientId` Keycloak | Hình chiếu client của HTTT trên gateway; không có trường bí mật | HTTT ở PH-01; client ở PH-12 |
| Ảnh chụp cấu hình | `ConfigSnapshot` (EN-03-09), `snapshotVersion` | Tệp khai báo đầy đủ, bất biến, có số phiên bản đơn điệu và chữ ký | Bản ghi cấu hình sửa tay (bị cấm, BR-03-016) |
| Cửa vào | `exposure` = `EXT`, `INT` | Mặc định `INT`; mở `EXT` cần bốn mắt (BR-03-015) | Vùng mạng Z1, Z2 |
| Nút gateway | `Node` (EN-03-10), `runningVersion` | Pod APISIX kèm sidecar `dh-sync`, có trạng thái đồng bộ suy ra | Pod `dh-runtime` |
| Đường bền, đường nhanh | ảnh chụp; khóa Valkey | Mọi thay đổi đi ảnh chụp; thu hồi token và tạm ngừng khẩn cấp đi thêm Valkey | Hàng đợi Kafka |
| Ngoại lệ WAF | `WafException` (EN-03-07) | Có lý do, gắn một route và một mã luật, tối đa 90 ngày (BR-03-006) | Luật vá ảo `VirtualPatch` (EN-03-08) |
| Tạm ngừng khẩn cấp | `EmergencyBlock` (EN-03-12) | Chặn route hoặc consumer có hiệu lực ≤ 60 giây (BR-03-021) | Tạm ngừng API ở PH-02 |
| Hạn mức, hạn ngạch | `RateLimitOverride` (EN-03-06), `dh-limit` | Hạn mức là cửa sổ ngắn; hạn ngạch là chu kỳ dài, chỉ để bảo vệ, không tính tiền (BR-03-020) | Quota dữ liệu quốc gia (PH-14) |
| Yêu cầu thay đổi | `ChangeRequest` (EN-03-15) | Bốn mắt cho thay đổi rủi ro cao (BR-03-019) | Yêu cầu duyệt `ReviewRequest` ở PH-02 |
| Chuyển tiếp tenant | `TenantRedirect` (EN-03-13) | Chuyển lượt gọi của tenant đã sáp nhập | Di trú hệ cũ |
| Chốt | plugin `dh-*` | Một bước kiểm soát trong chuỗi "rẻ trước, đắt sau" | Filter Spring |

## 3. Mô hình miền

### 3.1. Aggregate

Mô hình miền dưới đây là của control plane (SDD §4.7, bốn aggregate gốc). Data plane không có aggregate mà chỉ có chuỗi chốt và trạng thái cục bộ.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán |
|---|---|---|---|
| `Route` | `Upstream` (EN-03-02), `PlanPolicy` (EN-03-05), `WafException` (EN-03-07), `RateLimitOverride` (EN-03-06), VO `Exposure`, `Policy` | `routeCode` duy nhất kể cả đã gỡ (BR-03-029); host và đường dẫn không trùng route của tenant khác (BR-03-026); `EXT` chỉ khi có `ChangeRequest` đã duyệt và còn hiệu lực (BR-03-015); chỉ phát khi có lược đồ OpenAPI đã duyệt, chính sách OPA, phương thức bảo mật hợp lệ (BR-03-014); ngoại lệ WAF ≤ 90 ngày, người duyệt khác người đề nghị (BR-03-006) | `version`, `If-Match` (ERR-03-004); lệnh hệ thống thử lại tối đa 3 lần |
| `Consumer` | `ConsumerCredential` (EN-03-04, chỉ phần công khai), vân tay chứng thư | `consumerCode` = `clientId`, duy nhất; không trường bí mật; tối đa 2 vân tay cùng lúc (BR-03-022); `SecretFieldGuard` chặn khóa bí mật | `version`; lũy đẳng bằng `Idempotency-Key` (giữ 24 giờ) |
| `ConfigSnapshot` | `SnapshotViolation`, bản ghi `builtFrom` | `snapshotVersion` tăng đơn điệu theo site; chỉ `SIGNED` mới phát; quay lui sinh bản mới nội dung cũ (BR-03-016, 018) | Khóa tổng hợp `pg_advisory_lock` theo `hash(site, tenant)` (ERR-03-006) |
| `ChangeRequest` | `payload`, `ChangeType` (ngoại lệ hoặc luật vá WAF, đổi chế độ WAF, mở `EXT`, hạ hạn mức tenant) | `decidedBy` khác `requestedBy` so theo tài khoản; một yêu cầu đang chờ cho cùng đối tượng; bốn thay đổi rủi ro cao (BR-03-019) | `version` |

Bản ghi độc lập, vòng đời ngắn: `EmergencyBlock` (EN-03-12, một khối hoạt động mỗi đối tượng), `TenantRedirect` (EN-03-13), `EdgeCertificate` (EN-03-11), `IpBlock` (EN-03-14), `TlsException` (EN-03-20, ≤ 180 ngày), `ClientCa` (EN-03-19), `EdgeHost` (EN-03-16), `SubscriptionRef` (EN-03-17, bản chiếu đăng ký từ PH-02), `PolicyTemplateSetting` (EN-03-18).

```mermaid
classDiagram
  class Route
  class Upstream
  class Consumer
  class WafException
  class RateLimitOverride
  class ConfigSnapshot
  class ChangeRequest
  class EmergencyBlock
  Route --> Upstream
  Route o-- WafException
  Route o-- RateLimitOverride
  Consumer ..> Route : đăng ký sử dụng
  ConfigSnapshot ..> Route : builtFrom
  EmergencyBlock ..> Route : targetCode
  EmergencyBlock ..> Consumer : targetCode
  ChangeRequest ..> Route : áp khi duyệt
```

Aggregate tham chiếu nhau bằng mã (`routeCode`, `consumerCode`), không bằng đối tượng. `ConfigSnapshot` là kết quả dẫn xuất từ nguồn PH-02 và PH-01, không phải nguồn sự thật nghiệp vụ.

Chuỗi chốt ở data plane (SDD §4.1; thứ tự "rẻ trước, đắt sau"; mười plugin ở pha `rewrite`, trừ `dh-problem` ở pha lọc): `dh-edge` (TLS, mTLS, giới hạn thân, CORS, tiêu đề bảo mật), `dh-ip-block`, `dh-waf-guard` (Coraza CRS, tự hạ về phát hiện khi quá tải), `dh-auth` (JWT cục bộ, tenant, đăng ký, phạm vi), `dh-revocation`, `dh-kill-switch`, `dh-path-acl`, `dh-limit` và `dh-adaptive-throttle` (hạn mức ba tầng, điều tiết theo backend), rồi OPA và định tuyến; `dh-problem` là bộ định dạng lỗi RFC 9457 duy nhất (BR-03-023).

### 3.2. Vòng đời

Vòng đời `Route` (SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> PENDING : tổng hợp xong
  PENDING --> ACTIVE : ảnh chụp được nạp
  ACTIVE --> STOPPED : stop
  STOPPED --> ACTIVE : start
  ACTIVE --> SUSPENDED : suspend
  SUSPENDED --> ACTIVE : resume
  ACTIVE --> SUNSET : sunsetAt đến
  STOPPED --> RETIRED : PH-02 ngừng dùng
  SUNSET --> RETIRED : quá hạn giữ
  RETIRED --> [*]
```

`PENDING` chuyển `ACTIVE` khi `NodeStateEvaluator` thấy mọi nút đã chạy phiên bản chứa route. `STOPPED` và `SUSPENDED` không chuyển thẳng sang nhau (ERR-03-023). `SUNSET` yêu cầu phục vụ song song ≥ 180 ngày với tiêu đề `Deprecation`, `Sunset` (BR-03-030).

Vòng đời `ConfigSnapshot` (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> BUILT : tổng hợp
  BUILT --> REJECTED : kiểm tra có lỗi
  BUILT --> SIGNED : đạt và ký
  SIGNED --> PUBLISHED : ghi bucket và Git
  PUBLISHED --> APPLIED : mọi nút IN_SYNC
  PUBLISHED --> PARTIAL : nút LAGGING quá hạn
  PARTIAL --> APPLIED : nút còn lại nạp xong
  APPLIED --> SUPERSEDED : có bản mới hơn
  PARTIAL --> SUPERSEDED : có bản mới hơn
```

Chỉ `SIGNED` mới phát; nút `dh-sync` từ chối bản không hợp lệ hoặc không mới hơn bản đang chạy. Quay lui không đưa phiên bản cũ trở lại mà tạo ảnh chụp mới mang nội dung cũ, sau đó tenant ở trạng thái giữ cho tới khi bỏ giữ (API-03-098).

Các máy còn lại (`Consumer`: `ACTIVE`, `SUSPENDED`, `DELETED`; `WafException`: `REQUESTED`, `ACTIVE`, `EXPIRING`, `EXPIRED`, `REVOKED`, `REJECTED`; `ChangeRequest`: `PENDING`, `APPROVED`, `REJECTED`, `EXPIRED`; `EmergencyBlock`, `TenantRedirect`, `TlsException`, chế độ WAF của nút, `dh-sync`) có bảng ở SDD §8.1.

### 3.3. Value object và kiểu chuẩn

| VO | Ý nghĩa | Ghi chú |
|---|---|---|
| `RouteCode`, `ConsumerCode` | Mã bất biến, không dùng lại | `T-CODE` |
| `Exposure` | `EXT` hoặc `INT` | Mặc định `INT` |
| `PriorityGroup` | Nhóm ưu tiên, `ESSENTIAL` được nới tần suất (BR-03-009) | |
| `SnapshotVersion`, `ContentHash` | Số tăng đơn điệu và băm nội dung chính tắc (YAML khóa sắp tăng dần) | Cùng đầu vào cho cùng băm |
| `FastKey` | Khóa Valkey `{T}:revoked:*`, `{T}:kill:*` | TTL bằng thời gian sống token còn lại cộng 60 giây |
| `PolicyPrecedence` | Thứ tự ưu tiên ghi đè hạn mức | `PolicyPrecedenceResolver` |
| `ApisixImage` | Phiên bản ảnh APISIX trong manifest | `dh-sync` từ chối ảnh khác phiên bản đang chạy |

Kiểu chuẩn D00-01 §5: `T-ID`, `T-CODE`, `T-TS`, `T-ENUM`, `T-JSON`, `T-TENANT`, `T-TRACE`, `T-DUE`.

## 4. Hành vi

### 4.1. Lệnh

Lệnh dưới đây thuộc control plane; lượt gọi dữ liệu không phải lệnh của phân hệ. Danh mục đầy đủ: [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo hoặc cập nhật consumer | `PUT /consumers/{consumerCode}` (API-03-013) | `Consumer` | Không trường bí mật; scope `gateway:sync` | EVT-03-04 | ERR-03-002, 003, 022 |
| Cập nhật khóa công khai | `PUT /consumers/{consumerCode}/credentials` (API-03-014) | `Consumer` | Tối đa 2 vân tay | EVT-03-04 | ERR-03-003 |
| Gỡ consumer | `DELETE /consumers/{consumerCode}` (API-03-015) | `Consumer` | Không còn đăng ký hiệu lực | EVT-03-04 | ERR-03-017 |
| Dừng, mở API | `POST /routes/{routeCode}:stop` (API-03-003), `:start` (API-03-004) | `Route` | Route `ACTIVE` | EVT-03-03 | ERR-03-023 |
| Đặt cửa vào | `PUT /routes/{routeCode}/exposure` (API-03-008) | `Route`, `ChangeRequest` | `EXT` cần bốn mắt, WAF chế độ chặn (BR-03-015) | EVT-03-03 | ERR-03-008, 011, 027 |
| Tạm ngừng khẩn cấp route, consumer | `POST /routes/{routeCode}:suspend` (API-03-019), `/consumers/{consumerCode}:suspend` (API-03-017) | `EmergencyBlock` | Chưa có khối hoạt động | EVT-03-03, 04, 09 | ERR-03-019, 023 |
| Thu hồi token | `POST /revocations` (API-03-053) | `revoked_token` | Scope `gateway:revoke`, tenant từ token dịch vụ | EVT-03-09 | ERR-03-022 |
| Đặt hạn mức toàn tenant | `PUT /tenant-limits` (API-03-024) | `ChangeRequest` | Hạ cần bốn mắt (BR-03-019) | EVT-03-11 | ERR-03-018 |
| Đổi chế độ WAF | `PUT /waf/mode` (API-03-041) | `ChangeRequest` | Bốn mắt | EVT-03-05 | ERR-03-008, 027 |
| Đề nghị, duyệt ngoại lệ WAF | `POST /waf/exceptions` (API-03-043), `:approve` (API-03-044) | `WafException` | Lý do, ≤ 90 ngày, duyệt khác người đề nghị | EVT-03-05 | ERR-03-008, 009, 010 |
| Luật vá ảo | `POST /waf/virtual-patches` (API-03-048) | `VirtualPatch` | Hạn, bốn mắt | EVT-03-05 | ERR-03-009 |
| Tổng hợp, ký ảnh chụp | `POST /snapshots:build` (API-03-059) | `ConfigSnapshot` | Kiểm tra CHK-01…18 đạt | EVT-03-12 khi bị từ chối | ERR-03-005, 006, 015 |
| Phát ảnh chụp | `POST /snapshots/{version}:publish` (API-03-060) | `ConfigSnapshot` | `SIGNED`, phiên bản lớn hơn bản đã phát | EVT-03-01 | ERR-03-006, 014 |
| Quay lui | `POST /snapshots/{version}:rollback` (API-03-061) | `ConfigSnapshot` | Đích không tham chiếu đối tượng đã gỡ | EVT-03-02 | ERR-03-007 |
| Bỏ giữ sau quay lui | `POST /snapshots:release-hold` (API-03-098) | `tenant_hold` | Quyền vận hành | (không) | ERR-03-006 |
| Chuyển tiếp tenant sáp nhập | `POST /tenant-redirects` (API-03-095), `:end` (API-03-096) | `TenantRedirect` | Nguồn `MERGED`, đích `ACTIVE` | EVT-03-10 | ERR-03-025 |
| Duyệt yêu cầu thay đổi | `POST /change-requests/{requestId}:approve` (API-03-072) | `ChangeRequest` | `FourEyesGuard` | EVT-03-05, 11 | ERR-03-008 |

### 4.2. Truy vấn và mô hình đọc

Control plane đọc nguồn qua `SourceReader`, lớp duy nhất biết `catalog.api` (`PublishedConfigApi`) và `onboarding.api`; nguồn không trả thì dùng bản chiếu gần nhất, cảnh báo quá 24 giờ (`dh_gateway_source_stale_seconds`). Bản chiếu đăng ký từ PH-02 (EN-03-17) và host, hạn mức hợp đồng, trạng thái `MERGED` từ PH-20 giữ ở `ph03_gateway`. Truy vấn người dùng: nhật ký lượt gọi che dữ liệu (ClickHouse, FR-03-050, 051), bảng tổng quan, trạng thái nút (`IN_SYNC`, `LAGGING`, `FAILED`, `UNKNOWN`), báo cáo sử dụng theo HTTT và gói (FR-03-058); 47 API GET. `GatewaySyncStatusApi` (gói `gateway.api`) cho saga PH-01 hỏi `syncState` của consumer. Ở data plane, quyết định dùng dữ liệu đã nạp: JWKS đã đệm, bộ đếm Valkey, gói chính sách OPA; JWKS hay OPA hết hạn đệm thì đóng an toàn `503` (ERR-03-124).

### 4.3. Sự kiện miền

Khóa phân vùng giả định là `routeCode` hoặc `consumerCode`; AsyncAPI là nguồn chính xác.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-03-01 | `{tenant}.gateway.snapshot.published.v1` | Ảnh chụp được phát | `snapshotVersion` | PH-02, PH-13, PH-18 |
| EVT-03-02 | `{tenant}.gateway.snapshot.rolled-back.v1` | Quay lui cấu hình | `snapshotVersion` | PH-02, PH-13 |
| EVT-03-03 | `{tenant}.gateway.route.state-changed.v1` | Route dừng, mở, tạm ngừng, `SUNSET`, `RETIRED`, đổi cửa | `routeCode` | PH-02, PH-13, PH-15 |
| EVT-03-04 | `{tenant}.gateway.consumer.state-changed.v1` | Consumer tạo, đổi, tạm ngừng, gỡ | `consumerCode` | PH-01, PH-13 |
| EVT-03-05 | `{tenant}.gateway.waf-exception.changed.v1` | Ngoại lệ WAF đề nghị, duyệt, từ chối, thu hồi, hết hạn | `routeCode` | PH-13, thông báo SO |
| EVT-03-07 | `{tenant}.gateway.quota.threshold-reached.v1` | HTTT đạt 80% hoặc 100% hạn ngạch | `consumerCode` | PH-02, đầu mối HTTT, TA |
| EVT-03-09 | `{tenant}.gateway.security.alert-raised.v1` | Sự kiện an ninh, vận hành của gateway | tenant | PH-13 (SIEM) |
| EVT-03-10 | `{tenant}.gateway.tenant-redirect.changed.v1` | Chuyển tiếp tenant bắt đầu, kết thúc | tenant | PH-20, PH-13 |
| EVT-03-11 | `{tenant}.gateway.limit.changed.v1` | Hạn mức tenant, ghi đè đổi | tenant | PH-13, PH-20 |
| EVT-03-12 | `{tenant}.gateway.snapshot.rejected.v1` | Ảnh chụp bị từ chối khi kiểm tra | `snapshotVersion` | PH-02, người phát hành |

Còn lại: EVT-03-06 (ngoại lệ WAF còn 7 ngày), EVT-03-08 (chứng thư biên còn dưới 30 ngày). Cảnh báo hạn ngạch đi từ data plane qua luồng Valkey `{T}:evt:quota`, `QuotaEventConsumer` ghi outbox EVT-03-07.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-02-05, 06, 08, 10, 11 (PH-02) hoặc tác vụ đối chiếu 5 phút | `BuildCoordinator` gom trong `gw.snapshot.debounceSeconds` (3 giây) rồi tổng hợp lại tenant | Đối chiếu con trỏ nguồn bắt sự kiện lỡ; hoặc gọi `changesSince(sourceVersion)` ở PH-02 |
| EVT-01-03, 04 (PH-01) tạm ngừng HTTT | Mọi consumer của HTTT sang `SUSPENDED` (BR-03-022) | PH-01 gọi API-03-013; đường khẩn cấp cho hiệu lực nhanh hơn |
| Tạo, gỡ consumer từ saga PH-01 (API-03-013, 015) | Ghi `Consumer`, tổng hợp, báo `syncState` | Lũy đẳng bằng `Idempotency-Key`; mục tiêu `IN_SYNC` ≤ 10 giây |
| Thu hồi token từ PH-12 (API-03-053) | Ghi `revoked_token` và khóa Valkey, trả `202` kèm `effectiveBy` | Đường bù: plugin kéo API-12-079 mỗi 10 giây |
| Trạng thái tenant `MERGED`, tạm ngừng (PH-20) | Tạo `TenantRedirect` hoặc chặn mức tenant | EVT-03-10 phát ngược cho PH-20 |
| Nút báo phiên bản (chỉ số `dh_gateway_config_version`) | `NodeStateEvaluator` đổi `Route` `PENDING` sang `ACTIVE`, snapshot sang `APPLIED`, `PARTIAL` | Dựa trên chỉ số, không phải sự kiện Kafka |

Saga kết nạp (SAD §7.3): PH-03 là bước cuối `CONSUMER` của saga do PH-01 điều phối; `Consumer` là bước có thể bù trừ bằng `DELETE`. Tạm ngừng HTTT chặn ở cổng trước (`BLOCK_GATEWAY`), PH-12 sau, đúng thứ tự "cổng đi trước" của PH-01 (BR-01-023).

```mermaid
sequenceDiagram
  participant CP as dh-connect gateway
  participant BAO as OpenBao transit
  participant STO as Garage và Git
  participant SY as dh-sync ở pod
  participant AP as APISIX
  CP->>CP: tổng hợp, kiểm tra CHK-01 đến 18
  CP->>BAO: ký ảnh chụp
  BAO-->>CP: chữ ký
  CP->>STO: ghi ảnh chụp và con trỏ current
  SY->>STO: thấy con trỏ current đổi
  SY->>SY: kiểm chữ ký, băm, phiên bản, lược đồ
  SY->>AP: ghi apisix.yaml bằng đổi tên nguyên tử
  AP-->>SY: báo phiên bản đang chạy
  SY-->>CP: chỉ số phiên bản, quá 10 giây thì khôi phục bản trước
```

Nút chỉ chuyển sang cấu hình mới khi đã qua kiểm tra; nạp lỗi thì giữ bản trước (BR-03-010, 018).

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-02 Danh mục dịch vụ | Hạ nguồn của PH-02 | Conformist: dùng dữ liệu công bố nguyên trạng | `PublishedConfigApi` (API-02-080), API-02-082, EVT-02-05, 06, 08 | PH-03 phát EVT-03-01, 03, 07, 12 ngược cho PH-02 |
| PH-01 Onboarding | Hạ nguồn của PH-01 (nhận lệnh consumer) | Open Host Service | API-03-013…015, `GatewaySyncStatusApi`, EVT-03-04 | |
| PH-12 Định danh, phân quyền | Hai chiều | Customer–Supplier; OPA, JWKS là Published Language | API-12-079, API-03-053 | Gói chính sách OPA qua bucket `dh-platform-policy` |
| PH-20 Quản trị tenant | Hạ nguồn | Conformist | Host, hạn mức hợp đồng, `MERGED`; EVT-03-10, 11 | |
| PH-13 Giám sát, kiểm toán | PH-03 phát | Published Language | OTLP, siêu dữ liệu lượt gọi, EVT-03-01, 09 | |
| PH-14 Kết nối quốc gia | PH-03 nhắc | Customer–Supplier | API-14-075, EVT-14-13 | |
| PH-15 Cổng nhà phát triển | Phục vụ qua route `EXT` | Open Host Service | API-15-082, EVT-03-03 | Mở `EXT` theo BR-03-015 |
| PH-04 Tích hợp | Là upstream | Customer–Supplier | Route đến luồng PH-04 qua khung route PH-02 | |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). Luồng: [L04 Tra cứu đồng bộ qua cổng](../../02-luong/L04-tra-cuu-dong-bo-qua-cong.md), [L03 Công bố và đăng ký API](../../02-luong/L03-cong-bo-va-dang-ky-api.md).

## 6. Hợp đồng

- OpenAPI: [openapi-gateway.yaml](../../../datahub-docs/03-thiet-ke/api/ph03/openapi-gateway.yaml); đường gốc `https://console.{tenantHost}.datahub.example.vn/api/gateway/v1`; API `/internal` bằng token dịch vụ với scope `gateway:sync`, `gateway:revoke`.
- AsyncAPI: [asyncapi-gateway.yaml](../../../datahub-docs/03-thiet-ke/api/ph03/asyncapi-gateway.yaml), EVT-03-01…12.
- Dải lỗi: control plane `ERR-03-001…027`; data plane `ERR-03-101…123` và hơn (như ERR-03-124, 129 trong SDD), luôn RFC 9457 kèm `X-Trace-Id` (BR-03-023).
- Quy tắc riêng: `Idempotency-Key` cho lệnh ghi consumer; `If-Match` cho sửa (ERR-03-004); mọi phản hồi có hạn mức mang `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset` (BR-03-024); lệnh khẩn cấp trả `202` kèm `effectiveBy`. Lượt gọi dữ liệu không thuộc OpenAPI này: hợp đồng là OpenAPI của từng dịch vụ ở PH-02.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Cổng API: route, consumer, ảnh chụp (mức aggregate, dữ liệu giả lập)

  @BR-03-019 @FR-03-007
  Kịch bản: Người duyệt ngoại lệ WAF phải khác người đề nghị
    Biết ngoại lệ WAF của route `dvc-hotich-v1` tenant T68 ở `REQUESTED`, đề nghị bởi U-T68-SO1
    Khi U-T68-SO1 gửi lệnh `approve`
    Thì lệnh bị từ chối với ERR-03-008 và ngoại lệ vẫn `REQUESTED`

  @BR-03-006 @FR-03-007
  Kịch bản: Ngoại lệ WAF không quá 90 ngày
    Biết route `dvc-hotich-v1` và mã luật CRS tồn tại
    Khi SO đề nghị ngoại lệ với `expiresAt` sau 120 ngày
    Thì lệnh trả ERR-03-009 và không tạo ngoại lệ

  @BR-03-016 @BR-03-018 @FR-03-041
  Kịch bản: Quay lui sinh ảnh chụp mới, không đưa phiên bản cũ trở lại
    Biết ảnh chụp phiên bản 42 đã `APPLIED`, phiên bản 41 hợp lệ
    Khi PA gửi `rollback` về 41
    Thì sinh ảnh chụp 43 có nội dung của 41 và phát EVT-03-02
    Và tenant vào trạng thái giữ cho tới khi gọi `release-hold`

  @BR-03-022 @FR-03-046
  Kịch bản: Consumer không nhận trường bí mật
    Biết saga kết nạp của `HT-DVC` đang ở bước tạo consumer
    Khi PH-01 gọi `PUT /consumers/{consumerCode}` kèm trường `clientSecret`
    Thì lệnh trả ERR-03-003 và không ghi giá trị nào

  @BR-03-015 @FR-03-038
  Kịch bản: Mở route ra Internet cần bốn mắt
    Biết route `dvc-hotich-v1` ở cửa `INT`, WAF đang chế độ chặn
    Khi TO đặt `exposure` `EXT` mà chưa có yêu cầu thay đổi được duyệt
    Thì lệnh trả ERR-03-008 hoặc ERR-03-011 và route giữ nguyên `INT`

  @BR-03-021 @FR-03-047
  Kịch bản: Tạm ngừng khẩn cấp đi hai đường
    Biết consumer `HT-DVC` ở `ACTIVE` và Valkey khả dụng
    Khi SO gửi `suspend`
    Thì ghi `EmergencyBlock` `ACTIVE` và khóa Valkey, kích hoạt tổng hợp tức thì
    Và phát EVT-03-04
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-03 → PH-02 (`PublishedConfigApi`, API-02-080) | Pact HTTP, `can-i-deploy` (cặp rủi ro cao) | Lược đồ dữ liệu công bố, `ETag` và `gap = true` khớp |
| PH-01 → PH-03 (API-03-013…015) | Pact HTTP | Lũy đẳng theo `Idempotency-Key`; từ chối trường bí mật |
| PH-12 → PH-03 (API-03-053) | Pact HTTP | `202` kèm `effectiveBy` |
| PH-02, PH-13, PH-20 → PH-03 (EVT-03-*) | Apicurio BACKWARD | Chỉ thêm trường tùy chọn trong `v1` |
| Data plane (plugin Lua, `dh-sync`) | Kiểm thử đơn vị Lua, Testcontainers với APISIX thật; Microcks hoặc WireMock cho backend, JWKS | Thứ tự chốt, mã lỗi `ERR-03-1xx`; nạp lỗi thì khôi phục bản trước |

### 7.3. Kịch bản sẵn có

[Thư mục Gherkin PH-03](../../../datahub-docs/05-kiem-thu/test-case/ph03/gherkin/): 33 tệp (32 TS `ts-03-01…32` và một tệp nghiệm thu tương đương API Management cũ), 147 kịch bản. Tiêu biểu: TS-03-08 thu hồi token nhanh và tạm ngừng khẩn cấp, TS-03-11 suy giảm khi Valkey mất, TS-03-16 tổng hợp, kiểm tra, ký ảnh chụp, TS-03-17 phát, nạp nóng và quay lui, TS-03-24 duyệt bốn mắt xuyên suốt, TS-03-27 cách ly tenant.

## 8. Bắt đầu phát triển

Control plane `vn.datahub.connect.gateway` (SDD §3.1): `api/` (`GatewaySyncStatusApi`), `web/`, `internal/{model,assemble,validate,snapshot,consumer,fastblock,waf,limits,edge,routing,change,nodes,observe,simulate,migration,settings}`, `events/`. ArchUnit: `gateway` chỉ import `catalog.api` và `onboarding.api`; `assemble` đọc nguồn chỉ qua `SourceReader`. Data plane: `plugins/dh/*` (Lua, mười plugin), `dh-sync` (Go, ký, băm, ghi nguyên tử), ảnh `apache/apisix:3.11.0-debian` kèm Coraza proxy-wasm, ký cosign (SDD §2.4).

- ADR: ADR-001, 003, 005 (APISIX standalone, không etcd), 006, 009 và 068 (Git cấu hình), 011, 012 (khóa ký transit), 013, 033, 042, 046, 070.
- Lane và task đầu: `TK-SPEC-03-001…005`, `TK-DB-03-001…010`, `TK-SEC-03-001`, `TK-BE-03-000` (khung `apisix` và `dh-connect`), rồi `TK-BE-03-001…` theo FR (chốt biên trước, rồi xác thực, hạn mức, tổng hợp).
- Cổng CI: CI-3, CI-5; kiểm thử thuộc tính "thứ tự chốt"; Testcontainers với APISIX; kiểm bảy điều về APISIX 3.11 cần xác minh (SDD §13.1).

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng EVT-03-* suy từ đối tượng chính; cột "Đợt" suy từ phase PD2 và PD4 của D04-03.
- Giả định SDD: yêu cầu thay đổi `PENDING` quá 14 ngày thì `EXPIRED`.
- Lệch giữa tài liệu gốc:
  - SDD PH-01 §4.10 viết APISIX nhận cấu hình qua etcd và PH-01 gọi `ConsumerGatewayApi` trong tiến trình (D03-02-PH01 §2.3); SDD PH-03 §2.3 và ADR-005 chốt standalone, không etcd, PH-01 gọi REST API-03-013…015 và `gateway.api` chỉ có `GatewaySyncStatusApi`.
  - SDD PH-03 §4.12 nhắc plugin `dh-authz` kéo API-12-079, nhưng danh mục mười plugin ở §4.1 và mục "Đề nghị đồng bộ" không có `dh-authz`.
  - Cụm từ "sáu plugin theo FRS" so với mười plugin Datahub: SDD đề nghị ADR mới (chưa tạo) cho bốn plugin bổ sung và việc thay plugin dựng sẵn.
  - Dải `ERR-03-1xx` ở FRS liệt kê tới 123; SDD dùng thêm ERR-03-124 và 129, cần xác nhận đã nằm trong FRS.
- Câu hỏi mở ở SDD §13.3 (Q03-20 nâng cấp cuốn chiếu hai ảnh chụp, Q03-22 viết `dh-sync` bằng Go) và bảy điều về APISIX 3.11 cần xác minh.
