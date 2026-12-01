---
trang: bc/PH15
ten: Cổng nhà phát triển
phan_he: PH-15
ngu_canh: DeveloperPortal
nguon: D02-03-PH15 (FRS), D03-02-PH15 (SDD §2.3, §3.1, §3.2, §4.1, §8.1), D03-03-PH15 (CSDL), D03-04-PH15 (API §4, §6), ph15/openapi-portal.yaml, ph15/asyncapi-portal.yaml, test-case/ph15/gherkin
cap_nhat: 2026-12-01
---

# PH-15 · Cổng nhà phát triển (bounded context `DeveloperPortal`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH15-frs-cong-nha-phat-trien.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH15-sdd-cong-nha-phat-trien.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH15-csdl-cong-nha-phat-trien.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH15-api-cong-nha-phat-trien.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph15/openapi-portal.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph15/asyncapi-portal.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-15 là mặt tiền cho người viết phần mềm kết nối vào Datahub: tìm và đọc API, thử trên sandbox, xin dùng API production. Nguyên tắc chi phối là **chỉ đọc và ủy thác**: danh mục là bản sao chỉ đọc của PH-02; đăng ký sử dụng, kết nạp HTTT, công bố API được chuyển tiếp bằng danh tính người dùng cho PH-02 và PH-01 (BR-15-001, BR-15-014). Phần PH-15 thật sự sở hữu là tài khoản `dh-dev`, ứng dụng sandbox và thông tin xác thực sandbox, trang nội dung, lượt thử, phiếu hỗ trợ.

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 1.0 Kết nối và API |
| DU | `dh-portal` (SPA React 19 và BFF) + `dh-connect` |
| Module Modulith, package | `portal` (nhóm module) tại `vn.datahub.connect.portal`; ứng dụng `apps/dh-portal` |
| Schema | `ph15_portal` |
| Nhóm REST | `/api/portal/v1` (qua BFF, tên miền `developer.{tenantHost}`); `/internal/v1/sandbox/authorize` (forward-auth cho PH-03) |
| Miền topic | `{tenant}.portal.*` (14 sự kiện) |
| Đợt | PD4 là chính; nhập nội dung từ Git (FR-15-018) ở PD5 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Mục danh mục | `CatalogApi`, `ApiVersion` | Bản sao chỉ đọc của API, phiên bản và đặc tả từ PH-02, chỉ `CatalogSync` được ghi | API gốc ở PH-02 |
| Tài khoản nhà phát triển | `DevAccount` | Tài khoản `dh-dev` của nhà thầu, ở realm Keycloak `dh-dev`, tách khỏi realm `dh-{tenant}` | Người dùng cán bộ của PH-12 |
| Ứng dụng sandbox | `App`, `appCode` | Đối tượng của cá nhân hoặc nhóm, đại diện phần mềm đang phát triển, chỉ dùng sandbox | HTTT thành viên của PH-01 |
| Thông tin xác thực sandbox | `Credential`, `keyPrefix` | `client_credentials` hoặc API key do cổng cấp; bí mật hiện đúng một lần (BR-15-011) | Thông tin xác thực production (PH-01, PH-12) |
| Tham chiếu production | `prod_credential_ref` | Chỉ đọc: `clientId`, phương thức, 16 ký tự đầu dấu vân tay, hạn (BR-15-015) | Bí mật production, không bao giờ hiện ở cổng |
| Sandbox `MOCK`, `BACKEND` | `SandboxProfile.mode` | `MOCK` sinh phản hồi từ ví dụ trong đặc tả; `BACKEND` chuyển tới backend thử của chủ dịch vụ | Môi trường production |
| Thử API | `TryRun`, `tryId` | Một lời gọi thử từ trang tài liệu (sandbox hoặc production) | Kiểm thử tự động |
| Thử production | `TryProdGrant` | Bật theo từng dịch vụ, có thời hạn, chỉ `GET` hoặc `HEAD`, dữ liệu `PUBLIC` hoặc `INTERNAL` (BR-15-019, 020) | Gọi API production thông thường |
| Trang nội dung | `Page`, `PageVersion` | Bài Markdown (hướng dẫn, hỏi đáp, thông báo) đăng sau duyệt bốn mắt (BR-15-012) | Trang giao diện |
| Mức hiển thị, hạng người xem | `ViewerClass`, `VisibilityPolicy` | Quyết định ai thấy API nào: ẩn danh, `dh-dev`, cán bộ (BR-15-002, 004, 005) | `visibility` của PH-02 (PH-15 chỉ áp dụng) |
| Nhóm phát triển | `Team`, `teamCode` | Nhóm sở hữu ứng dụng; vai trò `OWNER`, `DEVELOPER`, `VIEWER` (BR-15-009) | Nhóm tổ chức của PH-12 |
| Phiếu hỗ trợ | `Ticket` | Yêu cầu hỗ trợ gửi tới đầu mối của chủ dịch vụ (BR-15-030) | Sự cố vận hành |
| Lần đồng bộ | `Sync` | Phiên đồng bộ danh mục với PH-02, có trạng thái `IDLE`, `RUNNING`, `FAILED`, `STALE` | Đồng bộ dữ liệu chủ (PH-06) |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 coi aggregate là đơn vị giữ bất biến và khóa lạc quan `version`; mã EN-15-01…18 theo FRS §4.2.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `CatalogApi` (bản sao chỉ đọc) | `catalog_api` (EN-15-01), `catalog_api_version`, `catalog_spec` (EN-15-02), `SandboxProfile` (EN-15-03) | BR-15-001 (chỉ `CatalogSync` ghi), BR-15-002 (chỉ phiên bản `PUBLISHED`, `DEPRECATED`, `SUSPENDED` có nhãn, `portalPublished = true`), BR-15-033 | Theo `sourceVersion` của PH-02; quá `15.sync.stale-seconds` hiện banner nhưng vẫn cho đọc |
| `Page` | `content_page` (EN-15-04), `PageVersion` (EN-15-05), `content_attachment`, `content_git_source` | BR-15-012 (bốn mắt: người duyệt khác người soạn, người sửa gần nhất, người gửi), BR-15-013 (lọc Markdown), BR-15-007 | `PageVersion.approve(actor)` từ chối khi trùng; `CHECK approver <> created_by AND <> submitted_by`; `If-Match` |
| `DevAccount` | `dev_account` (EN-15-06), `dev_terms_acceptance`, `dev_terms` (EN-15-16) | BR-15-028 (xác minh thư ≤ 24 giờ, quản trị duyệt, vô hiệu sau 45 ngày), BR-15-029 (dữ liệu tối thiểu, xóa bằng ẩn danh), BR-15-008 | Theo `userId`; đối soát với Keycloak bằng saga (SDD §8.3) |
| `Team` | `dev_team`, `dev_team_member` (EN-15-07) | BR-15-009, ERR-15-028 (chủ sở hữu duy nhất) | Theo `teamCode`; mã bất biến (BR-15-007) |
| `App` | `app` (EN-15-08), `app_member`, `Credential` (EN-15-09), `prod_credential_ref` (EN-15-10) | BR-15-010 (giới hạn số ứng dụng, số thông tin xác thực), BR-15-011 (bí mật hiện một lần, sống ≤ 180 ngày, xoay ≤ 72 giờ), BR-15-015 | `Credential` không có phương thức đọc bí mật; `App` đổi trạng thái chỉ qua `suspend`, `resume`, `archive`, `restore`; `version` |
| `TryRun` và bộ sưu tập | `try_run` (EN-15-11), `try_collection`, `try_collection_item` (EN-15-12) | BR-15-023, 024, 025, 026 | Chỉ thêm; thân yêu cầu, phản hồi không lưu |
| `TryProdGrant` | `try_prod_grant` (EN-15-13) | BR-15-019, 020, 021 (bốn mắt khi bật, một người đủ tắt), BR-15-022 | `approve(actor)` từ chối khi trùng người đề xuất |
| `NotificationSubscription` | `notification_subscription` (EN-15-14) | BR-15-027 (loại thông báo bắt buộc không tắt được) | Theo (người, `apiCode`) |
| `Ticket` | `support_ticket`, `support_message` (EN-15-15) | BR-15-030 | Theo `ticketCode`; `ticket_counter` |
| `PortalSetting` | `portal_setting` (EN-15-17) | BR-15-032 (chỉ tên, logo, liên kết, chân trang, lời chào) | `If-Match` |
| `Sync` | `sync_state`, `sync_run` (EN-15-18) | BR-15-033 | Khóa tư vấn, ERR-15-035 nếu đang chạy |

Còn bảng hạ tầng: `outbox_event`, `inbox_event`, `idempotency_record`, `shedlock`, `content_migration`, `legacy_mapping` (CSDL Phụ lục A, SDD).

```mermaid
classDiagram
  class CatalogApi
  class ApiVersion
  class SandboxProfile
  class TryProdGrant
  class Page
  class PageVersion
  class DevAccount
  class Team
  class App
  class Credential
  class TryRun
  class Ticket
  CatalogApi "1" --> "*" ApiVersion
  ApiVersion "1" --> "0..1" SandboxProfile
  CatalogApi "1" --> "0..1" TryProdGrant
  Page "1" --> "*" PageVersion
  DevAccount "*" --> "*" Team
  Team "1" --> "*" App
  DevAccount "1" --> "*" App
  App "1" --> "*" Credential
  App "1" --> "*" TryRun
  CatalogApi "1" --> "*" Ticket
```

Sơ đồ theo SDD §4.1. Tham chiếu đến `CatalogApi` luôn bằng `apiCode` vì aggregate này là bản sao của PH-02; `App`, `Credential`, `TryRun` tham chiếu nhau bằng `appCode` và `credentialId`.

### 3.2. Vòng đời

Ứng dụng và thông tin xác thực (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : create
  ACTIVE --> SUSPENDED : suspend (PERM-15-dev-approve)
  SUSPENDED --> ACTIVE : resume
  ACTIVE --> ARCHIVED : archive hoặc 180 ngày
  SUSPENDED --> ARCHIVED
  ARCHIVED --> ACTIVE : restore trong 30 ngày, chỉ chủ
```

Lưu trữ ứng dụng thu hồi mọi thông tin xác thực trong cùng giao dịch; khôi phục không khôi phục bí mật. Thông tin xác thực: `ACTIVE → ROTATING` (bản mới `ACTIVE`, `graceHours ≤ 72`) `→ EXPIRED`; `ACTIVE | ROTATING → REVOKED`.

Phiên bản trang nội dung (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> IN_REVIEW : submit (PERM-15-content-write)
  IN_REVIEW --> DRAFT : withdraw, chỉ người gửi
  IN_REVIEW --> REJECTED : reject (có ý kiến)
  IN_REVIEW --> PUBLISHED : approve (bốn mắt)
  PUBLISHED --> SUPERSEDED : bản mới được đăng
```

Trang `PUBLISHED → UNPUBLISHED` khi gỡ đăng. Tài khoản `dh-dev`: `PENDING_EMAIL → PENDING_APPROVAL → ACTIVE`, rồi `LOCKED`, `DISABLED` (45 ngày), `ERASED`. Thử production: `OFF → PENDING → ENABLED → OFF | EXPIRED`. Phiếu: `OPEN → ANSWERED → RESOLVED → CLOSED`.

### 3.3. Value object và kiểu chuẩn

| VO | Ghi chú |
|---|---|
| `ViewerClass` | Ẩn danh, `dh-dev`, cán bộ; quyết định tập API nhìn thấy (BR-15-004, 005) |
| `visibility` (`TENANT`, `NATIONAL`, `PUBLIC`), `dataClass` | Giá trị của PH-02; `SENSITIVE` bị loại với `dh-dev`; phân loại theo DD-08 |
| `appCode`, `pageCode`, `teamCode` | Bất biến, không dùng lại kể cả sau lưu trữ (BR-15-007) |
| `keyPrefix` (8 ký tự) và băm | Chỉ phần này được lưu của bí mật sandbox (BR-15-011) |
| `tryId` (`X-DH-Try-Id`), `traceparent` | Mọi lượt thử mang theo; tiêu đề `Authorization`, `Cookie`, `Host` do người dùng gửi bị chặn (BR-15-026) |
| `X-DH-Sandbox: mock` | Dấu của chế độ `MOCK` (BR-15-017) |
| Mẫu `PII-15-01…06` | Mẫu nhận dạng dữ liệu cá nhân bị chặn ở `BACKEND`, cảnh báo ở `MOCK` (BR-15-016) |

Kiểu chuẩn T-* của D00-01 §5 dùng cho mã tenant, thời điểm.

## 4. Hành vi

### 4.1. Lệnh

Đường dẫn dưới `/api/portal/v1`.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tự đăng ký tài khoản `dh-dev` | API-15-045 `POST /developer-registrations`, xác minh API-15-046 | `DevAccount` | BR-15-028 | EVT-15-06 | ERR-15-012, 013 |
| Duyệt, khóa tài khoản `dh-dev` | API-15-122 `:approve`, 123 `:reject`, 124 `:lock`, 125 `:unlock` (`/admin/dev-accounts/{userId}`) | `DevAccount` | `PERM-15-dev-approve` | EVT-15-07 | ERR-15-011, 014 |
| Chấp nhận điều khoản | API-15-048 `POST /terms/acceptances` | `DevAccount` | BR-15-008 | EVT-15-07 | ERR-15-010 |
| Tạo nhóm, mời, gỡ thành viên | API-15-050, 051, 053 | `Team` | BR-15-009 | EVT-15-13 | ERR-15-027, 028 |
| Tạo ứng dụng sandbox | API-15-056 `POST /apps` | `App` | BR-15-008, 010 | EVT-15-01 | ERR-15-010, 015 |
| Lưu trữ, khôi phục ứng dụng | API-15-059 `:archive`, API-15-060 `:restore` | `App` | Thu hồi thông tin xác thực cùng giao dịch | EVT-15-02 | ERR-15-017 |
| Tạm khóa, mở khóa ứng dụng | API-15-126 `:suspend`, 127 `:resume` (`/admin/apps/{appCode}`) | `App` | `PERM-15-dev-approve` | EVT-15-02 | ERR-15-017 |
| Cấp thông tin xác thực sandbox | API-15-062 `POST /apps/{appCode}/credentials` | `App` | BR-15-010, 011 | EVT-15-03 | ERR-15-016, 018, 020 |
| Xoay, thu hồi thông tin xác thực | API-15-063 `:rotate`, API-15-064 `:revoke` | `App` | `graceHours ≤ 72` | EVT-15-04, EVT-15-05 | ERR-15-018, 019 |
| Khai báo hồ sơ sandbox của dịch vụ | API-15-070 `PUT /catalog/apis/{apiCode}/sandbox` | `CatalogApi` (hồ sơ sandbox) | BR-15-017, 018 | không | ERR-15-034 |
| Thử API | API-15-072 `POST /try/requests` (kiểm tra trước ở API-15-071) | `TryRun` | BR-15-023, 024, 025, 026 | EVT-15-11 | ERR-15-007, 010 |
| Đề xuất, duyệt, tắt thử production | API-15-084 `PUT`, API-15-085 `:approve`, API-15-086 `:disable` (`/admin/try-production/{apiCode}`) | `TryProdGrant` | BR-15-019, 020, 021 | EVT-15-10 | ERR-15-023, 040 |
| Soạn, gửi duyệt, duyệt trang | API-15-023 `POST /content/pages`, API-15-026 `:submit`, API-15-027 `:approve`, API-15-028 `:reject` | `Page` | BR-15-012, 013 | EVT-15-08 | ERR-15-021, 022, 023 |
| Gỡ đăng, khôi phục phiên bản trang | API-15-029 `:unpublish`, API-15-032 `:restore` | `Page` | `PERM-15-content-publish` | EVT-15-09 | ERR-15-022 |
| Đăng ký sử dụng API (ủy thác PH-02) | API-15-087 `POST /subscriptions` | ủy thác | BR-15-014 | không (PH-02 phát EVT-02-09) | ERR-15-030, 032 |
| Gửi hồ sơ kết nạp HTTT (ủy thác PH-01) | API-15-091 `POST /onboarding/applications` | ủy thác | BR-15-014 | không | ERR-15-031, 032 |
| Tạo phiếu hỗ trợ, xử lý phiếu | API-15-110 `POST /support/tickets`, API-15-115 `:transition` | `Ticket` | BR-15-030 | EVT-15-12 | ERR-15-029, 037 |
| Đồng bộ, đối soát danh mục với PH-02 | API-15-131 `POST /admin/sync:run`, API-15-133 `POST /admin/reconciliations` | `Sync` | BR-15-033 | EVT-15-14 | ERR-15-030, 035 |
| Kiểm tra ứng dụng cho lời gọi sandbox | API-15-082 `POST /internal/v1/sandbox/authorize` | `App` (đọc) | BR-15-025 | không | ERR-15-017 |

Danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

### 4.2. Truy vấn và mô hình đọc

- Danh mục, chi tiết dịch vụ, tìm kiếm toàn văn tiếng Việt, so sánh phiên bản, mẫu mã gọi là **mô hình đọc** dựng từ bản sao PH-02: `catalog.search`, `catalog.spec`, `sample`, `diff` (SDD §4.4, §4.5). Đây là phần lớn 75 truy vấn `GET`.
- Chính sách hiển thị `VisibilityPolicy` dùng chung (gói `shared.visibility`): cùng một bộ lọc cho danh mục, tìm kiếm và chi tiết, API ngoài tầm trả `404` cùng thân (BR-15-002).
- Bộ đệm Valkey (SDD §9.2) cho tiến độ đồng bộ, hạn mức, cache `forward-auth`; thu hẹp ngay khi tạm khóa ứng dụng.
- Thống kê, nhật ký ứng dụng, hộp thông báo `insight`: đọc chỉ số của PH-13 (`metrics:portal-read`).
- Khi PH-02 không khả dụng, phục vụ bản sao kèm banner (BR-15-033, ERR-15-008 khi chưa có bản sao).

### 4.3. Sự kiện miền

Phát qua outbox của `dh-connect`; thứ tự theo khóa.

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-15-01 | `{tenant}.portal.app.created.v1` | Tạo ứng dụng | `appCode` | PH-13 |
| EVT-15-02 | `{tenant}.portal.app.state-changed.v1` | Ứng dụng đổi trạng thái | `appCode` | PH-13, PH-03 |
| EVT-15-03 | `{tenant}.portal.credential.issued.v1` | Cấp thông tin xác thực | `appCode` | PH-13 |
| EVT-15-04 | `{tenant}.portal.credential.rotated.v1` | Xoay | `appCode` | PH-13 |
| EVT-15-05 | `{tenant}.portal.credential.revoked.v1` | Thu hồi | `appCode` | PH-03, PH-13 |
| EVT-15-06 | `{tenant}.portal.devaccount.registered.v1` | Đăng ký tài khoản `dh-dev` | `userId` | PH-13 |
| EVT-15-07 | `{tenant}.portal.devaccount.state-changed.v1` | Tài khoản đổi trạng thái | `userId` | PH-13 |
| EVT-15-08 | `{tenant}.portal.content.published.v1` | Đăng trang | `pageCode` | PH-13 |
| EVT-15-09 | `{tenant}.portal.content.unpublished.v1` | Gỡ trang | `pageCode` | PH-13 |
| EVT-15-10 | `{tenant}.portal.try.production-state-changed.v1` | Bật, tắt thử production | `apiCode` | PH-13 |
| EVT-15-11 | `{tenant}.portal.try.executed.v1` | Một lượt thử xong | `appCode` | PH-13 |
| EVT-15-12 | `{tenant}.portal.support.ticket-opened.v1` | Mở phiếu | `ticketCode` | PH-13, PH-10 |
| EVT-15-13 | `{tenant}.portal.team.member-changed.v1` | Đổi thành viên nhóm | `userId` | PH-13 |
| EVT-15-14 | `{tenant}.portal.sync.state-changed.v1` | Đồng bộ đổi trạng thái | `tenantId` | PH-13 |

Thông tin trong payload chỉ là mã và trạng thái, không có bí mật hay thân yêu cầu (BR-15-024).

### 4.4. Chính sách phản ứng

PH-15 chủ yếu **nghe** sự kiện của PH-02 và PH-01 để giữ bản sao và thông báo.

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-02-01, 02, 03 (API đăng ký, cập nhật, xóa) | `CatalogSync` kéo bản sao (API-02-081, `If-None-Match`), cập nhật mục danh mục và chỉ mục tìm kiếm | Có kéo bù khi mất sự kiện; chống trùng bằng `inbox_event` và `ce_id` |
| EVT-02-05, 06 (phiên bản đăng, đổi trạng thái) | Cập nhật `ApiVersion`, banner `DEPRECATED`, lộ trình ngừng | Sai thứ tự thì dựa `sourceVersion` |
| EVT-02-08 (gói đổi) | Làm mới hồ sơ hiển thị | |
| EVT-02-09, 10, 11 (đăng ký sử dụng) | Cập nhật trạng thái đăng ký của tôi, sinh thông báo | PH-15 không giữ bản sao quyết định |
| EVT-02-12 (thông báo thay đổi) | Đưa vào hộp thông báo cho người theo dõi | Loại bắt buộc không tắt được (BR-15-027) |
| EVT-01-03, 04, 11 (kết nạp) | Làm mới tham chiếu thông tin xác thực production | Chỉ đọc (BR-15-015) |
| EVT-15-05 (thu hồi, chính PH-15) | PH-03 xóa cache `forward-auth` | Hiệu lực ở cổng sau khi thu hẹp cache |

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| [PH-02 Danh mục dịch vụ](PH02-danh-muc-dich-vu.md) | Thượng nguồn | **Conformist** (đọc bản sao, không đổi mô hình) cộng Customer–Supplier cho ủy thác | API-02-081, API-02-006, EVT-02-01…12 | Mọi sửa ở PH-02, lần đồng bộ sau ghi đè (BR-15-001) |
| [PH-01 Kết nạp HTTT](PH01-ket-nap-httt.md) | Thượng nguồn | Customer–Supplier | API-01-063, 064, EVT-01-03; API-15-091 ủy thác | Chỉ đọc định danh production |
| [PH-12 Định danh và phân quyền](PH12-dinh-danh-phan-quyen.md) | Thượng nguồn | Customer–Supplier | API-12-063 (client sandbox), Keycloak Admin API (client `portal-dev`), token exchange (`portal-try`) | Realm `dh-dev`; bí mật bọc một lần qua OpenBao |
| [PH-03 Cổng API](PH03-cong-api.md) | Hạ nguồn | Open Host Service | API-15-082 (forward-auth qua mTLS mesh), EVT-15-02, EVT-15-05 | Tuyến sandbox riêng, hạn mức dùng chung bộ đếm |
| [PH-13 Giám sát và kiểm toán](PH13-giam-sat-kiem-toan.md) | Hạ nguồn | Published Language | EVT-15-*, thư viện `dh-audit`, `metrics:portal-read` | Không ghi được kiểm toán thì từ chối thử (BR-15-023) |
| [PH-10 Sự kiện](PH10-su-kien.md) | Hai chiều | Customer–Supplier | `/api/event/v1/topics` (chỉ đọc), EVT-10-01, EVT-15-12 | Hiển thị dịch vụ sự kiện |
| [PH-18 Vận hành](PH18-van-hanh.md) | Thượng nguồn | Conformist | `ParameterApi` (đệm 60 giây), EVT-18-16 | Tham số `15.*` |
| [PH-16 Báo cáo chỉ tiêu](PH16-bao-cao-chi-tieu.md) | Hạ nguồn | Published Language | EVT-16-10 (PH-15 nhắc) | Số liệu sử dụng cổng |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-portal.yaml`](../../../datahub-docs/03-thiet-ke/api/ph15/openapi-portal.yaml); máy chủ giả lập `https://developer.{tenantHost}.datahub.example.vn/api/portal/v1` qua BFF `dh-portal`.
- AsyncAPI: [`asyncapi-portal.yaml`](../../../datahub-docs/03-thiet-ke/api/ph15/asyncapi-portal.yaml), 14 sự kiện `{tenant}.portal.*`; PH-15 cũng là bên nghe 9 sự kiện `EVT-02-*` của PH-02.
- ERR: `ERR-15-001…040`; `ERR-15-006` (412) cho `If-Match` lệch.
- Quy tắc riêng: mọi thao tác ghi dùng `Idempotency-Key` và `If-Match`, xóa là xóa mềm (BR-15-034). Bí mật sandbox hiện một lần (ERR-15-019 khi xem lại), không lưu trong SPA ngoài bộ nhớ (`SecretOnce`). Khu `/quan-tri-cong` chỉ từ mạng quản trị (ERR-15-036) với MFA (BR-15-031). Hạn mức sandbox trả `429` hoặc `413` kèm `Retry-After` (BR-15-025). Phân trang theo `page`/`size`.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Cổng nhà phát triển (mức aggregate)

  @BR-15-012 @FR-15-015
  Kịch bản: Người soạn không tự duyệt trang
    Biết trang `bat-dau-nhanh` có phiên bản `IN_REVIEW` do `cms.t68.01` soạn và gửi
    Khi `cms.t68.01` gọi `POST /content/pages/bat-dau-nhanh:approve`
    Thì trả 403 ERR-15-023 và trang vẫn chưa đăng

  @BR-15-011 @FR-15-029
  Kịch bản: Bí mật sandbox chỉ hiện một lần
    Biết ứng dụng `app-t90-01` vừa được cấp thông tin xác thực
    Khi mở lại màn hình sau lần hiển thị đầu
    Thì trả 410 ERR-15-019 và CSDL chỉ có tiền tố 8 ký tự cùng băm

  @BR-15-010 @FR-15-025
  Kịch bản: Chưa chấp nhận điều khoản thì không tạo ứng dụng
    Biết tài khoản `dh-dev` `dev.t90.02` chưa chấp nhận điều khoản hiện hành
    Khi gọi `POST /apps`
    Thì trả 409 ERR-15-010 và không phát EVT-15-01

  @BR-15-020 @BR-15-019 @FR-15-042
  Kịch bản: Thử production chỉ với dữ liệu thấp và phương thức đọc
    Biết dịch vụ `API-T90-RESTRICTED` có `dataClass = RESTRICTED`
    Khi đề xuất bật thử production
    Thì trả 422 ERR-15-040

  @BR-15-002 @FR-15-002
  Kịch bản: API ngoài tầm nhìn trả như không tồn tại
    Biết tài khoản `dh-dev` được cấp tenant T90 và API có `dataClass = SENSITIVE`
    Khi mở chi tiết API đó
    Thì trả 404 ERR-15-001 cùng thân với API không tồn tại

  @BR-15-023 @FR-15-043
  Kịch bản: Không ghi được kiểm toán thì từ chối thử production
    Biết `dh-audit` không ghi được vào hộp thư đi
    Khi gọi `POST /try/requests` với môi trường production
    Thì lượt thử bị từ chối và không có lời gọi tới cổng production
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-15 → PH-02 (API-02-081, `If-None-Match`) | Pact HTTP | Trả `304` khi không đổi; trường danh mục khớp |
| PH-02 → PH-15 (EVT-02-01, 02, 03, 05, 06, 08, 10, 11, 12) | Apicurio BACKWARD + Pact message | Chỉ thêm trường tùy chọn; bản sao dựng được từ sự kiện |
| PH-03 → PH-15 (API-15-082) | Pact HTTP | Trả đúng ứng dụng, hạn mức; chịu tải forward-auth |
| PH-15 → PH-12 (API-12-063, Keycloak Admin API) | Pact HTTP + Testcontainers Keycloak | Cấp, xoay bí mật bọc một lần; saga đối soát khi Keycloak lỗi |
| PH-15 → PH-01 (API-01-063, 064) | Pact HTTP | Chỉ đọc định danh production |
| Backend thử của chủ dịch vụ (chế độ `BACKEND`) | Microcks hoặc WireMock giả lập | Chỉ HTTPS, nằm trong egress, ngắt mạch sau 5 lỗi trong 30 giây (BR-15-018) |
| Hợp đồng OpenAPI, AsyncAPI của PH-15 | Spectral, oasdiff (CI-5), Apicurio BACKWARD | Không phá vỡ trong `v1` |

### 7.3. Kịch bản sẵn có

[`test-case/ph15/gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph15/gherkin/) có 38 tệp. Tiêu biểu: TS-15-01 đồng bộ danh mục từ PH-02, TS-15-05 chi tiết dịch vụ, đường dẫn sử dụng, lộ trình ngừng, TS-15-10 đăng nhập, phiên và hồ sơ, TS-15-15 xoay vòng, thu hồi, hết hạn thông tin xác thực, TS-15-20 lịch sử thử, bộ sưu tập, xuất, TS-15-25 theo dõi thay đổi API và hộp thông báo.

## 8. Bắt đầu phát triển

Phía máy chủ `vn.datahub.connect.portal` (SDD §3.2): `shared/{visibility, tenant, problem, audit, idempotency, outbox, quota, settings}` và các module `catalog`, `content`, `dev`, `delegate`, `try`, `mock` (vai trò `portal-sandbox`), `insight`, `support`, `admin`, `web`. Phía giao diện `apps/dh-portal` (React 19, `@datahub/ui`, không dùng Backstage) và BFF Spring Cloud Gateway nhỏ, tuyến `/bff/*`, `/api/portal/v1/**`.

- Quy tắc: PH-15 không bao giờ ghi trạng thái của PH-01, PH-02; không `dangerouslySetInnerHTML`, không lưu token hay bí mật trong `localStorage`/`sessionStorage` (NFR-15-010); mọi lời gọi ra có thời gian chờ, thử lại giới hạn, ngắt mạch.
- ADR: ADR-001 (Modulith), ADR-006 (Keycloak và OPA), ADR-041 (idempotency), ADR-012 (OpenBao, bí mật bọc một lần).
- Task đầu: `TK-SPEC-15-001`, `TK-SPEC-15-002`, `TK-DB-15-001` đến `TK-DB-15-005`, `TK-BE-15-000` (khung module), `TK-SEC-15-001` (Rego `PERM-15-*`), `TK-BE-15-001` (đồng bộ danh mục), `TK-BE-15-002` (mức hiển thị), `TK-BE-15-025`, `TK-BE-15-027` đến `TK-BE-15-029` (ứng dụng, bí mật), `TK-INT-15-001` (tích hợp PH-02).
- Cổng CI: CI-5 (hợp đồng), ESLint và Playwright cho quy tắc giao diện, ArchUnit cho Modulith.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: bảng aggregate nhóm `Team`, `NotificationSubscription`, `PortalSetting` thành aggregate riêng theo bảng CSDL; SDD §4.1 chỉ vẽ mười hai khối và coi aggregate theo module.
- Giả định wiki: miền con "Hỗ trợ" và nhóm DFD 1.0 theo phân loại chốt của wiki (brief chung), không phải từ SDD PH-15.
- Giả định wiki: tên module `portal` và nhóm module `portal-catalog`, `-content`, `-dev`, `-try`, `-mock`, `-support` của FRS ánh xạ sang gói con ở SDD §3.2; FRS gọi theo sáu thành phần.
- Lệch miền lỗi: quy ước D00-04 §4 dùng `https://datahub.gov.vn/errors/…`; OpenAPI PH-15 ghi máy chủ giả lập `datahub.example.vn`; theo D00-04 khi sinh mã.
- Lệch mã lỗi If-Match: PH-15 dùng `ERR-15-006` (412); D00-04 có lỗi nền `ERR-00-412`.
- Hạng mục bí mật bọc một lần: PH-12 đẩy `wrappingToken`, BFF mở bằng `sys/wrapping/unwrap`; điều kiện đồng bộ với PH-12 §4.8.
- Câu hỏi mở của SDD §13.3 cần theo dõi trước khi chốt PD4.
