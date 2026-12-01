---
trang: bc/PH12
ten: Định danh và phân quyền
phan_he: PH-12
ngu_canh: IdentityAccess
nguon: D02-03-PH12 (FRS), D03-02-PH12 (SDD §2.3, §3.1, §3.2, §4.1, §8.1, §12), D03-03-PH12 (CSDL §1, §1.6), D03-04-PH12 (API §4, §6), ph12/openapi-iam.yaml, ph12/asyncapi-iam.yaml, test-case/ph12/gherkin
cap_nhat: 2026-12-01
---

# PH-12 · Định danh và phân quyền (bounded context `IdentityAccess`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH12-frs-dinh-danh-phan-quyen.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH12-sdd-dinh-danh-phan-quyen.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH12-csdl-dinh-danh-phan-quyen.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH12-api-dinh-danh-phan-quyen.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph12/openapi-iam.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph12/asyncapi-iam.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-12 trả lời hai câu hỏi cho toàn Datahub: "người gọi là ai" (Keycloak) và "người gọi được làm gì" (OPA). Đây là **miền con Chung (generic)**: phần lớn năng lực là sản phẩm có sẵn được cấu hình; phần mô hình miền tự viết chỉ là lớp nghiệp vụ quanh chúng (gán vai trò có phạm vi, tách nhiệm vụ, quyền có thời hạn, danh tính HTTT, vòng đời chính sách). Wiki khuyên: không viết lại thứ Keycloak và OPA đã làm, chỉ giữ cho phần tự viết đúng bất biến.

| Mục | Giá trị |
|---|---|
| Miền con | Chung (generic) |
| Nhóm DFD | 4.0 Nền tảng và vận hành |
| DU | `keycloak` + `opa` + `dh-platform` (SAD §4.1) |
| Module Modulith | `iam`, package `vn.datahub.platform.iam`; thư viện PEP `vn.datahub.common.authz`; bộ mở rộng `vn.datahub.keycloak.spi`; kho Git chính sách `dh-policies` |
| Schema | `ph12_iam` trên `pg-core` (43 bảng); Keycloak giữ dữ liệu đăng nhập ở cụm `pg-iam` riêng |
| Nhóm REST | `/api/iam/v1` và `/api/authz/v1` (quyết định dự phòng); điểm cuối OIDC của Keycloak `/realms/dh-{tenant}/protocol/openid-connect/*` |
| Miền topic | `{tenant}.iam.*` (16 sự kiện) |
| Đợt | PD1 (nền tảng, vai trò, đăng nhập), PD2 (tích hợp cổng), một số FR đánh dấu Đợt 2 (vai trò tùy biến, VNeID, rà soát quyền, client sandbox) |

### Cái nào là sản phẩm có sẵn, cái nào là mô hình tự viết

| Năng lực | Sản phẩm có sẵn (chỉ cấu hình) | Tự viết |
|---|---|---|
| Đăng nhập, mật khẩu, MFA (TOTP, WebAuthn), phiên, khóa ký, SAML, LDAP, token | Keycloak 26: realm `dh-{tenant}`, cấu hình bằng `keycloak-config-cli` theo GitOps (BR-12-038, FR-12-042) | `dh-keycloak-spi` chỉ có hai điểm mở rộng: `KafkaEventListenerProviderFactory` (phát EVT-12-16) và `UniformLoginFormAuthenticatorFactory` (BR-12-017) |
| Quyết định ủy quyền | OPA làm PDP, Rego làm ngôn ngữ chính sách | Chính sách gốc `dh.authz.*`, thư viện PEP, bộ sinh dữ liệu vai trò–quyền từ ma trận D02-08, vòng đời chính sách và gói ký |
| Danh tính người dùng | Keycloak giữ thông tin đăng nhập | Bản chiếu `UserAccount`, gán vai trò có phạm vi và thời hạn, tách nhiệm vụ, quyền có thời hạn, rà soát quyền |
| Danh tính máy | Keycloak giữ client OAuth | `Client`, `ClientScope` (scope sinh từ nguồn đã duyệt), chứng thư, bí mật bọc một lần qua OpenBao |
| Nhật ký quyết định | Loki (bộ LGTM của PH-13) | Ghi vết và tra cứu `DecisionQueryService` (LogQL) |

Ba thực thể logic không có bảng trong `ph12_iam`: yếu tố xác thực (EN-12-06) và phiên (EN-12-07) ở Keycloak, bản ghi quyết định (EN-12-15) ở Loki và chuỗi kiểm toán PH-13 (CSDL §1.6).

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Realm | `Realm`, `realm_state` | Không gian định danh Keycloak của một tenant, tên `dh-{mã tenant}`; riêng nền tảng là `dh-platform` | Tenant của PH-20 (realm chỉ là phần định danh) |
| Người dùng | `UserAccount` | Bản chiếu nghiệp vụ của tài khoản người; không xóa vật lý, kết thúc là `DISABLED` (BR-12-035) | Bản ghi người dùng trong Keycloak |
| Gán vai trò | `RoleAssignment` | Vai trò chuẩn gắn cho người, có phạm vi `TENANT`, `ORG`, `WORKSPACE` và thời hạn | Nhóm (vai trò không gán cho nhóm, BR-12-039) |
| Tách nhiệm vụ (SoD) | `SodGuard`, `SodException`, `sod_pair` | Cặp vai trò xung đột bị chặn trừ ngoại lệ có thời hạn (BR-12-030) | Bốn mắt của PH-11 |
| Quyền có thời hạn | `PrivilegedGrant` | Quyền cao tạm thời, tối đa 4 giờ, có người duyệt thứ hai (BR-12-032) | Ủy quyền việc của PH-11 |
| Client | `Client`, `client_credential` | Danh tính OAuth của một HTTT hay ứng dụng sandbox | Ứng dụng của nhà phát triển (`app` của PH-15) |
| Scope | `ClientScope` | Phạm vi quyền của client, dạng `api:…`, `topic:…`; do nguồn đã duyệt sinh ra (BR-12-025) | Quyền `PERM-*` của người dùng |
| PEP, PDP | `DhAuthorizationManager`, OPA | Điểm thực thi (APISIX, thư viện PEP trong DU) và điểm quyết định (OPA) | Bộ lọc API của PH-03 |
| Chính sách | `Policy`, `PolicyVersion` | Một mã chính sách Rego và các phiên bản của nó | Quyền chức năng trong ma trận D02-08 |
| Gói chính sách | `BundleRelease` | Tập Rego và dữ liệu đã ký, OPA chỉ nạp gói có chữ ký hợp lệ (BR-12-010) | Tệp cấu hình thường |
| Chạy khô | `DryRunService` | Đánh giá chính sách mới trên yêu cầu thật gần đây mà không áp dụng (FR-12-053) | Chạy kiểm thử ca mẫu |
| Danh sách chặn | `RevocationEntry` | `SUB`, `CLIENT`, `JTI` bị thu hồi, APISIX từ chối ngay (≤ 60 giây, BR-12-028) | Hết hạn token tự nhiên |
| Mặt nạ trường | `FieldMask` | Danh sách trường bên gọi được xem và chế độ xem (FR-12-047) | Che dữ liệu của PH-09 |
| Step-up | `acr`, `auth_time` | Xác thực lại mức cao khi lần cuối quá 5 phút (BR-12-016) | MFA lúc đăng nhập |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 nêu bảy aggregate; bảng dưới theo đó. `RoleAssignment`, `SodException` nằm trong ranh giới `UserAccount` vì bất biến tách nhiệm vụ phải kiểm trên toàn bộ tập vai trò của một người trong một giao dịch.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `UserAccount` | `user_account` (EN-12-01), `RoleAssignment` (EN-12-02), `SodException` (EN-12-03), `org_group_member` (EN-12-04) | BR-12-030 (không giữ cặp xung đột), BR-12-031, BR-12-033 (không tự thao tác trên mình, tối thiểu hai `TENANT_ADMIN`), BR-12-035, BR-12-037 | `version` + `If-Match`, lỗi ERR-12-044 (412); khóa hàng `FOR UPDATE` khi đếm `TENANT_ADMIN`; trigger `tg_role_assignment_sod` |
| `Client` | `client` và `client_credential` (EN-12-08), `ClientScope` (EN-12-09) | BR-12-024 (một client mỗi HTTT, phương thức không thấp hơn mức hợp đồng), BR-12-025, BR-12-023 | `UNIQUE (tenant_id, system_code)`; mã client đã `REVOKED` không dùng lại |
| `Policy` | `policy`, `PolicyVersion` (EN-12-12), `policy_test_case`, `policy_test_run` (EN-12-13), `policy_dryrun_report` | BR-12-007, 008, 009, 010, 011 | Chỉ mục duy nhất từng phần `WHERE state = 'PUBLISHED'`; trigger `tg_policy_version_guard`; kèm `contentHash` |
| `BundleRelease` | `bundle_release`, `bundle_ack` (EN-12-14) | BR-12-010 (gói ký), BR-12-036 (hiệu lực ≤ 60 giây) | Theo `bundleRevision` |
| `PrivilegedGrant` | `privileged_grant` (EN-12-11) | BR-12-032, BR-12-003 (ngoại lệ liên tenant duy nhất) | `version`; OPA kiểm hạn ở mọi quyết định |
| `RecertCampaign` | `recert_campaign`, `recert_item` (EN-12-17) | BR-12-044 | Một chiến dịch mở cho mỗi (loại, phạm vi), ERR-12-031 |
| `RevocationEntry` | `revocation_entry` (EN-12-19) | BR-12-028, BR-12-026 | Ghi trước khi chạm Keycloak với `block_all = true`, rồi hạ cờ và đặt hạn 330 giây |
| `Realm` | `realm_state`, `realm_provision_step` (EN-12-20) | BR-12-038 (GitOps là đường ghi duy nhất) | Một realm mỗi tenant; saga tạo realm có bước và bù trừ |
| `Federation` và định danh ngoài | `federation`, `saml_client`, `vneid_link` (EN-12-18) | BR-12-029 (không tự tạo tài khoản từ VNeID, LDAP không tự gán vai trò đặc quyền), BR-12-045 | Một định danh một tài khoản, ERR-12-034 |
| `ServiceAccount` | `service_account` (EN-12-10) | BR-12-014 (không dùng chung), xoay khóa 90 ngày | Ở tenant `PLATFORM`, `private_key_jwt` ký bằng OpenBao transit |
| `OrgGroup` | `org_group` (EN-12-04), `ltree` | BR-12-039 (cây, không vòng) | `CycleChecker`, ERR-12-012 |
| `CustomRole` (Đợt 2) | `custom_role`, `custom_role_permission` (EN-12-05) | BR-12-007, BR-12-008; mã phải có tiền tố `CUSTOM_` | Tenant `PLATFORM` không có vai trò tùy biến |
| `Alert` | `alert` (EN-12-16), `alert_ack` | Quy tắc AN-01…09 | Khử trùng `AlertDeduplicator` |

Ba bảng ngoài danh mục EN: `sod_pair` (cặp xung đột sinh từ D02-08 §4), `legacy_role_map` (ánh xạ vai trò hệ cũ), `shedlock` (khóa tác vụ nền).

```mermaid
classDiagram
  class UserAccount
  class RoleAssignment
  class SodException
  class PrivilegedGrant
  class Client
  class ClientScope
  class Policy
  class PolicyVersion
  class BundleRelease
  class RevocationEntry
  class Realm
  UserAccount "1" --> "*" RoleAssignment
  UserAccount "1" --> "*" SodException
  UserAccount "1" --> "*" PrivilegedGrant
  Client "1" --> "*" ClientScope
  Policy "1" --> "*" PolicyVersion
  PolicyVersion "*" --> "1" BundleRelease : nằm trong
  RevocationEntry ..> UserAccount : value là sub
  RevocationEntry ..> Client : value là azp
```

Ba nhóm gần như độc lập: nhóm người dùng, nhóm danh tính máy và nhóm chính sách; chúng chỉ gặp nhau ở gói chính sách, nơi `PolicyDataGenerator` đọc cả ba nhóm để dựng dữ liệu cho OPA (SDD §4.12). Tham chiếu chéo giữa aggregate dùng ID, `RevocationEntry` chỉ giữ giá trị chuỗi.

### 3.2. Vòng đời

Vòng đời chính sách (SDD §8.1, dòng `PolicyVersion`):

```mermaid
stateDiagram-v2
  [*] --> DRAFT
  DRAFT --> PENDING_REVIEW : submit (kiểm thử đạt, chạy khô đúng contentHash)
  PENDING_REVIEW --> CHANGES_REQUESTED : reject
  CHANGES_REQUESTED --> DRAFT : sửa
  PENDING_REVIEW --> APPROVED : approve (bốn mắt)
  APPROVED --> PUBLISHED : OPA đầu tiên xác nhận bundleRevision
  PUBLISHED --> SUPERSEDED : phiên bản mới cùng mã phát hành
  PUBLISHED --> REVOKED : thu hồi hoặc quay lui
  DRAFT --> DISCARDED : bỏ
```

Chính sách gốc `is_root` không thu hồi được (ERR-12-027); sửa nội dung bản nháp làm mất hiệu lực kết quả kiểm thử và chạy khô cũ.

Vòng đời tài khoản người dùng (SDD §8.1, dòng `UserAccount`):

```mermaid
stateDiagram-v2
  [*] --> PENDING_ACTIVATION : tạo
  PENDING_ACTIVATION --> ACTIVE : kích hoạt trong 24 giờ
  PENDING_ACTIVATION --> DISABLED : quá 30 ngày
  ACTIVE --> LOCKED : 5 lần sai liên tiếp
  LOCKED --> ACTIVE : hết 15 phút hoặc TA, SO mở khóa
  LOCKED --> BLOCKED : 3 lần khóa tạm trong 24 giờ
  BLOCKED --> ACTIVE : TA hoặc SO khác người bị khóa
  ACTIVE --> DISABLED : vô hiệu hoặc không hoạt động
  DISABLED --> ACTIVE : kích hoạt lại, đặt mật khẩu mới
```

Máy trạng thái của `Client` (`PROVISIONING → ENABLED | FAILED`, `ENABLED ⇄ SUSPENDED`, `→ REVOKED` vĩnh viễn), `PrivilegedGrant` (`REQUESTED → ACTIVE → EXPIRED | REVOKED`), `Realm` (`PROVISIONING → ACTIVE → SUSPENDED | READ_ONLY → DELETED`) ở SDD §8.1.

### 3.3. Value object và kiểu chuẩn

| VO | Ghi chú |
|---|---|
| `ScopeType` (`TENANT`, `ORG`, `WORKSPACE`), `scopeRef` | Phạm vi của một gán vai trò; `ORG` hiểu là mọi nhóm có `path <@` đơn vị |
| `ScopeSource` và scope | Nguồn duyệt chỉ sinh đúng loại của mình: PH-02 `api:`, PH-09 `purpose:`, PH-10 `topic:`, PH-07 `rdm:`, PH-19 `payment:`; `iam:` và `event:` là nội bộ (CSDL, bảng `client_scope`) |
| `AuthMethod`, `ContractLevel` | Mức Hạn chế trở lên bắt buộc mTLS hoặc `private_key_jwt`, mức Nhạy cảm bắt buộc mTLS (BR-12-024); phân loại theo DD-08 |
| `DecisionRequest`, `DecisionResult`, `Obligation`, `FieldMask`, `Reason` | Hợp đồng PEP và OPA, dùng chung cho thư viện Java, plugin Lua của APISIX và Rego (SDD §3.4) |
| `contentHash`, `bundleRevision`, `digest` | Chốt tính toàn vẹn của chính sách và gói |
| `ltree` `path` | Cây đơn vị tổ chức, kế thừa phạm vi xuống nhóm con |
| `SecretValue` | Không bao giờ vào log; ArchUnit cấm (SDD §12) |

Kiểu chuẩn T-* của D00-01 §5 dùng cho mã tenant, thời điểm trong hợp đồng.

## 4. Hành vi

### 4.1. Lệnh

Đường dẫn dưới `/api/iam/v1` (trừ khi nêu khác).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo tài khoản | API-12-003 `POST /users` | `UserAccount` | Đơn vị còn hiệu lực (PH-07), miền thư | EVT-12-01 | ERR-12-002, 004, 005 |
| Khóa, mở khóa, vô hiệu, kích hoạt lại | API-12-005 `:lock`, 006 `:unlock`, 007 `:disable`, 008 `:enable` | `UserAccount` | BR-12-033, BR-12-035 | EVT-12-02 | ERR-12-006, 013, 046 |
| Đặt lại yếu tố thứ hai | API-12-015 `:reset-mfa` | `UserAccount` | BR-12-034 (cấp trên một bậc) | EVT-12-04 | ERR-12-017, 013 |
| Thu hồi truy cập tức thời | API-12-018 `:revoke-access` | `RevocationEntry` | BR-12-028 (không tự thu hồi mình) | EVT-12-05 | ERR-12-013, 014, 038 |
| Gán vai trò | API-12-026 `POST /role-assignments` | `UserAccount` | BR-12-030, 031, 037 | EVT-12-03 | ERR-12-009, 010 |
| Đề nghị, duyệt ngoại lệ SoD | API-12-029 `POST /sod-exceptions`, API-12-030 `:decide` | `UserAccount` | BR-12-030 (tối đa 90 ngày) | EVT-12-12 | ERR-12-008, 027 |
| Đề nghị, duyệt quyền có thời hạn | API-12-036 `POST /privileged-grants`, API-12-038 `:approve` | `PrivilegedGrant` | BR-12-032 | EVT-12-11 | ERR-12-008, 030 |
| Cấp client cho HTTT | API-12-058 `POST /clients` | `Client` | BR-12-024, 025 | EVT-12-06 | ERR-12-018, 019, 022 |
| Tạm ngừng, tiếp tục, thu hồi client | API-12-060 `:suspend`, 061 `:resume`, 062 `:revoke` | `Client` | Trạng thái cho phép | EVT-12-07 | ERR-12-020 |
| Đăng ký chứng thư, khóa công khai | API-12-064, API-12-065 | `Client` | BR-12-024 | EVT-12-08 | ERR-12-021, 022 |
| Xoay bí mật client | API-12-066 `…/credentials/secret:rotate` | `Client` | BR-12-023 (bọc một lần OpenBao) | EVT-12-08 | ERR-12-023, 039 |
| Ghi đè scope theo nguồn | API-12-068 `PUT /clients/{clientId}/scopes` | `Client` | BR-12-025 | EVT-12-08 | ERR-12-019 |
| Gửi duyệt chính sách | API-12-096 `…/versions/{versionNo}:submit` | `PolicyVersion` | BR-12-009 | không (đã có kiểm toán) | ERR-12-025, 026 |
| Duyệt, phát hành chính sách | API-12-097 `:approve` | `PolicyVersion` | BR-12-008, 011 | EVT-12-09 | ERR-12-008, 027, 029 |
| Thu hồi chính sách, quay lui gói | API-12-099 `:revoke`, API-12-100 `POST /policy-bundles:rollback` | `PolicyVersion`, `BundleRelease` | Không thu hồi chính sách gốc | EVT-12-10 | ERR-12-027 |
| Khởi tạo, tạm ngừng, khôi phục realm | API-12-080 `POST /realms`, API-12-084 `:suspend`, API-12-085 `:resume` | `Realm` | BR-12-038 | EVT-12-13 | ERR-12-041, 042 |
| Chuyển định danh khi sáp nhập | API-12-045 `:plan`, API-12-046 `:execute` | `Realm`, `UserAccount` | Tenant ở trạng thái cho phép | EVT-12-13 | ERR-12-041 |
| Quyết định ủy quyền | API-12-086 `POST /decide`, API-12-087 `/decide:batch` (≤ 100) | không đổi trạng thái | BR-12-001, 002, 003, 006 | ghi vết quyết định (Loki) | ERR-12-007 |
| Đóng chiến dịch rà soát | API-12-044 `:close` | `RecertCampaign` | BR-12-044 | EVT-12-15 | ERR-12-031 |

Danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

### 4.2. Truy vấn và mô hình đọc

- Quyền hiệu lực của người dùng (FR-12-016): `EffectivePermissionService` ghép vai trò chuẩn nạp từ `roles.json` (sinh từ D02-08), vai trò tùy biến và quyền có thời hạn.
- Danh bạ người dùng cho phân hệ khác: `GET /directory/users` (scope `iam:directory-read`), chỉ trả mã, tên hiển thị, đơn vị, chức danh, trạng thái (BR-12-042).
- Danh sách chặn: `GET /revocations` (scope `iam:revocation-read`), APISIX và thư viện PEP kéo và nghe EVT-12-05 (`BlocklistCache`).
- Tra nhật ký quyết định: `DecisionQueryService` truy vấn Loki bằng LogQL (FR-12-058).
- Bộ đệm quyết định `DecisionCache`: không đệm tài nguyên mức Nhạy cảm hay nghĩa vụ `STEPUP`, khóa đệm chứa `bundleRevision`, quyết định từ chối đệm tối đa 10 giây (BR-12-012).
- Đối tượng của tenant hoặc tổ chức khác trả `404` cùng thân như không tồn tại (BR-12-041).

### 4.3. Sự kiện miền

Phát qua outbox từ `dh-platform` (khóa theo cột), trừ EVT-12-16 do Keycloak SPI phát. Lưu giữ 7 ngày, 3 phân vùng (EVT-12-16: 3 ngày, 6 phân vùng).

| EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-12-01 | `{tenant}.iam.user.created.v1` | Tạo tài khoản | `userId` | PH-13, bản chiếu `ph12_iam` |
| EVT-12-02 | `{tenant}.iam.user.state-changed.v1` | Đổi trạng thái tài khoản | `userId` | PH-13 |
| EVT-12-03 | `{tenant}.iam.user.role-changed.v1` | Gán, gỡ vai trò | `userId` | Bộ ghi chính sách (FR-12-051), PH-13 |
| EVT-12-04 | `{tenant}.iam.user.credential-changed.v1` | Đổi mật khẩu, yếu tố | `userId` | PH-13 |
| EVT-12-05 | `{tenant}.iam.access.revoked.v1` | Thu hồi truy cập | `tenantCode` | DU qua thư viện PEP, PH-13 |
| EVT-12-06 | `{tenant}.iam.client.provisioned.v1` | Cấp client | `clientId` | PH-01, PH-03, PH-13 |
| EVT-12-07 | `{tenant}.iam.client.state-changed.v1` | Đổi trạng thái client | `clientId` | PH-01, PH-03, PH-13 |
| EVT-12-08 | `{tenant}.iam.client.credential-changed.v1` | Đổi chứng thư, bí mật, scope | `clientId` hoặc `accountCode` | PH-03 (dấu vân tay), bộ ghi chính sách, PH-13 |
| EVT-12-09 | `{tenant}.iam.policy.published.v1` | Phát hành chính sách | `policyCode` | DU (xóa bộ đệm), PH-13 |
| EVT-12-10 | `{tenant}.iam.policy.revoked.v1` | Thu hồi chính sách | `policyCode` | DU, PH-13 |
| EVT-12-11 | `{tenant}.iam.grant.state-changed.v1` | Đổi trạng thái quyền có thời hạn | `grantId` | PH-13, thông báo quản trị tỉnh bị truy cập |
| EVT-12-12 | `{tenant}.iam.sod.exception-changed.v1` | Đổi trạng thái ngoại lệ SoD | `exceptionId` | PH-13 |
| EVT-12-13 | `{tenant}.iam.realm.changed.v1` | Realm đổi trạng thái | `tenantCode` | PH-20, PH-13 |
| EVT-12-14 | `{tenant}.iam.alert.raised.v1` | Cảnh báo an ninh AN-01…09 | `alertId` | PH-13, kênh thông báo của SO |
| EVT-12-15 | `{tenant}.iam.recert.completed.v1` | Đóng chiến dịch rà soát | `tenantCode` | PH-13 |
| EVT-12-16 | `{tenant}.iam.auth.event-recorded.v1` | Sự kiện xác thực trong Keycloak | `userId` hoặc `clientId` | PH-13, bộ phát hiện bất thường |

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| EVT-12-16 (đăng nhập sai nhiều lần) | Đặt `LOCKED` rồi `BLOCKED` ở bản chiếu; có thể mở cảnh báo | Đặt `SET LOCAL ph12.ta_floor_exception` khi khóa do sự cố ATTT; chống trùng `ce_id` |
| EVT-12-03, EVT-12-08 (của chính PH-12) | `PolicyDataGenerator` sinh lại dữ liệu vai trò–quyền, dựng gói, ký bằng OpenBao transit | Hạ quyền hiệu lực ở OPA ≤ 60 giây (BR-12-036) |
| EVT-01-xx do PH-01 phát khi HTTT được duyệt (qua `ClientProvisioningApi`) | Tạo client (saga có bù trừ) | Giả định wiki: PH-01 gọi REST đồng bộ theo SDD §2.3 chứ không nghe sự kiện |
| Sự kiện nguồn scope của PH-02, 07, 09, 10, 19 | `ScopeSynchronizer` thay scope theo nguồn | Mỗi nguồn chỉ đặt loại scope của mình (BR-12-025) |
| EVT-20-04, EVT-20-11 của PH-20 | Tạo, tạm ngừng, khôi phục realm | Qua saga, scope `iam:realm-provision` |

## 5. Quan hệ ngữ cảnh

PH-12 là **thượng nguồn của gần như mọi BC** nhưng giữ vai trò dịch vụ chung (Open Host Service), không phụ thuộc ngược vào miền nghiệp vụ.

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| Mọi PH (DU) | Hạ nguồn dùng PH-12 | Open Host Service + Published Language | Thư viện PEP `vn.datahub.common.authz`, hợp đồng `input` dùng chung | Fail-closed khi OPA lỗi (BR-12-006); mỗi DU chỉ hiện thực SPI `ResourceResolver` |
| [PH-03 Cổng API](PH03-cong-api.md) | Hạ nguồn | Open Host Service | Plugin `dh-authz`, `GET /revocations` | PEP tại APISIX, danh sách chặn |
| [PH-01 Kết nạp HTTT](PH01-ket-nap-httt.md) | Hạ nguồn | Customer–Supplier | API-12-058…062, 064, 068 | Saga có bù trừ |
| [PH-02](PH02-danh-muc-dich-vu.md), [PH-09](PH09-quyen-rieng-tu.md), [PH-10](PH10-su-kien.md), [PH-07](PH07-danh-muc.md), [PH-19](PH19-thanh-toan.md) | Thượng nguồn của scope | Conformist (PH-12 theo nguồn duyệt) | Sự kiện nguồn, REST có đệm | Sinh scope; PH-07 còn cấp cây đơn vị cho phạm vi `ORG` (đệm 24 giờ) |
| [PH-11 Quy trình](PH11-quy-trinh.md) | Hạ nguồn | Customer–Supplier | `PERM-11-*`, nhóm, đơn vị | PH-12 cũng đẩy việc duyệt vào hộp việc chung |
| [PH-13 Giám sát và kiểm toán](PH13-giam-sat-kiem-toan.md) | Hạ nguồn | Published Language | EVT-12-*, nhật ký quyết định ở Loki | Khối kiểm toán chuỗi băm |
| [PH-15 Cổng nhà phát triển](PH15-cong-nha-phat-trien.md) | Hạ nguồn | Customer–Supplier | API-12-063 (client sandbox, Đợt 2) | Scope `iam:dev-client` |
| [PH-20 Quản trị tenant](PH20-quan-tri-tenant.md) | Hạ nguồn | Customer–Supplier | API-12-045, 046, 080…085, EVT-12-13 | Saga tạo realm ≤ 5 phút |
| [PH-18 Vận hành](PH18-van-hanh.md) | Thượng nguồn | Conformist | `ParameterApi` (đệm 60 giây) | Tham số `12.*` và hạn mức `maxUsers` |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- OpenAPI: [`openapi-iam.yaml`](../../../datahub-docs/03-thiet-ke/api/ph12/openapi-iam.yaml), nhóm `/api/iam/v1`, `/api/authz/v1`; điểm cuối OIDC của Keycloak được mô tả (API-12-074, 076, 077).
- AsyncAPI: [`asyncapi-iam.yaml`](../../../datahub-docs/03-thiet-ke/api/ph12/asyncapi-iam.yaml), 16 sự kiện.
- ERR: `ERR-12-001…047`; mã `ERR-12-044` (412) cho `If-Match` lệch và `ERR-12-045` (422) cho `Idempotency-Key` dùng với thân khác là mã riêng của PH-12.
- Quy tắc riêng: lệnh từ API mang `If-Match`; lệnh hệ thống thử lại tối đa 3 lần khi xung đột. Quyết định ủy quyền dùng hợp đồng PEP, thời gian chờ 50 ms, không thử lại. Tenant lấy từ token đã xác minh (BR-12-004). Bí mật client không bao giờ có trong phản hồi API, log hay CSDL quản trị (BR-12-023).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Định danh và phân quyền (mức aggregate)

  @BR-12-030 @FR-12-013
  Kịch bản: Chặn cặp vai trò xung đột
    Biết người dùng `u.t68.07` ở tenant T68 đang giữ vai trò `PLATFORM_AUDITOR` xung đột với vai trò sắp gán
    Khi `ta.t68.01` gọi `POST /role-assignments` gán vai trò thứ hai
    Thì trả 409 ERR-12-009 và không phát EVT-12-03

  @BR-12-033 @FR-12-005
  Kịch bản: Không còn dưới hai quản trị tỉnh
    Biết tenant T90 đã kích hoạt chỉ có hai `TENANT_ADMIN` hiệu lực
    Khi một quản trị gọi `:disable` quản trị kia
    Thì trả 409 ERR-12-046 và tài khoản vẫn `ACTIVE`

  @BR-12-008 @BR-12-009 @FR-12-054
  Kịch bản: Chính sách phải chạy khô đúng nội dung trước khi gửi duyệt
    Biết phiên bản chính sách `DRAFT` đã có ca kiểm thử đạt nhưng nội dung vừa sửa
    Khi người soạn gọi `:submit`
    Thì trả 409 ERR-12-026

  @BR-12-032 @FR-12-017
  Kịch bản: Quyền có thời hạn không quá 4 giờ
    Biết nhân sự nền tảng đề nghị truy cập tenant T91
    Khi đề nghị thời hạn 6 giờ kèm mã phiếu
    Thì trả 422 ERR-12-030

  @BR-12-024 @FR-12-030
  Kịch bản: Hợp đồng mức Nhạy cảm bắt buộc mTLS
    Biết HTTT `HTTT-T90-01` có hợp đồng mức Nhạy cảm
    Khi cấp client với `client_secret`
    Thì trả 422 ERR-12-022

  @BR-12-028 @FR-12-040
  Kịch bản: Thu hồi truy cập có hiệu lực tại cổng trong 60 giây
    Biết client `c-t90-01` còn token chưa hết hạn
    Khi gọi `:revoke-access` kèm lý do
    Thì `RevocationEntry` ghi trước khi chạm Keycloak và phát EVT-12-05
    Và gọi qua cổng bằng token cũ nhận 401 trong 60 giây
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| DU bất kỳ (thư viện PEP) → OPA | Bộ fixture chung `contract/authz/*.json` cho Java, plugin Lua APISIX và Rego | Ba nơi dựng cùng một `input` |
| PH-01 → PH-12 (`ClientProvisioningApi`) | Pact HTTP (cặp rủi ro cao) | Tạo, sửa scope, tạm ngừng, thu hồi khớp API-12-058…068 |
| PH-12 → PH-13, PH-03, PH-01 (EVT-12-*) | Apicurio BACKWARD + Spectral, oasdiff (CI-5) | Chỉ thêm trường tùy chọn |
| PH-12 → Keycloak (`KeycloakGateway`) | Testcontainers Keycloak 26 áp mẫu realm bằng chính `keycloak-config-cli` | Không có sai lệch cấu hình |
| Chính sách Rego | `opa test` độ phủ ≥ 90%, thử đột biến xóa từng luật `deny` | Ít nhất một ca âm thất bại mỗi lần xóa |

### 7.3. Kịch bản sẵn có

[`test-case/ph12/gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph12/gherkin/) có 38 tệp. Tiêu biểu: TS-12-01 danh sách, chi tiết, danh bạ người dùng; TS-12-05 nhập hàng loạt; TS-12-10 vai trò tùy biến (Đợt 2); TS-12-15 chống dò mật khẩu và khóa tài khoản; TS-12-20 quản lý phiên.

## 8. Bắt đầu phát triển

Module `iam` chia gói theo năng lực (SDD §3.1): `api`, `web`, `internal/{keycloak, user, role, assignment, group, grant, recert, federation, client, token, revocation, realm, policy, bundle, runner, audit, alert, report, directory, settings}`, `events`.

- Quy tắc cứng: chỉ `internal/keycloak` được import `keycloak-admin-client`; ArchUnit cấm `org.keycloak.*` ở nơi khác. Module `iam` chỉ phụ thuộc `tenant`, `settings`, `audit` qua `api`.
- Ba sản phẩm mã ngoài module: thư viện PEP `vn.datahub.common.authz` (vỏ Spring và Quarkus, cho `dh-runtime` theo ADR-002), `dh-keycloak-spi`, kho `dh-policies` (`rego/base`, `rego/tenants/{tenant}`, `data/permissions.json` sinh từ D02-08 bằng CI, không sửa tay).
- ADR: ADR-006 (Keycloak và OPA), ADR-068 (kho Git chính sách), ADR-069 (bốn mắt cho chính sách và vai trò tùy biến), ADR-012 (OpenBao), ADR-031, ADR-041, ADR-042.
- Task đầu: `TK-SPEC-12-001`, `TK-SPEC-12-002`, `TK-DB-12-001` đến `TK-DB-12-009`, `TK-BE-12-000` (khung module), `TK-SEC-12-001` (Rego `PERM-12-*`), rồi `TK-BE-12-001` trở đi; `TK-INT-12-001` (tích hợp PH-03 thu hồi tức thời); vận hành `TK-OPS-12-001`.
- Cổng CI: CI-5 (hợp đồng), kiểm kiến trúc ArchUnit, `opa test`; phân quyền dương, âm của mọi PH chạy trên OPA thật nạp gói sinh từ D02-08 (D05-01 §7).

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: bảng aggregate gộp `Federation`, `ServiceAccount`, `OrgGroup`, `CustomRole`, `Alert` thành aggregate riêng theo bảng CSDL; SDD §4.1 chỉ vẽ bảy aggregate (`UserAccount`, `Client`, `Policy`, `PrivilegedGrant`, `Realm`, `RecertCampaign`, `RevocationEntry`).
- Giả định wiki: PH-01 khởi tạo client bằng REST đồng bộ (SDD §2.3), không nghe sự kiện; EVT-01 chỉ nêu nếu D03-04-PH01 xác nhận.
- Lệch lỗi If-Match: D03-04-PH12 §6 dùng `ERR-12-044` (HTTP 412), còn quy ước D00-04 §4 liệt kê lỗi nền `ERR-00-412`; PH-11 dùng 409 `ERR-11-004` cho cùng tình huống. Theo hợp đồng từng PH.
- Lệch số thực thể: FRS có 20 EN-12 nhưng CSDL có 43 bảng (17 thực thể có bảng, 3 ở Keycloak và Loki).
- Quyết định đã chốt Q403 (27/11/2026): tối thiểu hai `TENANT_ADMIN` hiệu lực mỗi tenant (BR-12-033).
- Điểm Đợt 2 cần tách task: vai trò tùy biến (FR-12-015), VNeID (FR-12-028), rà soát quyền (FR-12-018), client sandbox (FR-12-032).
