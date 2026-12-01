---
trang: bc/PH14
ten: Kết nối quốc gia
phan_he: PH-14
ngu_canh: NationalGateway
nguon: D02-03-PH14 (FRS), D03-02-PH14 (SDD §2.1, §2.3, §3.1, §4.1, §4.4, §8.1, §12), D03-03-PH14 (CSDL), D03-04-PH14 (API §4, §6), ph14/openapi-national.yaml, ph14/asyncapi-national.yaml, test-case/ph14/gherkin
cap_nhat: 2026-12-01
---

# PH-14 · Kết nối quốc gia (bounded context `NationalGateway`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH14-frs-ket-noi-quoc-gia.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH14-sdd-ket-noi-quoc-gia.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH14-csdl-ket-noi-quoc-gia.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH14-api-ket-noi-quoc-gia.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph14/openapi-national.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph14/asyncapi-national.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-14 là **Anticorruption Layer** giữa Datahub và các nền tảng quốc gia: NDXP (trước đây NGSP), NDOP và hệ thống nhận đăng ký danh mục dịch vụ của Bộ. Mô hình, giao thức, cách ký số, hạn mức và đặc tả của trung ương dừng ở biên PH-14; phía trong chỉ thấy "dịch vụ quốc gia" đã chuẩn hóa thành JSON, có mục đích khai thác, đệm, hạn mức và sổ giao dịch. HTTT của tỉnh không bao giờ giữ thông tin xác thực quốc gia (BR-14-007).

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 2.0 Tích hợp và sự kiện |
| DU | `dh-runtime` (mặt phẳng dữ liệu, hồ sơ `national-gateway`) + `dh-integration` (mặt phẳng điều khiển) |
| Module Modulith, package | `national`, `vn.datahub.integration.national`; thư viện cổng `vn.datahub.runtime.national` |
| Schema | `ph14_national` trên `pg-core`, thuộc `dh-integration`; mặt phẳng dữ liệu không nối CSDL |
| Nhóm REST | `/api/national/v1` (quản trị), `/internal/national/v1` (gọi, hàng chờ), `/inbound/v1/{endpointCode}/{serviceCode}` (chiều vào) |
| Miền topic | `{tenant}.national.*` (17 sự kiện công bố + 3 topic nội bộ) |
| Đợt | PD3 là chính; dữ liệu chủ hai chiều (FR-14-044) và dữ liệu mở NDOP (FR-14-045) ở PD5; thông báo từ quốc gia (FR-14-042) ở PD4 |

Hai mặt phẳng không gọi nhau trên đường đi của một lượt gọi: điều khiển sang dữ liệu bằng ảnh chụp cấu hình (`SnapshotBuilder`, `ConfigSyncer`), dữ liệu sang điều khiển bằng Kafka (`LedgerSpool`). Nhờ vậy `dh-integration` ngừng 24 giờ vẫn không làm đứt lượt gọi (SDD §12, kiểm thử hỗn loạn).

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Nền tảng quốc gia | `NationalPlatform`, `platformCode` | Một đích kết nối: NDXP, NDOP hoặc loại `REGISTRY` | HTTT thành viên của PH-01 |
| Dịch vụ quốc gia | `NationalService`, `serviceCode` | Dịch vụ do trung ương cung cấp, có hợp đồng, mức nhạy cảm, đệm, ký số; mã nội bộ khác `Service-code` của trung ương | API của Datahub ở PH-02 |
| Đặc tả dịch vụ | `ServiceSpec`, `specVersion` | OpenAPI, XSD hoặc WSDL có phiên bản; bản `ACTIVE` bất biến | Hợp đồng OpenAPI của wiki |
| Cung cấp lại | `ServiceExposure` | Đóng gói dịch vụ quốc gia thành API Datahub để HTTT tỉnh gọi không cần thông tin xác thực quốc gia | Đăng ký sử dụng của PH-02 |
| Nhãn đối chiếu | `ReconcileLabel` | `STILL`, `SPEC_CHANGED`, `DISCONTINUED`, `UNKNOWN` khi so với danh mục NDXP (BR-14-024) | Trạng thái vòng đời dịch vụ |
| Luật định tuyến | `RoutingRule` | Chọn nền tảng và dịch vụ đích, có dự phòng chỉ cho thao tác đọc (BR-14-023) | Luồng của PH-04 |
| Chứng thư số | `NationalCertificate`, `keyRef` | Chứng thư ký bản tin; khóa riêng chỉ ở OpenBao `transit` (BR-14-004) | Chứng thư mTLS của client ở PH-12 |
| Sự cố chữ ký | `SignatureIncident` | Chữ ký, chuỗi tin cậy hay thời điểm ký sai: sự cố an ninh, không phải lỗi kỹ thuật (BR-14-003) | Lỗi mạng |
| Hạn mức | `QuotaPolicy`, `QuotaAllocation` | Số lượt truy vấn trung ương cho phép, có căn cứ văn bản (BR-14-011), phân bổ theo HTTT | Rate limit của APISIX |
| Mục đích khai thác | `PurposeGuard` | Mục đích hợp lệ kèm mã thủ tục, mã hồ sơ cho dữ liệu cá nhân (BR-14-008) | Mục đích xử lý của PH-09 (PH-14 hỏi PH-09) |
| Giao dịch quốc gia | `national_transaction`, `transactionCode` | Mã đối soát với trung ương, dạng `{TENANT}-{yyyyMMdd}-{10 ký tự}` (BR-14-020) | Giao dịch thanh toán của PH-19 |
| Đệm, dữ liệu quá hạn | `ResponseCache`, `stale` | Chỉ dùng dữ liệu quá hạn khi quốc gia lỗi, dịch vụ `staleAllowed`, thao tác đọc (BR-14-016) | Đệm của PH-03 |
| Ngắt mạch | `PlatformBreaker` | `CLOSED`, `OPEN`, `HALF_OPEN` theo nền tảng | Ngắt mạch ở PH-04 |
| Chiều vào | `InboundEndpoint`, `AllowedSender` | Điểm cuối nhận yêu cầu từ quốc gia; tenant xác định từ điểm cuối (BR-14-027) | Webhook của PH-10 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 nêu ba aggregate gốc (`NationalPlatform`, `NationalService`, `NationalCertificate`), các thực thể còn lại thuộc một trong ba hoặc đứng riêng với khóa ngoài. Bảng nêu cả các thực thể đứng riêng để người phát triển biết ranh giới giao dịch.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `NationalPlatform` | `national_platform` (EN-14-01), `QuotaPolicy` (EN-14-06), `QuotaAllocation` (EN-14-07), `InboundEndpoint` và `AllowedSender` (EN-14-09), `SyncRun` (EN-14-10) | BR-14-022 (bật cần bốn mắt), BR-14-003 (`securityHold` chỉ SO giải trừ), BR-14-011, BR-14-027 | Mã duy nhất trong tenant kể cả `RETIRED`; `ACTIVE` cần kiểm tra kết nối đạt trong 24 giờ khớp phiên bản kết nối PH-05; `If-Match` |
| `NationalService` | `national_service` (EN-14-02), `ServiceSpec` (EN-14-03), `ServiceExposure` (EN-14-11) | BR-14-014 (không đệm `SENSITIVE`, thao tác ghi), BR-14-024, BR-14-025 | `ACTIVE` chỉ khi có đặc tả `ACTIVE` và nền tảng `ACTIVE`; đặc tả `ACTIVE` bất biến, cùng `specVersion` khác `checksum` bị từ chối (ERR-14-010) |
| `NationalCertificate` | `national_certificate` (EN-14-05), `SignatureIncident` (EN-14-12) | BR-14-004, BR-14-017, BR-14-018, BR-14-019 | Mỗi (nền tảng, mục đích) tối đa một chứng thư `ACTIVE`; khóa riêng không có trong bảng, chỉ `keyRef` |
| `RoutingRule` | `routing_rule` (EN-14-04) | BR-14-022, BR-14-023 | Không trùng (điều kiện, `priority`) khi đang hoạt động (ERR-14-013) |
| Giao dịch chiều ra | `national_transaction` (EN-14-08), `async_request` (EN-14-13) | BR-14-020, BR-14-021, BR-14-030 | Chuyển trạng thái chỉ đi tiến, bản ghi hạng cao hơn thắng khi `LedgerConsumer` nhận |
| `AnomalyAlert` | `anomaly_alert` (EN-14-14) | Phát hiện bất thường khai thác (FR-14-050 trở đi) | Theo `alertId` |
| `ParallelRun` | `parallel_run` (EN-14-15) | BR-14-033 (chỉ thao tác đọc, không tự sửa kết quả) | Theo `runId` |

Bảng hỗ trợ không có mã EN: `approval_request` (bốn mắt dùng chung cho tám loại thay đổi), `worker_command`, `access_block`, `inbound_route`, `health_state`, `config_revision`, `credential_rotation`, `reconcile_run`.

```mermaid
classDiagram
  class NationalPlatform
  class NationalService
  class ServiceSpec
  class ServiceExposure
  class RoutingRule
  class NationalCertificate
  class QuotaPolicy
  class QuotaAllocation
  class InboundEndpoint
  class SyncRun
  class SignatureIncident
  NationalPlatform "1" o-- "*" NationalService
  NationalService "1" *-- "*" ServiceSpec
  NationalService "1" o-- "0..1" ServiceExposure
  RoutingRule "*" --> "*" NationalService : theo serviceCode
  NationalPlatform "1" o-- "*" NationalCertificate
  NationalPlatform "1" *-- "*" QuotaPolicy
  QuotaPolicy "1" *-- "*" QuotaAllocation
  NationalPlatform "1" o-- "*" InboundEndpoint
  NationalPlatform "1" o-- "*" SyncRun
  NationalPlatform "1" o-- "*" SignatureIncident
```

Mọi quan hệ giữa các aggregate là qua mã (`platformCode`, `serviceCode`, `certCode`); `RoutingRule` tham chiếu dịch vụ bằng mã chứ không giữ đối tượng. Cấu hình của mặt phẳng điều khiển là nguồn sinh ra ảnh chụp mà cổng đọc từ `SnapshotHolder`.

### 3.2. Vòng đời

Vòng đời nền tảng (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> TESTED : kiểm tra kết nối đạt, khớp phiên bản PH-05
  TESTED --> PENDING_ACTIVATION : request-activation (đạt trong 24 giờ, có chứng thư nếu cần ký)
  PENDING_ACTIVATION --> ACTIVE : approve-activation (bốn mắt)
  PENDING_ACTIVATION --> TESTED : từ chối
  ACTIVE --> SUSPENDED : suspend (hiệu lực tại cổng trong 30 giây)
  SUSPENDED --> ACTIVE : resume
  ACTIVE --> RETIRED : retire (không còn dịch vụ ACTIVE)
  SUSPENDED --> RETIRED
```

Nền tảng bị `securityHold` (do sự cố chữ ký) từ chối lượt mới (ERR-14-117), trừ lượt trúng đệm theo SDD §4.4.

Vòng đời giao dịch chiều ra, thể hiện chín chặng của đường gọi:

```mermaid
stateDiagram-v2
  [*] --> RECEIVED
  RECEIVED --> REJECTED : mục đích hoặc tham số sai
  RECEIVED --> COMPLETED_CACHE : trúng đệm
  RECEIVED --> QUOTA_EXCEEDED : hết hạn mức
  RECEIVED --> SENT : đã ký, đã gửi
  SENT --> SUCCEEDED : phản hồi hợp lệ
  SENT --> FAILED : lỗi nghiệp vụ hoặc mạng
  SENT --> TIMEOUT : quá hạn chờ
  SENT --> SIGNATURE_FAILED : chữ ký phản hồi sai
  TIMEOUT --> UNKNOWN_RESULT : thao tác ghi, kết quả chưa rõ
  UNKNOWN_RESULT --> SUCCEEDED : đối soát
  UNKNOWN_RESULT --> FAILED : đối soát
```

`SIGNATURE_FAILED` luôn mở sự cố chữ ký; thao tác ghi quá hạn chuyển `UNKNOWN_RESULT` và không bao giờ gửi lại tự động, phải đối soát trạng thái trước (BR-14-030). Còn các máy trạng thái chứng thư (`UPLOADED → PENDING_ACTIVATION → ACTIVE → EXPIRING → EXPIRED | REVOKED | SUPERSEDED`), đặc tả, cung cấp lại, xoay thông tin xác thực, ngắt mạch, phiên đồng bộ ở SDD §8.1.

### 3.3. Value object và kiểu chuẩn

| VO | Ghi chú |
|---|---|
| `Sensitivity`, `OperationType` (`READ`, `WRITE`), `Priority` (`ESSENTIAL`, `BACKGROUND`…) | Quyết định cache, hạn mức ưu tiên (BR-14-013: từ 70% hoãn `BACKGROUND`, từ 95% chỉ `ESSENTIAL`); mức nhạy cảm theo DD-08 |
| `SigningMode`, `VerifyMode` | Khác `NONE` thì bắt buộc ký, xác minh (BR-14-001, 002) |
| `CertPurpose`, `keyRef` | Mục đích chứng thư, tham chiếu khóa ở OpenBao `transit` |
| `Period` + `limit` + `basisDocument` | Hạn mức giờ, ngày, tháng kèm văn bản căn cứ (số, ngày, trích yếu) |
| `CacheKey` | Ổn định theo chuẩn hóa JCS, có tiền tố tenant `{tenant}:nat:` (BR-14-015) |
| `transactionCode` | `{TENANT}-{yyyyMMdd}-{10 ký tự}`, ví dụ `T68-20261126-0000184320` |
| `Idempotency-Key`, `messageId` | Chống trùng thao tác ghi ra quốc gia và chống phát lại chiều vào (BR-14-028, 030) |
| `FieldHashMap`, `responseFields` | Chỉ trả trường cần thiết theo hợp đồng cung cấp lại (BR-14-009) |

Kiểu chuẩn T-* của D00-01 §5 dùng cho mã tenant, thời điểm.

## 4. Hành vi

### 4.1. Lệnh

Đường dẫn dưới `/api/national/v1` trừ khi nêu khác.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Khai báo nền tảng | API-14-002 `POST /platforms` | `NationalPlatform` | Mã duy nhất, kết nối PH-05 đúng loại | EVT-14-01 | ERR-14-002, 005 |
| Gửi duyệt bật nền tảng | API-14-008 `:request-activation` | `NationalPlatform` | Kiểm tra kết nối ≤ 24 giờ, chứng thư đúng mục đích | EVT-14-01 | ERR-14-006, 008, 037 |
| Duyệt bật nền tảng | API-14-009 `:approve-activation` | `NationalPlatform` | BR-14-022 (bốn mắt) | EVT-14-01 | ERR-14-007 |
| Tạm ngừng, tiếp tục, ngừng dùng | API-14-005 `:suspend`, 006 `:resume`, 007 `:retire` | `NationalPlatform` | Lý do; không còn dịch vụ `ACTIVE` khi retire | EVT-14-01 | ERR-14-004 |
| Khai báo, sửa dịch vụ | API-14-011 `POST /services`, API-14-013 `PATCH` | `NationalService` | BR-14-014, 024 | EVT-14-02 | ERR-14-009, 036, 038 |
| Nạp, kích hoạt đặc tả | API-14-019 `…/specs`, API-14-020 `:activate` | `NationalService` | Đặc tả bất biến, không phá vỡ trái phép | EVT-14-02 | ERR-14-010, 011, 012 |
| Đối chiếu danh mục với NDXP | API-14-014 `POST /service-reconciliations`, áp dụng API-14-016 `:apply` | `NationalService` | BR-14-024 (nhãn) | EVT-14-02 | ERR-14-012, 026, 131 |
| Khai báo, công bố cung cấp lại | API-14-022 `PUT …/exposure`, API-14-023 `:publish` | `NationalService` | BR-14-009 | EVT-14-14 | ERR-14-025, 027 |
| Tạo, duyệt luật định tuyến | API-14-025 `POST /routing-rules`, API-14-027 `:approve` | `RoutingRule` | BR-14-022, 023 | EVT-14-03 | ERR-14-007, 013, 014, 015 |
| Nạp, kích hoạt, thu hồi chứng thư | API-14-030, API-14-032 `:request-activation`, API-14-033 `:approve-activation`, API-14-034 `:revoke` | `NationalCertificate` | BR-14-004, 017, 018 | EVT-14-04, EVT-14-05 | ERR-14-019, 020, 021, 007 |
| Xử lý sự cố chữ ký | API-14-038 `:transition` | `NationalCertificate` | BR-14-003 (giải trừ khi không còn `OPEN`) | EVT-14-06 | ERR-14-003, 004 |
| Xoay thông tin xác thực | API-14-039 `…/credentials:rotate` | `NationalPlatform` | BR-14-005 | EVT-14-01 | ERR-14-034, 035 |
| Khai báo hạn mức, phân bổ | API-14-042 `POST /quotas`, API-14-045 `PUT /quota-allocations/{systemCode}` | `NationalPlatform` | BR-14-011 | EVT-14-08 | ERR-14-016, 017, 018 |
| Vô hiệu đệm | API-14-047 `POST /cache:invalidate` | `NationalService` | Phạm vi theo tenant | EVT-14-09 | ERR-14-003 |
| Đăng ký, bật điểm cuối chiều vào | API-14-049, API-14-052 `PUT …/allowed-senders`, API-14-090 `:confirm` | `NationalPlatform` | BR-14-027 | EVT-14-13 | ERR-14-023, 024, 039 |
| Chạy đồng bộ danh mục lên Bộ | API-14-054 `POST /sync/catalog-runs`, thử lại API-14-057 | `NationalPlatform` | BR-14-035 | EVT-14-12 | ERR-14-026, 028 |
| Ép ngắt mạch | API-14-086 `…/breaker:set` | `NationalPlatform` | Cờ ép thắng trạng thái tự động | EVT-14-10 | ERR-14-004 |
| Gọi dịch vụ quốc gia | API-14-075 `POST /internal/national/v1/invocations` | Giao dịch chiều ra | Chín chặng, BR-14-008, 012, 014 | EVT-14-11 | ERR-14-104, 106, 109 |
| Gửi bất đồng bộ | API-14-076 `POST /internal/…/async-invocations` | Giao dịch chiều ra | BR-14-030 | EVT-14-11 | ERR-14-116, 118, 133 |
| Tiếp nhận chiều vào | API-14-084 `POST /inbound/v1/{endpointCode}/{serviceCode}`, API-14-085 `…/notifications` | `InboundEndpoint` | BR-14-027, 028 | EVT-14-17 | ERR-14-119, 120, 122 |

Danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

### 4.2. Truy vấn và mô hình đọc

- `SnapshotHolder` ở cổng giữ ảnh chụp cấu hình (nền tảng, dịch vụ, luật, hạn mức) nạp nóng; xác minh JWT bằng JWKS đệm, không gọi mạng trên đường đi.
- Đệm phản hồi theo tenant ở Valkey, kiểm mục đích trước khi đọc đệm để đệm không thành đường vòng (BR-14-015).
- Sổ giao dịch `national_transaction` và `usage_hourly` do `LedgerConsumer` và `UsageAggregator` dựng từ EVT-14-11; nội dung bản tin chỉ lưu mã hóa theo khóa tenant, mặc định 30 ngày (BR-14-021), xem đầy đủ cần lý do và xác thực lại (API-14-063, ERR-14-030).
- Trạng thái sức khỏe `health_state` từ EVT-14-15 của `worker`, tổng quan (FR-14-048).
- Danh mục dùng chung quốc gia cho PH-07: PH-14 chỉ chuyển tiếp, không lưu (BR-14-036).

### 4.3. Sự kiện miền

Sự kiện của mặt phẳng điều khiển đi qua outbox; của cổng đi qua `LedgerSpool` (đệm đĩa rồi phát Kafka, không mất khi Kafka ngừng).

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-14-01 | `{tenant}.national.platform.changed.v1` | Nền tảng đổi cấu hình, trạng thái | `platformCode` | `dh-runtime`, PH-13, PH-16 |
| EVT-14-02 | `{tenant}.national.service.changed.v1` | Dịch vụ, đặc tả đổi | `serviceCode` | `dh-runtime`, PH-02, PH-13 |
| EVT-14-03 | `{tenant}.national.routing.changed.v1` | Luật định tuyến đổi | `ruleId` | `dh-runtime` |
| EVT-14-04 | `{tenant}.national.certificate.changed.v1` | Chứng thư đổi trạng thái | `certCode` | `dh-runtime`, PH-13 |
| EVT-14-05 | `{tenant}.national.certificate.expiring.v1` | Chứng thư còn ≤ 60 ngày | `certCode` | PH-13, thông báo ở PH-12 |
| EVT-14-06 | `{tenant}.national.signature.incident-opened.v1` | Mở sự cố chữ ký | `incidentId` | PH-13 (SIEM), SO |
| EVT-14-07 | `{tenant}.national.quota.threshold-reached.v1` | Đạt ngưỡng hạn mức | `quotaId` | PH-13, TA, TO |
| EVT-14-08 | `{tenant}.national.quota.changed.v1` | Hạn mức, phân bổ đổi | `quotaId` | `dh-runtime`, PH-13 |
| EVT-14-09 | `{tenant}.national.cache.invalidated.v1` | Vô hiệu đệm | `serviceCode` | PH-13 |
| EVT-14-10 | `{tenant}.national.breaker.changed.v1` | Ngắt mạch đổi trạng thái | `platformCode` | PH-13, PH-04 |
| EVT-14-11 | `{tenant}.national.transaction.recorded.v1` | Mỗi lượt gọi kết thúc | `transactionCode` | PH-13, `dh-integration` |
| EVT-14-12 | `{tenant}.national.sync.run-finished.v1` | Phiên đồng bộ xong | `runId` | PH-02, PH-06, PH-07, PH-13 |
| EVT-14-13 | `{tenant}.national.inbound.changed.v1` | Điểm cuối chiều vào đổi | `endpointCode` | PH-03 (nạp tuyến), PH-13 |
| EVT-14-14 | `{tenant}.national.exposure.changed.v1` | Cung cấp lại đổi | `serviceCode` | PH-02, PH-03 |
| EVT-14-15 | `{tenant}.national.health.changed.v1` | Sức khỏe nền tảng đổi | `platformCode` | PH-04, PH-13 |
| EVT-14-16 | `{tenant}.national.anomaly.detected.v1` | Phát hiện bất thường khai thác | `alertId` | PH-13 (SIEM), SO |
| EVT-14-17 | `{tenant}.national.notification.received.v1` | Nhận thông báo từ quốc gia | `notificationId` | PH-07, `dh-runtime` |

Ba topic nội bộ chưa có mã EVT: `{tenant}.national.worker.command.v1`, `{tenant}.national.worker.result.v1`, `{tenant}.national.quota.usage.v1`.

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-14-11 (chính PH-14) | `LedgerConsumer` ghi `national_transaction`, `UsageAggregator` cộng `usage_hourly` | Bỏ bản ghi hạng thấp hơn bản đã lưu cùng `transactionCode`; chống trùng `ce_id` |
| EVT-14-10 (ngắt mạch mở) | PH-04 chuyển luồng sang đường dự phòng hoặc hoãn | Chỉ chuyển hướng thao tác đọc (BR-14-023) |
| Sự kiện đã công bố của PH-02 (API cung cấp lại) | `ServiceExposure` từ `PENDING_PUBLISH` sang `ACTIVE` | Chỉ nhận từ PH-02 |
| Kết quả `worker` (`worker.result`) | Cập nhật `health_state`, `sync_run`, kiểm tra kết nối | Lệnh `worker_command` quá hạn bị dọn sau 30 giây |
| Thông báo thay đổi từ quốc gia (API-14-085) | Phát EVT-14-17, kích hoạt đối chiếu dịch vụ | Xác minh trước, xử lý sau (BR-14-028) |
| Chữ ký phản hồi sai | Mở `SignatureIncident`, đặt `securityHold`, phát EVT-14-06 | Báo SO, không dùng dữ liệu (BR-14-003) |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| NDXP, NDOP, hệ thống đăng ký của Bộ (ngoài Datahub) | Thượng nguồn | **Anticorruption Layer** (PH-14 là lớp chống ăn mòn; SPI `NationalAdapter` cô lập) | Bộ điều hợp theo nhóm dịch vụ, chuyển đổi bản tin, ký số | Chuyển đổi chỉ về kỹ thuật (BR-14-037); ngữ nghĩa và chuyển mã danh mục thuộc PH-07 |
| [PH-05 Bộ điều hợp](PH05-bo-dieu-hop.md) | Thượng nguồn | Customer–Supplier | `AdapterReferenceApi.verify`, thư viện `vn.datahub.runtime.secret` | Địa chỉ, thông tin xác thực nền tảng ở kết nối PH-05 |
| [PH-04 Tích hợp](PH04-tich-hop.md) | Hạ nguồn | Open Host Service | Kamelet `dh-national-invoke`, API-14-075, API-14-089 | Luồng PH-04 là bên gọi chính; chiều vào chuyển cho luồng PH-04 (FR-14-041) |
| [PH-02 Danh mục dịch vụ](PH02-danh-muc-dich-vu.md) | Hai chiều | Customer–Supplier | `NationalCatalogPort`, EVT-14-02, EVT-14-14 | Đồng bộ danh mục lên Bộ, cung cấp lại |
| [PH-07 Danh mục](PH07-danh-muc.md) | Hạ nguồn | Customer–Supplier | API-14-079…083 (API-14-082 đề xuất bổ sung danh mục), `CatalogLookupApi` | PH-07 là bên duy nhất gọi cổng tiếp hợp danh mục (BR-14-036) |
| [PH-09 Quyền riêng tư](PH09-quyen-rieng-tu.md) | Thượng nguồn | Conformist | `purpose:decide`, `classification:check` (`OUT_OF_PROVINCE`), 200 ms, đóng an toàn | Từ chối an toàn ERR-14-132 |
| [PH-12 Định danh và phân quyền](PH12-dinh-danh-phan-quyen.md) | Thượng nguồn | Conformist | JWKS, bó OPA `national/*` | Xác thực token, kiểm tra mục đích |
| [PH-13 Giám sát và kiểm toán](PH13-giam-sat-kiem-toan.md) | Hạ nguồn | Published Language | Chỉ số `national_*`, EVT-14-* | SIEM nhận sự cố chữ ký |
| [PH-03 Cổng API](PH03-cong-api.md) | Hạ nguồn | Open Host Service | EVT-14-13, API-14-075 | Tuyến chiều vào và API cung cấp lại |
| [PH-06 Dữ liệu chủ](PH06-du-lieu-chu.md) | Thượng nguồn | Customer–Supplier | REST nội bộ (Đợt 3) | Cầu nối dữ liệu chủ hai chiều (FR-14-044) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-national.yaml`](../../../datahub-docs/03-thiet-ke/api/ph14/openapi-national.yaml), quản trị `/api/national/v1`, nội bộ `/internal/national/v1`, chiều vào `/inbound/v1/...`.
- AsyncAPI: [`asyncapi-national.yaml`](../../../datahub-docs/03-thiet-ke/api/ph14/asyncapi-national.yaml), 17 sự kiện công bố, lược đồ Avro BACKWARD qua Apicurio.
- ERR: dải `ERR-14-001…039` cho API quản trị; `ERR-14-101…133` cho đường gọi, ký, chiều vào. Lỗi trả RFC 9457 với `type = https://datahub.gov.vn/errors/ERR-14-104`; `detail` không chứa nội dung kỹ thuật của trung ương hay dữ liệu cá nhân.
- Quy tắc riêng: thao tác ghi ra quốc gia bắt buộc `Idempotency-Key`, không đệm, không thử lại tự động khi kết quả chưa rõ (BR-14-030). Hết hạn mức trả `429` kèm `resetAt` và thông tin đệm khả dụng (ERR-14-104). Nền tảng hoặc dịch vụ tạm ngừng từ chối lượt mới trong 30 giây (BR-14-032). Địa chỉ, mã dịch vụ, cách xác thực là cấu hình theo tenant, không ghi cứng (BR-14-025). Duyệt bốn mắt bằng `approval_request` (API-14-094).
- Mã lỗi ERR-14-004 gộp cả 409 và 412 (`If-Match` lệch); xem §9.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Kết nối quốc gia (mức aggregate)

  @BR-14-022 @FR-14-003
  Kịch bản: Người đề nghị không tự duyệt bật nền tảng
    Biết nền tảng `NDXP-T90` ở `PENDING_ACTIVATION` do `ie.t90.01` đề nghị
    Khi `ie.t90.01` gọi `:approve-activation`
    Thì trả 403 ERR-14-007 và nền tảng vẫn `PENDING_ACTIVATION`

  @BR-14-001 @BR-14-004 @FR-14-026
  Kịch bản: Không ký được thì không gửi
    Biết dịch vụ `LLTP-TRA-CUU` có `signingMode` khác `NONE` và OpenBao `transit` ngừng
    Khi HTTT `HTTT-T90-02` gọi API-14-075
    Thì trả 503 ERR-14-112 và giao dịch không sang `SENT`

  @BR-14-003 @BR-14-002 @FR-14-027
  Kịch bản: Chữ ký phản hồi sai là sự cố an ninh
    Biết phản hồi của NDXP giả lập có chữ ký bị sửa
    Khi cổng xác minh ở chặng 7
    Thì giao dịch thành `SIGNATURE_FAILED`, mở `SignatureIncident`, phát EVT-14-06
    Và nền tảng ở `securityHold` cho tới khi SO giải trừ

  @BR-14-014 @FR-14-035
  Kịch bản: Không đệm dịch vụ Nhạy cảm
    Biết dịch vụ có `sensitivity = SENSITIVE`
    Khi bật `cacheable`
    Thì trả 422 ERR-14-038

  @BR-14-012 @BR-14-013 @FR-14-033
  Kịch bản: Hết hạn mức thì không gọi ra quốc gia
    Biết hạn mức ngày của `NDXP-T90` đã dùng hết
    Khi gọi dịch vụ `BACKGROUND`
    Thì trả 429 ERR-14-104 kèm `resetAt` và không có lượt gửi ra egress

  @BR-14-030 @FR-14-038
  Kịch bản: Thao tác ghi quá hạn không gửi lại tự động
    Biết thao tác ghi có `Idempotency-Key` và nền tảng không phản hồi
    Khi quá hạn chờ
    Thì giao dịch thành `UNKNOWN_RESULT` và không có lượt gửi lại
```

### 7.2. Kiểm thử hợp đồng

NDXP và các hệ quốc gia được **giả lập**, không gọi thật trong CI. D05-01 chốt Microcks hoặc WireMock cho NDXP, PayGov, hệ cũ; SDD PH-14 §12 dùng WireMock (REST và SOAP, có ký, có ngắt mạch, có trễ).

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-14 → NDXP, NDOP (giả lập) | Microcks hoặc WireMock theo hợp đồng và đặc tả `ServiceSpec` có phiên bản | Gọi đúng nhóm dịch vụ, ký và xác minh khớp vectơ (`xmlsec1`, `openssl`) |
| Đối tác giả → chiều vào PH-14 | Testcontainers + APISIX thật | mTLS sai, nguồn không đăng ký, bản tin lặp đều bị từ chối đúng ERR-14-119…122 |
| PH-04 → PH-14 (API-14-075, Kamelet `dh-national-invoke`) | Pact HTTP (cặp rủi ro cao) | Tham số, mã lỗi ánh xạ ổn định |
| PH-14 → PH-04, PH-13, PH-02 (EVT-14-*) | Apicurio BACKWARD + Spectral, oasdiff (CI-5) | Chỉ thêm trường tùy chọn |
| PH-14 → PH-09 (`purpose:decide`) | Pact HTTP, ngân sách 200 ms | Đóng an toàn khi PH-09 chậm |
| Điều khiển ↔ dữ liệu (ảnh chụp cấu hình) | Lược đồ JSON dùng chung, kiểm CI-5 | Hai mặt phẳng không import lẫn nhau |

### 7.3. Kịch bản sẵn có

[`test-case/ph14/gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph14/gherkin/) có 39 tệp. Tiêu biểu: TS-14-01 nền tảng quốc gia, TS-14-06 đối chiếu danh mục dịch vụ với NDXP, TS-14-10 mục đích khai thác và ủy quyền theo mục đích, TS-14-14 hồ sơ cấp mã ĐVQHNS, đăng ký doanh nghiệp, văn bản quy phạm, TS-14-20 sự cố chữ ký như sự cố an ninh, TS-14-25 thông báo thay đổi từ quốc gia, TS-14-30 tham số theo tenant.

## 8. Bắt đầu phát triển

Mặt phẳng điều khiển, `vn.datahub.integration.national` (SDD §3.1): `api`, `web`, `events`, và `internal/{platform, service, exposure, routing, cert, quota, inbound, sync, ledger, health, anomaly, migration, runtimeconfig, approval, settings}`. Mặt phẳng dữ liệu, `vn.datahub.runtime.national`: `config`, `pipeline` (chín lớp `*Stage`), `purpose` (`PurposeGuard`), cùng các gói đệm, hạn mức, ngắt mạch, ký số.

- Luật: `national` chỉ import `adapter.api` và `flow.api`; mặt phẳng dữ liệu không import gói của `dh-integration`; chỉ hồ sơ `national-gateway` ra được egress (BR-14-006). Hồ sơ là ảnh Quarkus chế độ JVM (Q14-20).
- ADR: ADR-002, ADR-061 (Camel Quarkus), ADR-038 (chiến lược kiểm thử), ADR-012 (OpenBao); ADR của mô hình bộ điều hợp theo SDD §1.2.
- Task đầu: `TK-SPEC-14-001`, `TK-SPEC-14-002`, `TK-DB-14-001` đến `TK-DB-14-004`, `TK-BE-14-000` (khung module), `TK-SEC-14-001` (Rego `PERM-14-*`), `TK-BE-14-001` đến `TK-BE-14-003` (nền tảng), `TK-BE-14-010` (điểm gọi chung), `TK-BE-14-011` (mục đích), `TK-BE-14-026`, `TK-BE-14-027` (ký, xác minh), `TK-INT-14-001` (tích hợp PH-05).
- Cổng CI: CI-5 (hợp đồng), ArchUnit AR-14-01…09; hồi quy mạng chứng minh luồng PH-04 và `probe-jvm` của PH-05 không ra được đích quốc gia.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: bảng aggregate tách `RoutingRule`, giao dịch chiều ra, `AnomalyAlert`, `ParallelRun` thành các nhóm riêng theo CSDL; SDD §4.1 chỉ gọi ba aggregate gốc.
- Giả định wiki: FR-14-050 trở đi cho phát hiện bất thường khai thác suy từ tiêu đề mục 4.18 SDD; cần xác nhận số FR chính xác trong FRS.
- Lệch công cụ giả lập: yêu cầu của wiki nêu Microcks, SDD PH-14 §12 ghi WireMock, D05-01 ghi Microcks hoặc WireMock. Theo D05-01.
- Lệch mã lỗi If-Match: ERR-14-004 gộp 409 và 412; PH-12 dùng ERR-12-044 (412), PH-13 ERR-13-007 (412), quy ước D00-04 §4 có `ERR-00-412`.
- Ba topic nội bộ `worker.command`, `worker.result`, `quota.usage` chưa có mã EVT (D03-04-PH14 §4).
- Tên NGSP còn trong tài liệu hệ cũ; dùng NDXP (D00-01 §2).
- Câu hỏi mở theo dõi: Q14-01…04 (đặc tả NDXP, NDOP chưa có hoặc đổi, rủi ro Cao), Q14-20 (chế độ chạy hồ sơ), Q14-26, Q14-27 (ERR-14-133).
