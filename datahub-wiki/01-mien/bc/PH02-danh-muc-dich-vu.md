---
trang: bc/PH02
ten: Danh mục dịch vụ
phan_he: PH-02
ngu_canh: ServiceCatalog
nguon: D02-03-PH02 (BR, FR, EN, EVT, ERR), D03-02-PH02 (SDD §2.3, §4.1, §4.9, §4.10, §8.1, §12), D03-03-PH02 (CSDL), D03-04-PH02, openapi-catalog.yaml, asyncapi-catalog.yaml, D04-03-01
cap_nhat: 2026-12-01
---

# PH-02 · Danh mục dịch vụ (bounded context `ServiceCatalog`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH02-frs-danh-muc-dich-vu.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH02-sdd-danh-muc-dich-vu.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH02-csdl-danh-muc-dich-vu.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH02-api-danh-muc-dich-vu.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph02/openapi-catalog.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph02/asyncapi-catalog.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-02 giữ hợp đồng giữa bên cung cấp và bên khai thác dữ liệu. Mỗi dịch vụ chia sẻ là một API có đặc tả OpenAPI 3.1, đi qua kiểm tra hai lớp, duyệt bốn mắt rồi mới ra cổng; HTTT khác tìm, đăng ký và được cấp phạm vi gọi. Phiên bản API, không phải API, là đơn vị vòng đời. PH-02 chỉ đưa dữ liệu công bố cho PH-03, không nằm trên đường xử lý lượt gọi.

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 1.0 Kết nối và API |
| Đơn vị triển khai (DU) | `dh-connect` |
| Module Modulith, package | `catalog`, `vn.datahub.connect.catalog` |
| Schema | `ph02_catalog` trên `pg-core` (45 bảng, RLS theo `tenant_id`) |
| Nhóm REST | `/api/catalog/v1` |
| Miền topic | `{tenant}.catalog.*` (EVT-02-01…16) |
| Đợt | MVP 58 FR; Đợt 2 bốn FR (gồm FR-02-060 đối soát gateway) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| API | `Api` (EN-02-01), `apiCode` | Một dịch vụ chia sẻ dữ liệu do một HTTT cung cấp; chỉ giữ nhận diện và phân loại | Phiên bản API; route của APISIX (PH-03) |
| Phiên bản API | `ApiVersion` (EN-02-02), `versionNo`, `major` | Một lần phát hành `MAJOR.MINOR.PATCH`; có đặc tả, backend, gói, SLA, trạng thái riêng | Phiên bản luồng của PH-04 |
| Đặc tả | `ApiSpec` (EN-02-03) | OpenAPI 3.1 lưu bất biến theo băm SHA-256 | Hợp đồng wiki ở `03-hop-dong` |
| Kết quả kiểm tra | `Finding` (EN-02-04) | Lớp 1 `STANDARD`, lớp 2 `CONVENTION`, `SECRET` | Lint Spectral của CI |
| Backend | `Backend` (EN-02-05), `kind` = `SYSTEM` hoặc `FLOW` | Đích thật sau gateway: HTTT cung cấp hoặc luồng PH-04 | Kết nối bộ điều hợp PH-05 |
| Gói sử dụng | `Plan` (EN-02-06), `authType`, `autoApprove` | Điều kiện gọi một phiên bản: xác thực, hạn mức, đường dẫn | Gói thanh toán của PH-19 |
| Đăng ký sử dụng | `Subscription` (EN-02-07), `grantStatus` | HTTT xin dùng một gói và được duyệt | Đăng ký chủ đề của PH-10 |
| Phạm vi gọi | `api:{apiCode}:{planCode}` | Sinh tự động từ đăng ký `ACTIVE`, không có đường cấp tay (BR-02-025) | Trần phạm vi của PH-01 (`ScopeCeiling`) |
| Context-path | `context_path_reservation` | `/{nhóm}/{apiCode}/v{major}`, bất biến sau `PUBLISHED` (BR-02-022) | Đường dẫn thao tác trong đặc tả |
| Mức hiển thị | `visibility` (`PUBLIC`, `NATIONAL`, nội bộ) | Ai thấy API trong danh mục và cổng nhà phát triển | Mức phân loại dữ liệu `dataClass` |
| Cam kết SLA, kỳ SLA | `SlaCommitment`, `SlaPeriod` (EN-02-08) | Cam kết và kết quả đối chiếu theo kỳ | SLO nội bộ của PH-13 |
| Yêu cầu duyệt | `ReviewRequest` (EN-02-09) | Bốn mắt cho công bố, gói, ngừng dùng, đăng ký | Quy trình Flowable PH-11 |
| Bản ghi đồng bộ quốc gia | `NationalSyncRecord` (EN-02-10) | Hàng đợi bền gửi danh mục lên Nền tảng quốc gia qua PH-14 | Đồng bộ danh mục dữ liệu PH-07 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chia bảy gốc tập hợp; phiên bản là gốc của vòng đời.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán |
|---|---|---|---|
| `Api` | `Category`, thẻ (EN-02-12) | Mã API bất biến, không dùng lại (BR-02-021); không bí mật nhà nước (BR-02-007); `SV` chỉ sửa API của tổ chức mình (BR-02-032); mức hiển thị phù hợp phân loại (BR-02-037) | `version`, `If-Match`; đổi phân loại kích hoạt kiểm tra lại mọi gói |
| `ApiVersion` | `ApiSpec`, `Finding`, `Backend`, `SlaCommitment` | Cần ≥ 1 backend `ACTIVE` tổng trọng số > 0 và ≥ 1 gói trước khi gửi duyệt (BR-02-024); đặc tả bất biến từ `PENDING`, giữ vĩnh viễn (BR-02-014); thay đổi phá vỡ thì tăng số chính (BR-02-003); đặc tả không chứa bí mật (BR-02-015) | `version`; `SELECT … FOR UPDATE` khi đổi trạng thái |
| `Plan` | điều kiện, hạn mức, đường dẫn cho phép | Kiểu xác thực tối thiểu theo phân loại (BR-02-016); gói `PUBLISHED` chỉ sửa theo hướng tương thích (BR-02-017); chỉ đóng khi hết đăng ký hiệu lực (BR-02-019) | `version`; đếm đăng ký dưới khóa của phiên bản |
| `Subscription` | `GrantJob` | Một đăng ký hiệu lực mỗi (HTTT, phiên bản) (BR-02-027); chỉ HTTT `ACTIVE` (BR-02-011); không vượt trần PH-01 (BR-02-041); có mục đích, khối lượng (BR-02-012) | `version`; chỉ mục duy nhất từng phần `WHERE status IN ('PENDING','ACTIVE','SUSPENDED')` |
| `ReviewRequest` | `review_decision` | Bốn mắt theo định danh người dùng (BR-02-008); API `SENSITIVE` cần thêm TA khác CA | `version`; một yêu cầu `OPEN` mỗi đối tượng |
| `NationalSyncRecord` | lần gửi, phản hồi | `NATIONAL` và `PUBLIC` phải đồng bộ lên quốc gia, quá hạn thì cảnh báo (BR-02-009) | Khóa duy nhất từng phần `(version_id, payload_hash)` khi chưa kết thúc |
| `ChangeNotice` (EN-02-11) | danh sách bên nhận, kênh | Thông báo bắt buộc gửi mọi bên liên quan (BR-02-029) | `version`; phát bất đồng bộ |

Chỉ thêm: `ApiOwnerTransfer` (chuyển chủ quản, chỉ ghi thêm), `CodeRegistry` (bảng `code_registry` khóa duy nhất bảo đảm BR-02-021), `RuleSet` (EN-02-13, luật kiểm tra theo tenant).

```mermaid
classDiagram
  class Api
  class ApiVersion
  class ApiSpec
  class Backend
  class Plan
  class Subscription
  class SlaCommitment
  class ReviewRequest
  class NationalSyncRecord
  Api "1" o-- "1..*" ApiVersion
  ApiVersion "1" *-- "1" ApiSpec
  ApiVersion "1" *-- "1..*" Backend
  ApiVersion "1" *-- "0..*" SlaCommitment
  ApiVersion "1" o-- "1..*" Plan
  Plan "1" o-- "0..*" Subscription
  ApiVersion "1" o-- "0..*" ReviewRequest
  ApiVersion "1" o-- "0..*" NationalSyncRecord
```

Đường liền là phần phụ thuộc chặt vào phiên bản (đặc tả, backend, SLA); đường kim cương rỗng là đối tượng có máy trạng thái riêng. `Api` tham chiếu HTTT cung cấp bằng `systemCode` của PH-01, không bằng đối tượng.

### 3.2. Vòng đời

Vòng đời `ApiVersion` (SDD §8.1; FRS §4.3). Duyệt cuối không đưa thẳng sang `PUBLISHED` mà qua trạng thái trung gian `activating` chờ APISIX xác nhận.

```mermaid
stateDiagram-v2
  [*] --> DRAFT : register, create version
  DRAFT --> PENDING : submit
  PENDING --> DRAFT : withdraw, reject
  PENDING --> PUBLISHED : approve rồi cổng xác nhận
  PUBLISHED --> SUSPENDED : suspend
  SUSPENDED --> PUBLISHED : resume
  PUBLISHED --> DEPRECATED : deprecate
  SUSPENDED --> DEPRECATED : deprecate
  DEPRECATED --> RETIRED : retire
  DRAFT --> RETIRED : discard
  PUBLISHED --> RETIRED : supersede cùng số chính
  RETIRED --> [*]
```

`approve` giữ `PENDING` kèm `activating`, chỉ sang `PUBLISHED` khi `ack.sourceVersion` đạt mục tiêu (SDD §4.10). `RETIRED` không tự xảy ra khi còn đăng ký `PENDING`, `ACTIVE`, `SUSPENDED` (BR-02-006). Cạnh `PUBLISHED → RETIRED` do thay thế cùng số chính cần tương thích ngược (BR-02-035).

Vòng đời `Subscription` (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> PENDING : submit chờ duyệt
  [*] --> ACTIVE : submit tự duyệt
  PENDING --> ACTIVE : approve
  PENDING --> REJECTED : reject
  PENDING --> CANCELLED : cancel
  ACTIVE --> SUSPENDED : suspend
  SUSPENDED --> ACTIVE : resume
  ACTIVE --> REVOKED : revoke
  SUSPENDED --> REVOKED : revoke
  ACTIVE --> CANCELLED : cancel
  ACTIVE --> EXPIRED : quá hạn rà soát
```

Tự duyệt chỉ khi gói bật `autoApprove` và `dataClass` không vượt `02.subscription.auto-approve.max-class` (BR-02-026). `grantStatus` (`AWAITING_CREDENTIAL`, `GRANTED`, `FAILED`) là chiều phụ, do saga `GrantJob` điều khiển, không nằm trong `status`.

Vòng đời `Plan`: `STAGING` → `PUBLISHED` → `DEPRECATED` → `CLOSED`, và `STAGING` → `CLOSED` khi hủy (SDD §8.1; BR-02-018, 019).

### 3.3. Value object và kiểu chuẩn

| VO | Ý nghĩa | Ghi chú |
|---|---|---|
| `ApiCode`, `PlanCode`, `VersionNo` | Mã bất biến, không dùng lại | `T-SLUG` cho mã dùng trong đường dẫn |
| `ContextPath` | `/{nhóm}/{apiCode}/v{major}` | Giữ chỗ 12 tháng sau `RETIRED` (BR-02-022) |
| `AuthType` | `KEYLESS`, `API_KEY`, `OAUTH2_PKJWT`, `OAUTH2_MTLS` | Thứ hạng `auth_rank` so với `data_class_rank` (BR-02-016) |
| `DataClass`, `Visibility` | Phân loại dữ liệu, mức hiển thị | `CHECK` hai chiều (BR-02-037) |
| `Scope` | `api:{apiCode}:{planCode}[:{operationId}]` | Tối đa 50 phạm vi mỗi đăng ký (Q02-24) |
| `SpecDigest` | SHA-256 của đặc tả | Băm lệch thì ERR-02-015 khi công bố |
| `Reason` | Lý do bắt buộc mọi chuyển trạng thái | BR-02-028, ERR-02-041 |

Kiểu chuẩn D00-01 §5: `T-ID`, `T-CODE`, `T-SLUG`, `T-NAME`, `T-TEXT`, `T-TS`, `T-ENUM`, `T-JSON`, `T-TENANT`, `T-URI`, `T-DUE`.

## 4. Hành vi

### 4.1. Lệnh

Danh mục đầy đủ: [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Đăng ký API mới | `POST /apis` (API-02-014) | `Api`, `ApiVersion` | HTTT `ACTIVE`, mã chưa dùng, không bí mật nhà nước (BR-02-007, 021) | EVT-02-01 | ERR-02-002, 004, 016 |
| Nạp đặc tả | `POST /spec-uploads` (API-02-015) | `ApiSpec` | Chặn SSRF, kích thước, quét bí mật (BR-02-015) | (không) | ERR-02-005, 008, 009, 010 |
| Khai báo backend | `POST …/versions/{versionNo}/backends` (API-02-027) | `ApiVersion` | Đích trong danh sách cho phép, TLS ≥ 1.2 (BR-02-023) | EVT-02-02 | ERR-02-020 |
| Tạo gói | `POST …/plans` (API-02-034) | `Plan` | Kiểu xác thực theo phân loại (BR-02-016) | EVT-02-08 | ERR-02-022, 023 |
| Gửi duyệt phiên bản | `POST …/versions/{versionNo}:submit` (API-02-042) | `ApiVersion`, `ReviewRequest` | `SubmissionGate` đạt (BR-02-024) | EVT-02-04 | ERR-02-012, 021 |
| Duyệt, từ chối | `POST /review-requests/{id}:approve` (API-02-045), `:reject` (API-02-046) | `ReviewRequest`, `ApiVersion` | Bốn mắt, băm đặc tả khớp (BR-02-008) | EVT-02-05 khi cổng xác nhận | ERR-02-013, 015, 033 |
| Công bố ra gateway | `POST …:publish` (API-02-047) | `ApiVersion`, `PublishJob` | Chờ xác nhận rồi ghi (SDD §4.10) | EVT-02-05, 06 | ERR-02-019, 033 |
| Tạm ngừng, tiếp tục | `:suspend` (API-02-048), `:resume` (API-02-049) | `ApiVersion` | `PERM-02-operate`, lý do, tối đa `02.suspend.max-days` (BR-02-034) | EVT-02-06 | ERR-02-011, 041 |
| Ngừng khuyến nghị | `:propose-deprecate` (API-02-050) | `ApiVersion` | Có kế nhiệm `PUBLISHED`, hạn ≥ `02.deprecation.min-days` (BR-02-004, 005) | EVT-02-06, 12 | ERR-02-031, 032 |
| Ngừng hẳn | `:propose-retire` (API-02-051) | `ApiVersion` | Không còn đăng ký hiệu lực (BR-02-006) | EVT-02-06 | ERR-02-030 |
| Xóa API | `DELETE /apis/{apiCode}` (API-02-052) | `Api` | Mọi phiên bản `DRAFT` hoặc `RETIRED` (BR-02-020) | EVT-02-03 | ERR-02-030 |
| Đặt mức hiển thị | `PUT /apis/{apiCode}/visibility` (API-02-053) | `Api` | Nâng `NATIONAL`, `PUBLIC` cần CA (BR-02-037) | EVT-02-02 | ERR-02-043 |
| Gửi đăng ký sử dụng | `POST /subscriptions` (API-02-058) | `Subscription` | Phiên bản, gói `PUBLISHED`; HTTT `ACTIVE`; trần PH-01 (BR-02-011, 041) | EVT-02-09 hoặc EVT-02-10 | ERR-02-025…029 |
| Thu hồi, tạm ngừng đăng ký | `:revoke` (API-02-063), `:suspend` (API-02-061) | `Subscription` | `PERM-02-approve-subscription` hoặc sự kiện PH-01 | EVT-02-11 | ERR-02-011 |
| Đồng bộ quốc gia ngay | `POST /national-sync/runs` (API-02-069) | `NationalSyncRecord` | API đủ điều kiện (BR-02-009) | EVT-02-14 | ERR-02-044 |
| Xác nhận nạp cấu hình | `POST /internal/gateway/apply-acks` (API-02-082) | `PublishJob` | Danh tính dịch vụ PH-03 hợp lệ | EVT-02-05, 08 | ERR-02-014 |

### 4.2. Truy vấn và mô hình đọc

Danh mục tra cứu và tìm kiếm toàn văn mặc định bằng PostgreSQL (`api_search_doc`; OpenSearch tùy chọn, SDD đề xuất ADR). `VisibilityFilter` thêm điều kiện vào mọi truy vấn: phiên bản `DRAFT`, `PENDING` chỉ chủ quản, TA, CA, PA thấy (BR-02-039). Mô hình đọc cho máy: `PublishedConfigAssembler` dựng cấu hình công bố (đọc `REPEATABLE READ`, `ETag` = `sourceVersion`, `304` khi chưa đổi, `changesSince(sourceVersion)` và `config_change_log` giữ 30 ngày) phục vụ PH-03, PH-04, PH-15 qua API-02-080 trở đi (FR-02-059). PH-02 giữ bản sao HTTT từ EVT-01-03 và trần phạm vi từ EVT-01-11 để kiểm đăng ký không vượt trần (BR-02-041) mà không đọc chéo CSDL; dịch vụ sự kiện (topic) PH-10 chỉ hiển thị, mọi thao tác ở PH-10 (BR-02-038).

### 4.3. Sự kiện miền

Khóa phân vùng giả định là mã API hoặc mã phiên bản; AsyncAPI là nguồn chính xác.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-02-01 | `{tenant}.catalog.api.registered.v1` | API được đăng ký | `apiCode` | PH-13, PH-15 |
| EVT-02-02 | `{tenant}.catalog.api.updated.v1` | Đổi thông tin, phân loại, hiển thị, chủ quản, backend, SLA | `apiCode` | PH-03, PH-15, PH-13 |
| EVT-02-04 | `{tenant}.catalog.version.submitted.v1` | Phiên bản gửi duyệt | `apiCode` | PH-18, PH-13 |
| EVT-02-05 | `{tenant}.catalog.version.published.v1` | Phiên bản sang `PUBLISHED` | `apiCode` | PH-03, PH-15, PH-13, PH-16 |
| EVT-02-06 | `{tenant}.catalog.version.state-changed.v1` | Tạm ngừng, tiếp tục, ngừng khuyến nghị, ngừng hẳn | `apiCode` | PH-03, PH-15, PH-13, PH-18 |
| EVT-02-08 | `{tenant}.catalog.plan.state-changed.v1` | Gói đổi trạng thái | `apiCode` | PH-03, PH-15 |
| EVT-02-09 | `{tenant}.catalog.subscription.requested.v1` | Đăng ký chờ duyệt | `subscriptionId` | PH-18 |
| EVT-02-10 | `{tenant}.catalog.subscription.activated.v1` | Đăng ký được cấp phạm vi | `subscriptionId` | PH-03, PH-13, PH-15 |
| EVT-02-11 | `{tenant}.catalog.subscription.state-changed.v1` | Từ chối, tạm ngừng, thu hồi, hủy, hết hạn | `subscriptionId` | PH-03, PH-12, PH-13 |
| EVT-02-14 | `{tenant}.catalog.national-sync.state-changed.v1` | Trạng thái đồng bộ quốc gia đổi | `apiCode` | PH-13 |
| EVT-02-15 | `{tenant}.catalog.gateway.drift-detected.v1` | Cấu hình gateway lệch | tenant | PH-13, PH-18 |

Còn lại: EVT-02-03 (API xóa mềm), 07 (đặc tả nguồn URL đổi), 12 (thông báo thay đổi), 13 (chốt kỳ SLA), 16 (yêu cầu duyệt quá hạn).

### 4.4. Chính sách phản ứng

Mọi sự kiện vào đi qua `inbox_event` (chống trùng theo `ce_id`).

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-01-03 HTTT tạm ngừng (PH-01) | Đăng ký `ACTIVE` của HTTT sang `SUSPENDED`, lý do `SYSTEM_SUSPENDED` | `SystemEventHandler`; bản ảnh chụp hằng giờ sửa lệch |
| EVT-01-03 HTTT bị thu hồi, chấm dứt | Đăng ký sang `REVOKED` | |
| Cấp định danh máy xong (PH-01, EVT-01-05 theo SDD §4.9) | Đánh thức `GrantJob` đang `AWAITING_CREDENTIAL` | Đăng ký nhập từ hệ cũ ở `SUSPENDED` không tự bật (BR-02-036) |
| EVT-01-11 trần phạm vi đổi (PH-01) | Đối chiếu loại dữ liệu của API với trần, đăng ký vượt thì chặn hoặc thu hồi (BR-02-041) | API-01-060 là đường mở rộng trần |
| EVT-04-02, EVT-04-04, EVT-04-07 (PH-04) | Cập nhật API `origin = FLOW`, sinh khung route khi phiên bản luồng được duyệt hoặc triển khai | Phần hợp đồng sinh từ luồng không sửa tay (BR-02-030, API-02-017) |
| EVT-10-01, 03, 04 (PH-10) | Hiển thị, ngừng khuyến nghị, gỡ dịch vụ sự kiện khỏi danh mục | Chỉ hiển thị (BR-02-038) |
| Xác nhận nạp cấu hình (PH-03) | `PublishJob` sang `CONFIRMED`, hoàn tất chuyển trạng thái chờ | API-02-082; hoặc hỏi `status(ticket)` mỗi 2 giây tới 30 giây |

Saga cấp phạm vi `GrantOrchestrator` (SDD §4.9) chạy bốn bước lũy đẳng `grant:{subscriptionId}:{bước}`: `CREDENTIAL_CHECK` (PH-01), `SCOPE_ATTACH` (PH-12), `GATEWAY_APPLY` (PH-03), `GRANTED`; mục tiêu p95 ≤ 30 giây (NFR-02-005). PH-12 đứng trước PH-03 có chủ ý để chỉ một nhánh xong thì lời gọi vẫn bị từ chối.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-01 Onboarding | Hạ nguồn của PH-01 | Conformist (trần phạm vi, trạng thái HTTT do PH-01 quyết) | EVT-01-03, 11, API-01-060, `MemberSystemQueryApi` | PH-01 gọi ngược `ServiceUsageApi` |
| PH-03 Cổng API | Thượng nguồn của PH-03 | Open Host Service + Published Language | `PublishedConfigApi`, API-02-080, 082, EVT-02-05, 06, 08, 10, 11 | PH-03 nạp cấu hình, báo xác nhận |
| PH-04 Tích hợp | Hai chiều | Customer–Supplier (PH-04 cung cấp luồng) | API-02-017, EVT-04-02, 04, 07, khung route theo chín chặng (ADR-061) | PH-02 không sinh logic nghiệp vụ (BR-02-010) |
| PH-05 Bộ điều hợp | PH-05 đọc danh mục | Customer–Supplier | API-02-002 | |
| PH-10 Sự kiện | PH-02 hiển thị dịch vụ sự kiện | Conformist | EVT-10-01, 03, 04 | |
| PH-12 Định danh | PH-02 gọi | Anticorruption Layer (`ScopeGrantPort`) | API-12-068 | Gắn phạm vi vào client |
| PH-14 Kết nối quốc gia | PH-02 gọi | Customer–Supplier | Đồng bộ danh mục (ADR-057) | PH-14 giữ giao thức |
| PH-15 Cổng nhà phát triển | Hạ nguồn | Open Host Service | API-02-006, 058, 081, EVT-02-01…12 | PH-15 hiển thị và gửi đăng ký |
| PH-16, PH-18, PH-13 | Hạ nguồn | Published Language | EVT-02-13, EVT-02-04, 07, 15, 16 | Báo cáo, việc, kiểm toán |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). Luồng: [L03 Công bố và đăng ký API](../../02-luong/L03-cong-bo-va-dang-ky-api.md), [L04 Tra cứu đồng bộ qua cổng](../../02-luong/L04-tra-cuu-dong-bo-qua-cong.md).

## 6. Hợp đồng

- OpenAPI: [openapi-catalog.yaml](../../../datahub-docs/03-thiet-ke/api/ph02/openapi-catalog.yaml); đường gốc `https://console.{tenantHost}.datahub.example.vn/api/catalog/v1`; `/internal/*` cho PH-03, PH-04, PH-15 bằng danh tính dịch vụ (`ServiceCallerFilter`).
- AsyncAPI: [asyncapi-catalog.yaml](../../../datahub-docs/03-thiet-ke/api/ph02/asyncapi-catalog.yaml), EVT-02-01…16.
- Dải lỗi `ERR-02-001…045`.
- Quy tắc riêng: lệnh tạo nhận `Idempotency-Key` (trùng thân khác trả ERR-02-042); sửa dùng `If-Match` (ERR-02-015); hậu tố `:{hành-động}`; mọi chuyển trạng thái kèm `reason`; `ETag`, `304` ở giao diện cấu hình; đối tượng tenant khác trả `404` (BR-02-033); môi trường thật đóng băng thì ERR-02-039.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Vòng đời ApiVersion, Plan, Subscription (mức aggregate, dữ liệu giả lập)

  @BR-02-008 @FR-02-035
  Kịch bản: Người gửi duyệt không được duyệt chính phiên bản của mình
    Biết `ApiVersion` `dvc-hotich` v1.0.0 của tenant T68 ở `PENDING`, gửi bởi U-T68-SV1
    Khi U-T68-SV1 gửi lệnh `approve`
    Thì lệnh bị từ chối với ERR-02-013 và trạng thái vẫn là `PENDING`

  @BR-02-024 @FR-02-034
  Kịch bản: Không gửi duyệt khi thiếu backend hoặc gói
    Biết phiên bản `DRAFT` có gói nhưng không có backend `ACTIVE`
    Khi SV gửi lệnh `submit`
    Thì lệnh trả ERR-02-012 kèm danh sách điều kiện thiếu, ERR-02-021 trong chi tiết

  @BR-02-016 @FR-02-028
  Kịch bản: Gói không được yếu hơn mức phân loại dữ liệu
    Biết `Api` có `dataClass` `RESTRICTED`
    Khi SV tạo gói với `authType` `API_KEY`
    Thì lệnh bị từ chối với ERR-02-022

  @BR-02-006 @FR-02-039
  Kịch bản: Không ngừng hẳn khi còn đăng ký hiệu lực
    Biết phiên bản `DEPRECATED` còn một `Subscription` `ACTIVE`
    Khi CA gửi lệnh `retire`
    Thì lệnh trả ERR-02-030 và không phát EVT-02-06

  @BR-02-027 @FR-02-046
  Kịch bản: Mỗi HTTT chỉ một đăng ký hiệu lực cho một phiên bản
    Biết HTTT `HT-DVC` đã có `Subscription` `ACTIVE` cho phiên bản này
    Khi `HT-DVC` gửi thêm đăng ký sang gói khác của cùng phiên bản
    Thì lệnh trả ERR-02-027

  @BR-02-041 @FR-02-046
  Kịch bản: Đăng ký không vượt trần phạm vi của PH-01
    Biết trần phạm vi của `HT-DVC` không gồm loại dữ liệu của API
    Khi `HT-DVC` gửi đăng ký sử dụng
    Thì lệnh trả ERR-02-028 và không phát EVT-02-09
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-03 → PH-02 (`PublishedConfigApi`, API-02-080) | Pact HTTP, `can-i-deploy` (cặp rủi ro cao) | Lược đồ cấu hình công bố, `ETag` và `gap = true` khớp |
| PH-02 → PH-03 (xác nhận nạp, API-02-082) | Pact HTTP | `sourceVersion` ≥ mục tiêu mới sang `PUBLISHED` |
| PH-02 → PH-01 (`SystemDirectoryApi`, EVT-01-03, 11) | Pact message, Apicurio BACKWARD | Chịu được ảnh chụp `snapshot = true` |
| PH-15, PH-18, PH-16 → PH-02 (EVT-02-*) | Apicurio BACKWARD | Chỉ thêm trường tùy chọn trong `v1` |
| PH-02 → PH-14 (đồng bộ quốc gia) | Microcks/WireMock giả lập Nền tảng quốc gia | Thử lại lùi dần, `ACKED` đúng phản hồi |

### 7.3. Kịch bản sẵn có

[Thư mục Gherkin PH-02](../../../datahub-docs/05-kiem-thu/test-case/ph02/gherkin/): 29 tệp (28 TS `ts-02-01…28` và một tệp nghiệm thu người dùng tương đương), 184 kịch bản. Tiêu biểu: TS-02-11 gửi duyệt, duyệt bốn mắt và công bố; TS-02-14 ngừng khuyến nghị, ngừng hẳn, xóa; TS-02-16 đăng ký sử dụng; TS-02-17 cấp phạm vi; TS-02-22 giao diện nội bộ và đối soát gateway.

## 8. Bắt đầu phát triển

Cấu trúc gợi ý (SDD §3.1) dưới `vn.datahub.connect.catalog`: `api/` (`PublishedConfigApi`, `GatewayAckApi`, `SystemDirectoryApi`), `internal/` chia theo năng lực (`registry`, `spec`, `lint`, `backend`, `plan`, `lifecycle`, `subscription`, `publish`, `sync`, `sla`, `legacy`), `web/`, `events/`. ArchUnit kiểm `catalog` chỉ import `shared`, `onboarding.api`, `gateway.api` (CI-3).

- ADR: ADR-005 (APISIX standalone), 006, 008, 013, 033, 042, 046, 057, 058 và 069 (máy trạng thái trong mã, bốn mắt ở máy chủ), 061 (khớp runtime với PH-04).
- Lane và task đầu: `TK-SPEC-02-001…005`, `TK-DB-02-001…013`, `TK-SEC-02-001`, `TK-BE-02-000` rồi `TK-BE-02-001…` theo FR.
- Cổng CI: CI-3 (kiến trúc), CI-5 (Spectral, oasdiff). Testcontainers PostgreSQL kiểm chốt chặn CSDL (chỉ mục duy nhất từng phần, trigger `tg_plan_auth_policy`, ca đua `FOR UPDATE` và `FOR SHARE`).

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: khóa phân vùng sự kiện ở bảng 4.3 suy từ đối tượng chính của sự kiện; xác minh ở AsyncAPI trước khi viết consumer.
- Lệch (đã ghi ở SDD §8.1): FRS §4.3 ban đầu thiếu cạnh `PUBLISHED → RETIRED` do thay thế cùng số chính và trạng thái trung gian `activating`; SDD đã bổ sung vào FRS, cần đọc cả hai.
- Lệch tiềm tàng: BR-02-041 ghi PH-02 nhận EVT-01-03 và EVT-01-11 để đối chiếu trần, trong khi SDD §4.9 nêu "sự kiện cấp định danh máy của PH-01" (tên tương ứng là EVT-01-05 ở FRS PH-01); cần xác nhận danh sách chính xác bên nghe EVT-01-05 (FRS PH-01 chỉ liệt PH-03, PH-10, PH-13).
- Câu hỏi mở Q02-24 (trần 50 phạm vi mỗi đăng ký) và hai đề xuất ADR ở SDD PH-02 mục "Đề nghị đồng bộ" (phiên bản là đơn vị vòng đời; tìm kiếm PostgreSQL mặc định).
