---
trang: bc/PH01
ten: Kết nạp hệ thống thông tin
phan_he: PH-01
ngu_canh: Onboarding
nguon: D02-03-PH01 (FRS, BR, FR, EVT, ERR), D03-02-PH01 (SDD §2.3, §3.1, §4.1, §4.6, §4.10, §4.11, §8.1, §12, §13), D03-03-PH01 (CSDL §3), D03-04-PH01, openapi-onboarding.yaml, asyncapi-onboarding.yaml, D03-01 §7.3, D04-03-01
cap_nhat: 2026-12-01
---

# PH-01 · Kết nạp hệ thống thông tin (bounded context `Onboarding`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH01-frs-ket-nap-httt.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH01-sdd-ket-nap-httt.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH01-csdl-ket-nap-httt.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH01-api-ket-nap-httt.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph01/openapi-onboarding.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph01/asyncapi-onboarding.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-01 giữ hồ sơ của mọi hệ thống thông tin (HTTT) kết nối vào Datahub, từ lúc nháp, thẩm định, phê duyệt, cấp định danh SANDBOX, kiểm thử, kích hoạt PRODUCTION cho tới tạm ngừng, thu hồi và chấm dứt. Phân hệ là nguồn duy nhất về trạng thái HTTT và về trần phạm vi khai thác; các phân hệ khác (PH-02, PH-03, PH-04, PH-05, PH-10) chỉ giữ bản sao đọc. PH-01 nằm ở mặt phẳng điều khiển, không nằm trên đường gọi API: khi `dh-connect` ngừng, HTTT đã kết nạp vẫn gọi được (NFR-01-007, ADR-013).

| Mục | Giá trị |
|---|---|
| Miền con | Lõi |
| Nhóm DFD | 1.0 Kết nối và API |
| Đơn vị triển khai (DU) | `dh-connect` |
| Module Modulith, package | `onboarding`, `vn.datahub.connect.onboarding` |
| Schema | `ph01_onboarding` trên cụm `pg-core` (RLS theo `tenant_id`, ADR-003) |
| Nhóm REST | `/api/onboarding/v1` (người dùng qua BFF console; `/internal/*` cho token dịch vụ) |
| Miền topic | `{tenant}.connect.*` (EVT-01-01…15) |
| Đợt | Đợt 1 (MVP) cho phần lõi; Đợt 2 cho FR-01-036, 044, 047, 051 và đánh giá Flowable (SDD §13.1) |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| HTTT thành viên, hồ sơ kết nạp | `MemberSystem` (`member_system`, DD-03) | Cùng một thực thể; phân biệt bằng `status`. Thay Application của APIM và publisher, subscriber của Hub cũ | `ServiceApi` của PH-02 (dịch vụ do HTTT công bố) |
| Mã HTTT | `code` / `systemCode` | Mã bất biến, duy nhất trong tenant, không dùng lại (BR-01-018) | `tenantId` |
| Đầu mối | `Contact` (`BUSINESS`, `TECHNICAL`, `SECURITY`) | Người của cơ quan chủ quản được liên hệ (DD-04) | Tài khoản người dùng của PH-12 |
| Nhu cầu khai thác | `DataDemand` (`CONSUME` hoặc cung cấp) | Một mục dữ liệu HTTT đề nghị khai thác, kèm căn cứ pháp lý | Đăng ký sử dụng API của PH-02 |
| Trần phạm vi | `ScopeCeiling` | Tập nhu cầu đã được chấp thuận hoặc thu hẹp; giới hạn trên của mọi scope (BR-01-003) | Hạn mức lượt gọi (quota) của PH-03 |
| Định danh ứng dụng | `AppCredential` (DD-05) | Client OAuth, khóa công khai, chứng thư; chỉ lưu `secret_ref`, dấu vân tay, băm (BR-01-007) | Client trong Keycloak (PH-12) |
| Môi trường | `Environment` = `SANDBOX`, `PRODUCTION` | SANDBOX chỉ dữ liệu giả (BR-01-034) | Hồ sơ hạ tầng `HT-A`, `HT-B` |
| Bàn giao một lần | `Handover` | Liên kết mở đúng một lần, hết hạn 24 giờ, qua đầu mối `TECHNICAL` (BR-01-005, 006) | Gửi bí mật qua thư (bị cấm) |
| Saga cấp định danh | `ProvisioningSaga`, `SagaStep` | Chuỗi bước `RECORD`, `CLIENT`, `CONSUMER`, `FINALIZE`, `HANDOVER` có bù trừ | Quy trình Flowable của PH-11 |
| Cắt quyền | `EnforcementTask` | Bốn việc có thứ tự để cổng từ chối HTTT trong 60 giây (BR-01-023) | Xóa hồ sơ (không xóa cứng, BR-01-011) |
| Thao tác khẩn | `EmergencyAction` | Cán bộ ATTT tạm ngừng hoặc thu hồi ngay, TA xác nhận trong 24 giờ (BR-01-010) | Tạm ngừng thường `suspend` |
| Bốn mắt | (kiểm trong aggregate) | Người đề nghị khác người duyệt (BR-01-017, FR-00-071) | Phân quyền RBAC |
| Kỳ rà soát quyền | `AccessReviewCycle`, `AccessReviewItem` | Rà soát mọi HTTT `ACTIVE` ít nhất 6 tháng một lần (BR-01-014) | Báo cáo chỉ tiêu của PH-16 |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt bảy aggregate. Mỗi giao dịch khóa đúng một aggregate; các aggregate tham chiếu nhau bằng `systemCode` hoặc ID.

| Aggregate (gốc) | Thực thể, VO bên trong (mã EN) | Bất biến (BR, ERR) | Ranh giới nhất quán |
|---|---|---|---|
| `MemberSystem` (EN-01-01) | `TechnicalProfile` (EN-01-02), `DataDemand` (EN-01-03), `Contact` (EN-01-05), `ReviewStep` (EN-01-07), `Attachment` (EN-01-06), lịch sử `state_history` (EN-01-11); VO `MemberStatus`, `ReviewStage`, `ProvisionStage`, `Enforcement` | `code` duy nhất cả khi `REJECTED`, `TERMINATED` (BR-01-018, ERR-01-002); chuyển trạng thái chỉ qua `TransitionTable` (ERR-01-005); bốn mắt (BR-01-017, ERR-01-017); chỉ nộp khi không còn lỗi mức ERROR và đủ đầu mối kỹ thuật (BR-01-013, ERR-01-008, 010); `CONSUME` có căn cứ pháp lý, không thuộc bí mật nhà nước (BR-01-001, 004, ERR-01-015, 016); kết luận `NARROWED` là tập con của phạm vi đề nghị (ERR-01-019) | `version`, lệnh kèm `If-Match` (ERR-01-007); `MemberSystem.status` và `reviewStage` đổi trong một giao dịch |
| `ScopeCeiling` (EN-01-04) | `dataType`, `scopeApproved`, `CeilingStatus`, `validUntil` | Không rộng hơn nhu cầu được duyệt, chỉ thu hẹp hoặc đóng; mở rộng qua thẩm định pháp lý lại (BR-01-003, 012, ERR-01-037) | `version`; sinh từ `DataDemand` khi duyệt rồi sống độc lập |
| `AppCredential` (EN-01-08, DD-05) | `Handover` (EN-01-09), `SandboxTest` (EN-01-10); VO `AuthMethod`, `SecretRef` | Tối đa một định danh `ACTIVE` hoặc `ROTATING` mỗi `(systemCode, environment)`; hạn ≤ 12 tháng, chuỗi bí mật ≤ 180 ngày (BR-01-020, ERR-01-029, 030); phương thức xác thực theo mức phân loại cao nhất (BR-01-019, ERR-01-047); tối đa một bàn giao `PENDING`, mở đúng một lần (BR-01-006, ERR-01-024, 025, 026) | `version`; bàn giao nằm trong aggregate nên chiếm chỗ bằng `UPDATE … WHERE status = 'PENDING'` |
| `ProvisioningSaga` | `SagaStep` (bảng kỹ thuật `provisioning_saga`, `saga_step`) | Mỗi `(systemCode, environment)` tối đa một saga đang chạy; `sagaId` bất biến, là khóa lũy đẳng sang PH-12, PH-03 (BR-01-007, 031, ERR-01-021, 022) | Lấy việc bằng `FOR UPDATE SKIP LOCKED`; mỗi bước một giao dịch ngắn |
| `EmergencyAction` (EN-01-12) | `ActionType`, `EmergencyStatus` | `confirmedBy` khác `performedBy`; quá hạn thì cảnh báo, không hoàn tác (BR-01-010, 017, ERR-01-036) | `version`; không cần `If-Match` khi thực hiện khẩn |
| `ChangeRequest` (EN-01-13) | `ChangeClass`, `diff` (`T-JSON`) | Mỗi HTTT tối đa một yêu cầu `PENDING`; người duyệt khác người đề nghị; mức `FULL` cần bước `LEGAL` xong (BR-01-012, 025, ERR-01-038) | `version` |
| `AccessReviewCycle` (EN-01-14) | `AccessReviewItem` (EN-01-15), `ReviewConfirmation` (EN-01-16) | Mỗi tenant tối đa một kỳ chưa `CLOSED` (chỉ mục duy nhất từng phần, BR-01-014, ERR-01-039) | `version` |

Phụ trợ ngoài bảy aggregate: `LegacyImportJob` (EN-01-17, nhập hệ cũ hai pha, ADR-056), `Template` (EN-01-18).

```mermaid
classDiagram
  class MemberSystem
  class ScopeCeiling
  class AppCredential
  class ProvisioningSaga
  class EmergencyAction
  class ChangeRequest
  class AccessReviewCycle
  MemberSystem *-- TechnicalProfile
  MemberSystem *-- DataDemand
  MemberSystem *-- Contact
  MemberSystem *-- ReviewStep
  AppCredential *-- Handover
  ProvisioningSaga *-- SagaStep
  AccessReviewCycle *-- AccessReviewItem
  ScopeCeiling ..> MemberSystem : systemCode
  AppCredential ..> MemberSystem : systemCode
  ProvisioningSaga ..> MemberSystem : systemCode
  EmergencyAction ..> MemberSystem : systemCode
  ChangeRequest ..> MemberSystem : systemCode
  DataDemand ..> ScopeCeiling : sinh khi duyệt
```

Đường liền là sở hữu (cùng lưu, cùng khóa lạc quan), đường đứt là tham chiếu bằng mã. `ScopeCeiling` sinh từ `DataDemand` được chấp thuận nhưng sống riêng để rà soát quyền thu hẹp trần mà không động tới hồ sơ gốc. Chi tiết lớp: SDD §4.1.

### 3.2. Vòng đời

Vòng đời `MemberSystem.status` (SDD §8.1; bảy trạng thái của DD-03). `reviewStage` (`WAITING_ASSIGN`, `IN_REVIEW`, `CONSULTING`, `WAITING_APPROVAL`) và `provisionStage` (`PROVISIONING`, `AWAITING_KEY`, `SANDBOX_READY`, `PROVISION_FAILED`) là hai máy phụ trong cùng aggregate.

```mermaid
stateDiagram-v2
  [*] --> DRAFT : tạo
  DRAFT --> SUBMITTED : submit
  SUBMITTED --> DRAFT : return, withdraw
  SUBMITTED --> APPROVED : approve
  SUBMITTED --> REJECTED : reject
  APPROVED --> ACTIVE : activate
  APPROVED --> TERMINATED : terminate
  ACTIVE --> SUSPENDED : suspend
  SUSPENDED --> ACTIVE : resume
  ACTIVE --> TERMINATED : terminate
  SUSPENDED --> TERMINATED : terminate
  REJECTED --> [*]
  TERMINATED --> [*]
```

`REJECTED` và `TERMINATED` là trạng thái cuối, mã HTTT không dùng lại; `DRAFT` chưa từng nộp được xóa mềm. `activate` chỉ xảy ra bên trong bước `FINALIZE` của saga PRODUCTION.

Vòng đời `AppCredential` (SDD §8.1):

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : saga FINALIZE
  ACTIVE --> ROTATING : rotate
  ROTATING --> ACTIVE : finish-rotation hoặc hết chuyển tiếp
  ACTIVE --> REVOKED : revoke
  ROTATING --> REVOKED : revoke
  ACTIVE --> EXPIRED : hết hạn
  REVOKED --> [*]
  EXPIRED --> [*]
```

Trong `ROTATING`, thông tin cũ và mới cùng hiệu lực tối đa 14 ngày (mặc định 7, xoay khẩn đặt 0; BR-01-021). Tự vô hiệu do không hoạt động 90 ngày là cờ `disabled` đảo ngược được, không phải trạng thái (BR-01-022, FR-01-036).

Vòng đời `ProvisioningSaga` (SDD §8.1, §4.6):

```mermaid
stateDiagram-v2
  [*] --> PENDING : phê duyệt, kích hoạt
  PENDING --> RUNNING : bộ chạy
  WAITING_RETRY --> RUNNING : đến next_run_at
  RUNNING --> SUCCEEDED : FINALIZE commit
  RUNNING --> COMPENSATING : lỗi bước
  COMPENSATING --> WAITING_RETRY : bù trừ xong, còn 24 giờ
  COMPENSATING --> FAILED : lỗi nghiệp vụ hoặc quá 24 giờ
  WAITING_RETRY --> FAILED : quá 24 giờ
  SUCCEEDED --> [*]
  FAILED --> [*]
```

Saga bền trong CSDL của PH-01 (D03-01 §7.3 giao trạng thái saga cho phân hệ khởi tạo). Lịch thử lại 1, 2, 4, 8, 15 phút rồi mỗi 15 phút tới 24 giờ; `FAILED` đặt `provisionStage = PROVISION_FAILED` và cảnh báo mức cao.

Các máy còn lại (`Handover`, `AccessReviewCycle`, `EmergencyAction`, `ChangeRequest`, `LegacyImportJob`, `enforcement`) có bảng chuyển ở SDD §8.1; không vẽ lại ở đây.

### 3.3. Value object và kiểu chuẩn

| VO | Ý nghĩa | Ghi chú |
|---|---|---|
| `SystemCode` | Mã HTTT `T-CODE`, bất biến | Chỉ mục duy nhất `(tenant_id, code)` không điều kiện |
| `Classification` | Công khai, Nội bộ, Hạn chế, Nhạy cảm | Quyết định `AuthMethod` tối thiểu và cấp độ ATTT (BR-01-019, 026) |
| `LegalBasis` | Số, ngày, cơ quan ban hành, tệp văn bản | Thẩm định do người thực hiện, không tự động (BR-01-001, 002) |
| `Verdict` | Kết luận theo từng dòng `DataDemand` (chấp thuận, `NARROWED`, từ chối) | Quyền theo dòng, không theo hồ sơ |
| `ChangeClass` | Không duyệt, duyệt kỹ thuật, duyệt đầy đủ (`FULL`) | BR-01-025 |
| `SecretRef` | `T-SECRET-REF`, đường dẫn OpenBao | Không bao giờ lưu giá trị bí mật |
| `ReviewClock` | Hạn thẩm định, `paused_millis` khi tham vấn | BR-01-032 |

Kiểu chuẩn D00-01 §5 dùng: `T-ID` (UUID v7), `T-CODE`, `T-NAME`, `T-TEXT`, `T-TS`, `T-DATE`, `T-ENUM`, `T-JSON`, `T-TENANT`, `T-EMAIL`, `T-PHONE`, `T-URI`, `T-DUE`, `T-SECRET-REF`.

## 4. Hành vi

### 4.1. Lệnh

Chọn các lệnh đổi trạng thái aggregate; danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md). Mọi lệnh tạo nhận `Idempotency-Key`; lệnh đổi trạng thái bắt buộc `If-Match` (trừ thao tác khẩn).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo hồ sơ nháp | `POST /systems` (API-01-004) | `MemberSystem` | Mã chưa dùng (BR-01-018) | EVT-01-03 | ERR-01-002, 004 |
| Nộp hồ sơ | `POST /systems/{systemCode}:submit` (API-01-023) | `MemberSystem` | 13 kiểm tra đạt, đủ đầu mối kỹ thuật (BR-01-013) | EVT-01-01, 03 | ERR-01-006, 008, 010 |
| Trả bổ sung | `:return` (API-01-031) | `MemberSystem` | Lý do; giữ nội dung (BR-01-032) | EVT-01-02, 03 | ERR-01-005, 033 |
| Rút hồ sơ | `:withdraw` (API-01-019) | `MemberSystem` | Chỉ OR hoặc TA, có lý do | EVT-01-03 | ERR-01-005 |
| Kết luận thẩm định kỹ thuật | `POST /systems/{systemCode}/reviews/technical` (API-01-024) | `MemberSystem` (`ReviewStep`) | Đúng người được phân công, khác người lập, một lần mỗi vòng (BR-01-017) | EVT-01-02 | ERR-01-017, 019, 020 |
| Kết luận pháp lý hoặc ATTT | `…/reviews/{reviewKind}` (API-01-025) | `MemberSystem` (`DataDemand`) | Kết luận từng dòng; bí mật nhà nước bị từ chối (BR-01-004) | EVT-01-02 | ERR-01-016, 018 |
| Phê duyệt | `:approve` (API-01-032) | `MemberSystem`, tạo `ScopeCeiling` và saga | Ba bước `DONE`, bốn mắt, MFA mới, `confirmedGroup` | EVT-01-02, 03, 11 | ERR-01-017, 018, 035, 047 |
| Từ chối | `:reject` (API-01-033) | `MemberSystem` | Lý do, bốn mắt | EVT-01-02, 03 | ERR-01-017, 033 |
| Thử lại cấp SANDBOX | `POST /systems/{systemCode}/credentials:provision` (API-01-035) | `ProvisioningSaga` | Nguyên nhân đã sửa | EVT-01-05 | ERR-01-021, 022, 023 |
| Tạo bàn giao một lần | `POST /credentials/{credentialId}/handovers` (API-01-039) | `AppCredential` (`Handover`) | Đầu mối `TECHNICAL` có tài khoản; không `SUSPENDED` (BR-01-005) | (không) | ERR-01-048 |
| Mở bàn giao | `POST /handovers:open` (API-01-040) | `AppCredential` (`Handover`) | Đúng một lần, đúng người; khóa sau 5 lần sai (BR-01-006) | EVT-01-09, 10 | ERR-01-024, 025, 026 |
| Xoay vòng | `:rotate` (API-01-045), `:finish-rotation` (API-01-046) | `AppCredential` | Lý do, MFA mới, `overlapDays` 0…14 (BR-01-009, 021) | EVT-01-06 | ERR-01-029, 030, 035 |
| Thu hồi định danh | `:revoke` (API-01-047) | `AppCredential` | Lý do, MFA mới (BR-01-009) | EVT-01-07 | ERR-01-030, 035 |
| Kích hoạt PRODUCTION | `POST /systems/{systemCode}:activate` (API-01-044) | `MemberSystem`, saga | SANDBOX đạt, khác người nộp (BR-01-008, 017) | EVT-01-03, 05 | ERR-01-031, 032 |
| Tạm ngừng, khôi phục | `:suspend` (API-01-051), `:resume` (API-01-052) | `MemberSystem` + cắt quyền | Lý do, MFA mới, xác nhận tác động (BR-01-009, 023) | EVT-01-03, 07 | ERR-01-032, 034, 035 |
| Đề nghị chấm dứt | `:terminate` (API-01-053), `:decide` (API-01-059) | `ChangeRequest`, `MemberSystem` | Bốn mắt, `TERMINATED` là cuối (BR-01-017, 018) | EVT-01-03, 07 | ERR-01-017, 038 |
| Thao tác khẩn | `:emergency-action` (API-01-054), `:confirm` (API-01-055) | `EmergencyAction` | TA xác nhận khác người làm, 24 giờ (BR-01-010) | EVT-01-15, 03, 07 | ERR-01-017, 036 |
| Mở rộng trần phạm vi | `POST /systems/{systemCode}/scope-expansions` (API-01-060) | `ChangeRequest`, `ScopeCeiling` | Phải thẩm định pháp lý lại (BR-01-012) | EVT-01-11 | ERR-01-037, 038 |
| Mở kỳ rà soát | `POST /access-reviews` (API-01-065), `…/items:decide` (API-01-072) | `AccessReviewCycle` | Một kỳ mở mỗi tenant; MFA mới khi `REVOKE_SCOPE` (BR-01-014) | EVT-01-11, 12 | ERR-01-039, 040, 041 |

### 4.2. Truy vấn và mô hình đọc

PH-01 phục vụ bản sao đọc rút gọn `MemberSystemView` cho phân hệ khác qua `MemberSystemQueryApi` (gói `onboarding.api`, trong tiến trình) và REST nội bộ API-01-063, 064 (phân trang con trỏ `nextUpdatedSince` là cặp `(updated_at, id)`, `size` ≤ 500, tenant lấy từ token dịch vụ, SEC-80). `SnapshotPublisher` phát ảnh chụp EVT-01-03 với `snapshot = true` hằng giờ theo lô 200 để bên nghe tự sửa lệch; bên nghe báo ngược qua API-01-062 (FR-01-037, 038). Mô hình đọc cho người dùng gồm danh sách, tìm kiếm, tiến độ hồ sơ (FR-01-001, 002, 019), danh bạ đầu mối (đầu mối `BUSINESS`, `TECHNICAL` công khai trong tenant, `SECURITY` chỉ SO, TA; BR-01-027), tham số `onboarding.*` đệm 60 giây từ PH-18, danh mục tổ chức từ PH-20 đệm 24 giờ. Đối tượng tenant khác hoặc ngoài vai trò trả `404` cùng thân (BR-01-030).

### 4.3. Sự kiện miền

Khóa phân vùng là `systemCode`, trừ EVT-01-12 (mã kỳ) và EVT-01-14 (mã tổ chức). Không sự kiện nào mang bí mật, `secret_ref` hay dữ liệu liên hệ cá nhân.

| EVT | Topic | Phát khi | Khóa | Bên nghe |
|---|---|---|---|---|
| EVT-01-01 | `{tenant}.connect.system.submitted.v1` | Nộp hoặc nộp lại | `systemCode` | PH-13, PH-18 |
| EVT-01-02 | `{tenant}.connect.review.decided.v1` | Bước thẩm định hoàn tất, phân công, trả bổ sung | `systemCode` | PH-13, PH-18 |
| EVT-01-03 | `{tenant}.connect.system.state-changed.v1` | Mọi chuyển trạng thái; ảnh chụp hằng giờ | `systemCode` | PH-10, PH-02, PH-04, PH-05, PH-03, PH-13 |
| EVT-01-04 | `{tenant}.connect.system.updated.v1` | Đổi cấp độ ATTT, địa chỉ, IP, chủ quản, vai trò | `systemCode` | PH-10, PH-04, PH-05, PH-03 |
| EVT-01-05 | `{tenant}.connect.credential.issued.v1` | Cấp định danh SANDBOX, PRODUCTION | `systemCode` | PH-03, PH-10, PH-13 |
| EVT-01-06 | `{tenant}.connect.credential.rotated.v1` | Bắt đầu, kết thúc xoay vòng; khóa mới | `systemCode` | PH-03, PH-10 |
| EVT-01-07 | `{tenant}.connect.credential.revoked.v1` | Thu hồi, hết hạn, tự vô hiệu (`reason`, `reversible`) | `systemCode` | PH-03, PH-10, PH-13 |
| EVT-01-11 | `{tenant}.connect.scope-ceiling.changed.v1` | Trần tạo, mở rộng, thu hẹp, tạm ngừng, thu hồi | `systemCode` | PH-02, PH-13 |
| EVT-01-15 | `{tenant}.connect.emergency-action.recorded.v1` | Thao tác khẩn, xác nhận, quá hạn | `systemCode` | PH-13, TA, PO |

Sáu sự kiện còn lại: EVT-01-08 (sắp hết hạn 30, 14, 7 ngày), 09 (mở bàn giao), 10 (cảnh báo bàn giao), 12 (kỳ rà soát đóng), 13 (đầu mối đổi), 14 (thiếu đầu mối kỹ thuật); xem [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph01/asyncapi-onboarding.yaml).

### 4.4. Chính sách phản ứng

PH-01 tiêu thụ bốn loại sự kiện từ PH-12, PH-18, PH-20 qua `InboundEventHandler`, chống trùng bằng bảng `inbox(event_id)` (lỗi lặp ba lần vào hàng đợi lỗi của PH-18).

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| Tài khoản đầu mối bị vô hiệu hoặc đổi tổ chức (PH-12) | Đặt `Contact` về `INACTIVE`, chạy lại kiểm tra ERR-01-050 | Tên topic do PH-12 chốt (Q01-13) |
| Thư bị trả lại (PH-18) | Đánh dấu đầu mối không hoạt động (BR-01-028) | |
| Tenant tạm ngừng (PH-20) | Chỉ ghi nhận; PH-03 chặn ở mức tenant | Không đổi từng HTTT (FR-01-037) |
| EVT-20-13 tổ chức giải thể, sáp nhập (PH-20) | `OrgSuccessionService` tạo sẵn đề nghị đổi chủ quản (FR-01-054) | BR-01-029 |
| Đề xuất tạm ngừng từ PH-13 | API-01-089 tạo việc khẩn cho SO (FR-01-053) | Không tự tạm ngừng |
| Kết quả bước saga bất đồng bộ (PH-12, PH-03) | API-01-087 đưa bước `ACCEPTED` sang `DONE` hoặc `FAILED` | Lũy đẳng theo `(sagaId, step)`, chờ tối đa 5 phút (giả định SDD); ERR-01-053 khi sai bước |

Saga kết nạp (D03-01 §7.3, SDD §4.6) nối ba bối cảnh: hồ sơ PH-01, client Keycloak qua PH-12, consumer APISIX qua PH-03.

```mermaid
sequenceDiagram
  participant PO as Người duyệt
  participant ON as PH-01 Onboarding
  participant ID as PH-12 Keycloak OPA
  participant GW as PH-03 APISIX
  participant BAO as OpenBao
  PO->>ON: approve (bốn mắt, MFA mới)
  ON->>ON: RECORD, chèn saga PENDING cùng giao dịch
  ON->>ID: CLIENT createClient (Idempotency-Key sagaId:CLIENT)
  ID->>BAO: ghi bí mật client
  ID-->>ON: clientId, secretRef
  ON->>GW: CONSUMER createConsumer (sagaId:CONSUMER)
  GW-->>ON: consumerId
  ON->>ON: FINALIZE, định danh ACTIVE, outbox EVT-01-05
  ON->>ON: HANDOVER tạo liên kết một lần
  Note over ON,GW: lỗi bước: bù trừ ngược deleteConsumer rồi disableClients, thử lại cùng sagaId
```

Mỗi lệnh gọi ngoài mang `sagaId` làm khóa lũy đẳng nên thử lại không tạo trùng; bù trừ chạy theo thứ tự ngược với các bước đã `DONE`.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-02 Danh mục dịch vụ | Thượng nguồn của PH-02 (hai chiều trong cùng DU) | Open Host Service + Published Language | `MemberSystemQueryApi`, EVT-01-03, 11; PH-01 gọi `ServiceUsageApi` | PH-02 không cho đăng ký vượt trần (BR-01-003) |
| PH-03 Cổng API | PH-01 gọi, PH-03 nghe | Customer–Supplier (PH-01 khách) | `ConsumerGatewayApi`, EVT-01-03, 05, 06, 07 | Consumer, hạn mức, danh sách chặn |
| PH-12 Định danh, phân quyền | Hạ nguồn của PH-12 | Anticorruption Layer (`Ph12Port`) | REST của PH-12 (API-12-058, 059, 060, 064, 068), API-01-087 | Tạo, vô hiệu client; thu hồi token |
| PH-04, PH-05, PH-10 | Thượng nguồn | Open Host Service + Published Language | EVT-01-03, 04, API-01-063, 064 | Bản sao HTTT, tạm ngừng bên phát, nhận |
| PH-13 Giám sát, kiểm toán | Hai chiều | Customer–Supplier | EVT-01-01…15; API-13-060; API-01-089 | PH-13 đề xuất tạm ngừng |
| PH-18 Vận hành | Hạ nguồn | Conformist (thư, tham số, lịch) | `NotificationApi`, `ParameterApi` | |
| PH-20 Quản trị tenant | Hạ nguồn | Conformist | Danh mục tổ chức, EVT-20-13 | |
| PH-14 Kết nối quốc gia | PH-01 gọi | Customer–Supplier | REST hạn mức quốc gia (FR-01-015) | API-01-026 được PH-14 nhắc tới |
| PH-11 Quy trình | Đợt 2 | Customer–Supplier | API-11-049, EVT-11-05 | Quy trình `DUYET_KET_NAP_HTTT` (Q01-14) |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). Luồng liên quan: [L02 Kết nạp HTTT](../../02-luong/L02-ket-nap-httt.md), [L01 Khởi tạo tenant](../../02-luong/L01-khoi-tao-tenant.md).

## 6. Hợp đồng

- OpenAPI: [openapi-onboarding.yaml](../../../datahub-docs/03-thiet-ke/api/ph01/openapi-onboarding.yaml); đường gốc `https://console.{tenantHost}.datahub.example.vn/api/onboarding/v1`, 88 API.
- AsyncAPI: [asyncapi-onboarding.yaml](../../../datahub-docs/03-thiet-ke/api/ph01/asyncapi-onboarding.yaml), EVT-01-01…15, CloudEvents nhị phân, Apicurio BACKWARD.
- Dải lỗi `ERR-01-001…054`; lỗi nền ERR-00-*.
- Quy tắc riêng: tạo và lệnh có tác dụng phụ nhận `Idempotency-Key` (trùng thân khác trả ERR-01-051, đang xử lý ERR-01-054); sửa và đổi trạng thái bắt buộc `If-Match`; hậu tố `:{hành-động}`; phân trang `page`, `size` (API đọc bản sao dùng con trỏ); tenant lấy từ token. Chỉ một operation (API-01-040) trả bí mật, một lần, `no-store`. HTTT thành viên không gọi API này.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Vòng đời MemberSystem và định danh (mức aggregate, dữ liệu giả lập)

  @BR-01-017 @FR-01-018
  Kịch bản: Người nộp không được phê duyệt chính hồ sơ của mình
    Biết HTTT `HT-DVC` của tenant T68 ở `SUBMITTED`, ba bước thẩm định `DONE`
    Và người dùng U-T68-OR2 là người nộp hồ sơ
    Khi U-T68-OR2 gửi lệnh `approve` với MFA mới
    Thì lệnh bị từ chối với ERR-01-017
    Và `MemberSystem.status` vẫn là `SUBMITTED`, không có EVT-01-03

  @BR-01-003 @BR-01-018 @FR-01-020
  Kịch bản: Phê duyệt sinh trần phạm vi và đưa saga SANDBOX vào hàng đợi
    Biết `HT-DVC` ở `SUBMITTED`, một `DataDemand` được chấp thuận thu hẹp
    Khi người duyệt U-T68-PO1 `approve` với `If-Match` đúng
    Thì `status` là `APPROVED` và có `ScopeCeiling` với `scopeApproved` thuộc `scopeRequested`
    Và phát EVT-01-02, EVT-01-03, EVT-01-11 cùng giao dịch, có saga `PENDING`

  @BR-01-004 @FR-01-014
  Kịch bản: Dữ liệu thuộc danh mục bí mật nhà nước bị từ chối tuyệt đối
    Biết `DataDemand` có `dataType` thuộc danh mục bí mật nhà nước
    Khi người thẩm định ghi kết luận chấp thuận
    Thì lệnh trả ERR-01-016 và không tạo `ScopeCeiling`

  @BR-01-021 @FR-01-025
  Kịch bản: Xoay vòng không chồng lấn khi đang xoay
    Biết định danh PRODUCTION của `HT-DVC` ở `ROTATING`
    Khi OR2 gửi lại `rotate`
    Thì lệnh trả ERR-01-029 và bí mật cũ, mới giữ nguyên hiệu lực

  @BR-01-023 @FR-01-029
  Kịch bản: Tạm ngừng chặn ở cổng trước, hệ định danh sau
    Biết `HT-DVC` ở `ACTIVE`, PH-12 phản hồi chậm
    Khi SO gửi `suspend` kèm lý do và MFA mới
    Thì `status` là `SUSPENDED` và `enforcement` là `PENDING` ngay trong giao dịch
    Và việc `BLOCK_GATEWAY` chạy đầu tiên, các việc còn lại được thử lại tới khi xong
    Và trạng thái không bị hoàn tác khi PH-12 lỗi

  @BR-01-006 @FR-01-022
  Kịch bản: Liên kết bàn giao chỉ mở được một lần
    Biết `Handover` ở `OPENED` sau lần mở đầu của đầu mối đúng
    Khi đầu mối mở lại cùng liên kết
    Thì lệnh trả ERR-01-024 (410) và bản sao bí mật ở OpenBao đã hủy
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-02 → PH-01 (`MemberSystemQueryApi`, API-01-063) | Pact HTTP, Spectral + oasdiff (CI-5) | Bản sao HTTT khớp lược đồ; không phá vỡ so với bản trước |
| PH-10, PH-04, PH-05, PH-02 → PH-01 (EVT-01-03, 04, 11) | Apicurio BACKWARD, Pact message | Chỉ thêm trường tùy chọn trong `v1`; xử lý lũy đẳng theo `(systemCode, updatedAt)` |
| PH-01 → PH-12 (tạo client) | Pact HTTP, WireMock | `Idempotency-Key = sagaId:CLIENT` trả lại kết quả cũ khi gọi lại |
| PH-01 → PH-03 (consumer) | Pact HTTP (cặp nội bộ rủi ro cao), `can-i-deploy` | API trả sau khi cấu hình đã ghi (Q01-24) |
| PH-01 → OpenBao | Testcontainers | `min_wrapping_ttl` ép bọc thật; mở một lần |

### 7.3. Kịch bản sẵn có

[Thư mục Gherkin PH-01](../../../datahub-docs/05-kiem-thu/test-case/ph01/gherkin/): 35 tệp `ts-01-01…35.feature` cộng `uat-tuong-duong-he-cu.feature`, 162 kịch bản. Tiêu biểu: TS-01-12 phê duyệt hoặc từ chối, TS-01-18 xoay vòng thông tin xác thực, TS-01-20 tạm ngừng và phân tích tác động, TS-01-22 thao tác khẩn của Cán bộ ATTT. SDD §12 yêu cầu thêm jqwik trên `TransitionTable`, kiểm thử canary `DH-CANARY-…` (NFR-01-009), PIT ≥ 70% ở `lifecycle`, `credential`, `handover`, `enforcement`.

## 8. Bắt đầu phát triển

Cấu trúc gốc `vn.datahub.connect.onboarding` (SDD §3.1): `api/` (công bố `MemberSystemQueryApi`, `ScopeCeilingApi`, DTO), `web/` (`ui/`, `internal/`), `internal/{system,contact,attachment,submission,review,lifecycle,enforcement,provisioning,handover,credential,accessreview,legacy,replica,settings,statistics,scheduler,integration}`, `events/`. Quy tắc ArchUnit: `web` không chạm repository; `lifecycle`, `review`, `credential` không import nhau; `integration` không import gói nghiệp vụ; chỉ `integration.OpenBaoPort` import client OpenBao; chỉ `HandoverService` gọi `unwrap`.

- ADR: ADR-001, 003, 004, 006, 007 và 058 (máy trạng thái trong mã, Flowable khi cần), 008, 012, 013, 031, 032, 041, 042, 056.
- Lane và task đầu: `TK-SPEC-01-001…005` (gói đặc tả, hợp đồng, DDL), `TK-DB-01-001…008` (schema, RLS, bảng), `TK-SEC-01-001` (PERM-01-*), `TK-BE-01-000` (khung module), rồi `TK-BE-01-001…` theo thứ tự FR. Lộ trình SDD §13.1: bước 1 khung và hồ sơ; 2 nộp, thẩm định, phê duyệt; 3 outbox và bản sao đọc (để PH-02, PH-10 dùng sớm); 4 saga SANDBOX và bàn giao; 5 vòng đời và cắt quyền.
- Cổng CI: CI-3 (kiến trúc), CI-5 (hợp đồng) bắt buộc; Testcontainers cho RLS, `SKIP LOCKED`, OpenBao, Debezium.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: Đợt 1 là các FR không gắn Đợt 2 ở SDD §13.1; phần "Đợt" của FRS cần đối chiếu khi vào kế hoạch.
- Giả định SDD (không phải wiki): thời hạn chờ callback bất đồng bộ 5 phút; lưu giữ `provisioning_saga` và `enforcement_task` 12 tháng.
- Lệch: SDD PH-01 §4.10 viết APISIX nhận cấu hình qua etcd; SDD PH-03 và ADR-005 chốt APISIX standalone, không etcd (ảnh chụp cấu hình có chữ ký). Theo PH-03, "đã ghi vào etcd" của Q01-24 cần đọc thành "ảnh chụp cấu hình đã phát hành".
- Câu hỏi mở chưa chốt: Q01-20…29 (giao diện PH-12, PH-03, chính sách bọc của OpenBao). API-01-035 và API-01-036 (tiến độ 202) cần ghi vào D03-04-PH01 (Q01-28).
- Tên topic các sự kiện PH-01 tiêu thụ từ PH-12, PH-20 chưa có kênh `receive` trong AsyncAPI (Q01-13).
