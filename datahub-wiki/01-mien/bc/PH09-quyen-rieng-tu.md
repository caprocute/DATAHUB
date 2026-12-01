---
trang: bc/PH09
ten: Quyền riêng tư
phan_he: PH-09
ngu_canh: Privacy
nguon: D02-03-PH09 FRS (§3, §4, BR-09, ERR-09, Phụ lục A), D03-02-PH09 SDD (§2 đến §4.1, §4.12, §8, §13), D03-03-PH09 CSDL, D03-04-PH09 API, ph09/openapi-privacy.yaml, ph09/asyncapi-privacy.yaml, gherkin ph09, D03-07 §3, §6
cap_nhat: 2026-12-01
---

# PH-09 · Quyền riêng tư (bounded context `Privacy`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH09-frs-quyen-rieng-tu.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH09-sdd-quyen-rieng-tu.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH09-csdl-quyen-rieng-tu.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH09-api-quyen-rieng-tu.md) · [OpenAPI](../../../datahub-docs/03-thiet-ke/api/ph09/openapi-privacy.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph09/asyncapi-privacy.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-09 là nơi Datahub thực thi bảo vệ dữ liệu cá nhân (DLCN) theo Luật BVDLCN 91/2025: phân loại dữ liệu, sổ hoạt động xử lý, mục đích khai thác và chấp thuận, che và giả danh, ẩn danh, thời hạn lưu và xóa, quyền của chủ thể, sự đồng ý, đánh giá tác động, vi phạm với đồng hồ 72 giờ. Phân hệ có hai mặt: **control plane** (người quản trị soạn, duyệt, ra quyết định) và **data plane** (điểm thực thi ở PH-04, PH-06, PH-14… hỏi nhanh "được phép không, che trường nào", trả từ bản chụp trong bộ nhớ). Cấu trúc theo mô hình PAP, PIP, PDP, PEP của D03-07 §3.

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 3.0 Dữ liệu dùng chung |
| DU | `dh-data` (hồ sơ `api`, `dataplane` 3 bản sao); thư viện điểm thực thi `libs/dh-privacy-client` |
| Module Modulith, package | `privacy`, `vn.datahub.data.privacy` |
| Schema | `ph09_privacy` |
| Nhóm REST | `/api/privacy/v1` (control plane); `/privacy/v1` (data plane, mTLS, SPIFFE, API-09-227…237) |
| Miền topic | `{tenant}.privacy.{thực-thể}.{sự-kiện}.v1` |
| Đợt | Đợt 2 (mốc W4); 4 chức năng mức C sang Đợt 3 |
| Quy mô | 64 FR, 63 BR, EN-09-01…55, API-09-001…237, 32 EVT (EVT-09-01…32) và một kênh kiểm toán |

PH-09 chạy cùng DU với PH-06, PH-07, PH-08 nhưng nằm ở lớp thấp nhất của chuỗi phụ thuộc về quyết định: các phân hệ khác hỏi PH-09, không ngược lại.

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Mức phân loại | `DataClass` (EN-09-01): `PUBLIC`, `INTERNAL`, `RESTRICTED`, `SENSITIVE` | Mức nhạy cảm của một phần tử dữ liệu (DD-08) | Quyền truy cập |
| Nhãn chặn | `BlockLabel` (EN-09-02), `STATE_SECRET` | Bí mật nhà nước; chặn tuyệt đối cả bản tin (BR-09-005) | Mức `SENSITIVE` |
| Phần tử dữ liệu | `DataElement` (EN-09-04) | Một trường của thực thể, lược đồ API hoặc sự kiện, có phân loại | Cột CSDL |
| Hoạt động xử lý (ROPA) | `ProcessingActivity` (EN-09-11) | Mục trong sổ hoạt động xử lý: mục đích, cơ sở pháp lý, dữ liệu, thời hạn | Hoạt động nghiệp vụ PH-11 |
| Mục đích | `Purpose` (EN-09-15), tiêu đề `X-Purpose` | Mã mục đích khai thác như `TTHC-HO-TICH`, `THONG-KE` | Mục tiêu dịch vụ |
| Yêu cầu khai thác, chấp thuận | `AccessRequest` (EN-09-16), `PurposeGrant` (EN-09-17) | HTTT xin, DO chấp thuận có hạn và điều kiện cho bộ ba (HTTT, mục đích, hợp đồng) (BR-09-013) | Đăng ký sử dụng của PH-02 |
| Bundle | `PolicyBundle` (EN-09-19) | Gói dữ liệu và chính sách OPA đã ký, nạp tại điểm thực thi | Gói triển khai |
| Chính sách che, kế hoạch che | `MaskPolicy` (EN-09-23), `MaskPlan` | Quy tắc che theo (mức, loại DLCN, vai trò, mục đích, kênh); kế hoạch là kết quả áp cho một ngữ cảnh | Che hiển thị giao diện |
| Giả danh hóa | `PseudonymDomain` (EN-09-29), `PseudonymKey` (EN-09-30) | Thay định danh bằng bí danh HMAC hoặc token; vẫn là DLCN (BR-09-031) | Ẩn danh hóa |
| Ẩn danh hóa | `AnonymizationJob` (EN-09-33) | Loại khả năng định danh không đảo ngược, k ≥ 10 (BR-09-035) | Che |
| Yêu cầu chủ thể (DSR) | `SubjectRequest` (EN-09-40) | Yêu cầu của chủ thể dữ liệu: truy cập, sửa, xóa, hạn chế | Yêu cầu hỗ trợ |
| Giữ pháp lý | `LegalHold` (EN-09-38) | Chặn mọi tác vụ xóa đối tượng liên quan (BR-09-039) | Lưu trữ WORM của PH-13 |
| Vụ vi phạm | `BreachCase` (EN-09-46) | Vi phạm DLCN; đồng hồ 72 giờ từ `detectedAt` (BR-09-054) | Sự cố ATTT của PH-18 |
| Điểm thực thi (PEP) | `dh-privacy-client` | Nơi áp quyết định: cổng, luồng PH-04, DU | Gateway APISIX nói chung |

## 3. Mô hình miền

### 3.1. Aggregate

SDD §4.1 chốt **chín aggregate**, mỗi aggregate có một dịch vụ sở hữu ghi; hồ sơ đồng ý, DPIA và bundle là aggregate đơn giản một bảng.

| Aggregate (gốc) | Thực thể, value object bên trong (mã EN) | Bất biến (BR) | Ranh giới nhất quán, khóa đồng thời |
|---|---|---|---|
| `DataElement` | `ElementClassification` (EN-09-05), `ClassificationChange` (EN-09-06); `ContractLevel` (EN-09-10) tính từ các trường | Tối đa một phân loại `CONFIRMED`; chưa xác nhận thì xử lý như `SENSITIVE` (BR-09-001); hạ mức cần văn bản căn cứ và ba người đôi một khác nhau (BR-09-002); người đề xuất không tự xác nhận (BR-09-003); mức hợp đồng bằng mức cao nhất của trường (BR-09-004); quét chỉ gợi ý (BR-09-006) | Một phần tử; `If-Match`; ràng buộc CSDL một `CONFIRMED` |
| `ProcessingActivity` | `ActivityLink` (EN-09-12), `LegalBasis` (EN-09-13), `LegalDocument` (EN-09-14) | Mỗi trường DLCN đã xác nhận thuộc ít nhất một hoạt động `ACTIVE` (BR-09-008, SEC-37); một cơ sở pháp lý chính (BR-09-009); `ACTIVE` không sửa tại chỗ, mọi đổi qua phiên bản mới (BR-09-011); có thời hạn lưu (BR-09-012) | Một hoạt động và phiên bản; duy nhất một `ACTIVE` |
| `PurposeGrant` | Sinh từ `AccessRequest` (EN-09-16); `GrantCondition` (EN-09-18), `PurposeElement` (EN-09-52), `UsageCounter` (EN-09-20), `UsageAnomaly` (EN-09-21) | Chỉ DO của tổ chức chủ quản quyết định, người lập không duyệt (BR-09-014); hạn ≤ 365 ngày, gia hạn ≤ 3 lần, hết hạn là chấm dứt (BR-09-015); chỉ bao các trường được duyệt (BR-09-016); không chuyển nhượng (BR-09-013) | Một chấp thuận; một `ACTIVE` mỗi bộ ba (ERR-09-029) |
| `MaskPolicy` | `MaskRule` (EN-09-24), `MaskType` (EN-09-22), `MaskSimulation` (EN-09-25), `RevealGrant` (EN-09-26), `LogMaskConfig` (EN-09-27) | Quy tắc cụ thể hơn thắng (BR-09-022); phát hành cần mô phỏng đạt và hai người khác nhau (BR-09-023, ADR-046); xem đầy đủ ≤ 60 giây, lý do ≥ 20 ký tự, có giới hạn mỗi giờ (BR-09-026) | Một chính sách có phiên bản; một `ACTIVE` |
| `PseudonymDomain` | `PseudonymKey` (EN-09-30), `ReidentificationRequest` (EN-09-31) | Khóa riêng theo tenant và theo mục đích (BR-09-028); không lưu bảng ánh xạ (BR-09-030); khôi phục cần MFA, hai người duyệt khác nhau và khác người đề nghị, ≤ 100 giá trị (BR-09-032); hủy khóa cần hai người, khóa cũ chỉ giải (BR-09-033) | Một miền; vòng đời khóa `ACTIVE` → `DECRYPT_ONLY` → `DISABLED` → `DESTROYED` |
| `AnonymizationJob` | `AnonymizationConfig` (EN-09-32), `RiskReport` (EN-09-34), `AnonymizedDataset` (EN-09-35) | k tối thiểu 10, tối đa ba vòng tổng quát hóa (BR-09-035); rủi ro `HIGH` chặn, `MEDIUM` cần SO (BR-09-035); không lưu ánh xạ, không giữ khóa giải (BR-09-034); ngoài PROD chỉ dữ liệu sinh hoặc giả danh không đảo ngược (BR-09-037) | Một job; chạy bằng job ARX riêng (`privacy-arx`) |
| `RetentionSchedule` | `RetentionScheduleLine` (EN-09-53), `RetentionTask` (EN-09-37), `LegalHold` (EN-09-38), `TenantShredRequest` (EN-09-39) | Mỗi bảng chứa DLCN có thời hạn lưu (BR-09-038); giữ pháp lý chặn xóa (BR-09-039); sao lưu bất biến hết hạn ≤ 35 ngày, khôi phục áp lại tombstone (BR-09-040); xóa mật mã tenant cần hai người, không hoàn tác (BR-09-041) | Một lịch có phiên bản; không chạy chồng (ERR-09-061) |
| `SubjectRequest` | `SubjectVerification` (EN-09-41), `SubjectTask` (EN-09-42) | Chưa xác minh thì chỉ tiếp nhận (BR-09-042); hạn 10 ngày làm việc, giả định chờ Q09-02 (BR-09-043); tra cứu theo băm HMAC theo tenant (BR-09-045); không xóa khi có căn cứ phải giữ (BR-09-046) | Một yêu cầu; `Idempotency-Key` khi tiếp nhận |
| `BreachCase` | `BreachNotification` (EN-09-47), `BreachAction` (EN-09-48) | Đồng hồ 72 giờ không tạm dừng, chỉ dừng khi thông báo Cục A05 `SENT` (BR-09-054, 055); hồ sơ không chứa DLCN rõ (BR-09-056) | Một vụ việc |
| Đơn giản (một bảng) | `ConsentTemplate`, `ConsentRecord` (EN-09-43, 44); `DpiaRecord` (EN-09-45); `PolicyBundle` (EN-09-19) | Đồng ý chỉ cho tiện ích không bắt buộc (BR-09-049); bằng chứng đồng ý đủ (BR-09-050); rà soát DPIA ≥ mỗi 12 tháng (BR-09-053); bundle ký, hạn 60 phút (BR-09-018) | Theo bảng |

: Aggregate của PH-09

Bất biến xuyên suốt: không đối tượng nào mang giá trị DLCN rõ trong cột, sự kiện, log (BR-09-025), chỉ băm khóa theo tenant (`*_hash`) hoặc bản mã envelope (`*_enc`); đối tượng nghiệp vụ không xóa cứng; mọi thao tác đặc quyền bị từ chối nếu không ghi được kiểm toán (BR-09-057). Thực thể kiểm toán `PrivacyAuditEvent` (EN-09-49), báo cáo `ComplianceReport` (EN-09-50), tham số `TenantSetting` (EN-09-51), `OutboxEvent`, `InboxEvent` (EN-09-54, 55) là hạ tầng.

```mermaid
classDiagram
  class DataElement
  class ElementClassification
  class ProcessingActivity
  class Purpose
  class AccessRequest
  class PurposeGrant
  class MaskPolicy
  class MaskRule
  class PseudonymDomain
  class PseudonymKey
  class SubjectRequest
  class BreachCase
  DataElement "1" *-- "*" ElementClassification
  ProcessingActivity "*" ..> "*" DataElement : elementId
  Purpose "1" ..> "*" AccessRequest : purposeCode
  AccessRequest "1" ..> "0..1" PurposeGrant : requestId
  MaskPolicy "1" *-- "*" MaskRule
  PseudonymDomain "1" *-- "*" PseudonymKey
  SubjectRequest "1" *-- "*" SubjectRequest : tác vụ con
```

Hình cho thấy các aggregate chỉ nối nhau bằng mã (`elementId`, `purposeCode`, `requestId`); bên trong mỗi aggregate là thân và các phần tử con.

### 3.2. Vòng đời

Chấp thuận khai thác là vòng đời quan trọng nhất vì nó điều khiển quyết định data plane (SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> SCHEDULED: DO chấp thuận, hiệu lực tương lai
  [*] --> ACTIVE: DO chấp thuận, hiệu lực ngay
  SCHEDULED --> ACTIVE: tới validFrom
  ACTIVE --> SUSPENDED: tạm dừng
  SUSPENDED --> ACTIVE: khôi phục
  ACTIVE --> REVOKED: thu hồi
  SUSPENDED --> REVOKED: thu hồi
  ACTIVE --> EXPIRED: quá validTo
  SUSPENDED --> EXPIRED: quá validTo
```

Thu hồi, tạm dừng phải có hiệu lực tại điểm thực thi trong 15 giây bằng sự kiện đẩy và chậm nhất 60 giây bằng bundle (BR-09-017). Yêu cầu khai thác đi `DRAFT` → `SUBMITTED` → `UNDER_REVIEW` → `APPROVED`, `REJECTED` hoặc `NEEDS_INFO` (quay lại `SUBMITTED`), có thể `WITHDRAWN`.

Khôi phục giá trị gốc và job ẩn danh hóa là hai vòng đời có điều kiện chặt (SDD §8.1).

```mermaid
stateDiagram-v2
  [*] --> PENDING_L1: đề nghị khôi phục
  PENDING_L1 --> PENDING_L2: DO duyệt
  PENDING_L2 --> APPROVED: TA hoặc DA duyệt
  APPROVED --> EXECUTED: SO thực hiện, có MFA
  PENDING_L1 --> REJECTED: từ chối
  PENDING_L2 --> REJECTED: từ chối
  APPROVED --> EXPIRED: hết cửa sổ
```

Ba người ở chuỗi khôi phục phải đôi một khác nhau (BR-09-032). Job ẩn danh: `QUEUED` → `RUNNING` → `COMPLETED` (rủi ro `LOW`), `AWAITING_RISK_REVIEW` (`MEDIUM`, chờ SO) hoặc `REJECTED_RISK` (`HIGH`), `FAILED`. Các máy còn lại, mỗi chuyển bằng `UPDATE … WHERE status = :expected` ở SDD §8.1:

| Đối tượng | Chuyển |
|---|---|
| Phân loại | `PROPOSED` → `CONFIRMED` hoặc `REJECTED`; `CONFIRMED` → `SUPERSEDED` |
| Phiên bản chính sách che, lịch lưu giữ, mẫu đồng ý, hoạt động, DPIA | `DRAFT` → `PENDING_APPROVAL` → `ACTIVE` hoặc `REJECTED`; `ACTIVE` → `SUPERSEDED`, `RETIRED`; DPIA thêm `SUBMITTED_A05` |
| Yêu cầu chủ thể (`DsrStatus`) | `RECEIVED` → `VERIFYING` → `IN_PROGRESS` → `RESPONDED` → `CLOSED`; `REJECTED` từ `VERIFYING`; `WITHDRAWN`; cờ `overdue` tách riêng |
| Vụ vi phạm (`BreachStatus`) | `REPORTED` → `ASSESSING` → `NOT_A_BREACH`, `NOTIFYING` hoặc `REMEDIATING`; `NOTIFYING` → `NOTIFIED` → `REMEDIATING` → `CLOSED` |
| Xóa mật mã tenant | `REQUESTED` → `APPROVED` → `WAITING` → `EXECUTED`; `CANCELLED` trước khi thực hiện |
| Giữ pháp lý | `ACTIVE` → `RELEASED` |
| Tập ẩn danh | `READY` → `PUBLISHED` → `WITHDRAWN` hoặc `EXPIRED` |

: Máy trạng thái khác của PH-09

### 3.3. Value object và kiểu chuẩn

| Value object | Ghi chú |
|---|---|
| `DataClass` | Bốn mức, thứ tự tăng dần; mức hợp đồng là cực đại của các trường |
| Loại DLCN | `PersonalDataCategory` (EN-09-03): cơ bản hoặc nhạy cảm theo Luật 91/2025; `identifiability` |
| `MaskType` | `PARTIAL`, `REPLACE`, `GENERALIZE`, `DROP`, `KEYED_HASH`, `TOKENIZE`; `DROP` khi chính sự tồn tại của trường là nhạy cảm (BR-09-024) |
| Quyết định | `ALLOW` hoặc `DENY` kèm `reasonCode`, `allowedFields[]`, `obligations[]` (ví dụ `MASK_REQUIRED`); đệm `ALLOW` ≤ 15 giây, `DENY` ≤ 5 giây (BR-09-062) |
| Cờ `noEgress` | Trường chưa `CONFIRMED` hoặc bật cờ thì không gửi ra ngoài tỉnh (BR-09-063) |
| `subjectHash` | `HMAC-SHA256(khóa tenant, định danh chuẩn hóa)`; định danh rõ chỉ ở phiếu, mã hóa envelope (BR-09-045) |
| `Idempotency-Key` | Mọi POST tạo hoặc chuyển trạng thái ở control plane (BR-09-061) |

Kiểu chuẩn T-* ở D00-01 §5; mức phân loại theo DD-08, phần tử dữ liệu theo DD-09.

## 4. Hành vi

### 4.1. Lệnh

Danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md); đây là các lệnh đổi trạng thái aggregate.

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR) |
|---|---|---|---|---|---|
| Đăng ký, nhập lược đồ | API-09-012, API-09-013 | `DataElement` | BR-09-001, 007 | EVT-09-01 | ERR-09-014, 015 |
| Đề xuất, xác nhận phân loại | API-09-015, API-09-016 | `DataElement` | BR-09-002, 003 | EVT-09-01, EVT-09-03 | ERR-09-005, 012, 013 |
| Gán, gỡ nhãn `STATE_SECRET` | API-09-004, API-09-006 | `DataElement` | BR-09-005 | EVT-09-14 | ERR-09-018, 019 |
| Quét trường nghi DLCN | API-09-020 | quét | BR-09-006 | EVT-09-02 | ERR-09-016, 017 |
| Tạo, duyệt hoạt động xử lý | API-09-033, API-09-037 | `ProcessingActivity` | BR-09-008, 009, 011, 012 | EVT-09-04 | ERR-09-020, 021, 023, 024 |
| Gửi, quyết định yêu cầu khai thác | API-09-062, API-09-065 | `PurposeGrant` | BR-09-014, 015, 016, 019 | EVT-09-05, EVT-09-06 | ERR-09-005, 027, 028, 029, 030 |
| Gia hạn, tạm dừng, thu hồi chấp thuận | API-09-069, API-09-071, API-09-073 | `PurposeGrant` | BR-09-015, 017 | EVT-09-07, EVT-09-08, EVT-09-09 | ERR-09-031, 006 |
| Phát hành bundle, quay lại | API-09-076, API-09-077 | `PolicyBundle` | BR-09-018 | EVT-09-11 | ERR-09-032, 033 |
| Duyệt, phát hành chính sách che | API-09-097, API-09-099 | `MaskPolicy` | BR-09-022, 023 | EVT-09-12 | ERR-09-038, 040, 005 |
| Xin xem giá trị đầy đủ | API-09-102 | `MaskPolicy` (phiếu xem) | BR-09-026, 057 | EVT-09-15 | ERR-09-041, 042, 043, 010 |
| Xoay, hủy khóa giả danh hóa | API-09-116, API-09-118 | `PseudonymDomain` | BR-09-029, 033 | EVT-09-16 | ERR-09-046, 047 |
| Duyệt, thực hiện khôi phục giá trị gốc | API-09-122, API-09-124 | `PseudonymDomain` | BR-09-032 | EVT-09-17 | ERR-09-005, 048, 049, 050 |
| Chạy ẩn danh hóa, duyệt rủi ro | API-09-130, API-09-135 | `AnonymizationJob` | BR-09-035, 036 | EVT-09-18 | ERR-09-051, 052, 053, 054 |
| Duyệt lịch lưu giữ, chạy tác vụ | API-09-150, API-09-154 | `RetentionSchedule` | BR-09-038, 039 | EVT-09-19 | ERR-09-057, 058, 061 |
| Đặt, gỡ giữ pháp lý | API-09-157, API-09-158 | `RetentionSchedule` | BR-09-039 | EVT-09-20 | ERR-09-059 |
| Duyệt xóa mật mã tenant | API-09-161 | `RetentionSchedule` | BR-09-041 | EVT-09-21 | ERR-09-060, 005 |
| Tiếp nhận, xác minh, trả lời yêu cầu chủ thể | API-09-165, API-09-167, API-09-175 | `SubjectRequest` | BR-09-042, 043, 045 | EVT-09-22, EVT-09-25 | ERR-09-062, 063, 064, 065, 068 |
| Ghi nhận, rút sự đồng ý | API-09-188, API-09-189 | `ConsentRecord` | BR-09-049, 050, 051 | EVT-09-27, EVT-09-28 | ERR-09-071, 072 |
| Duyệt hồ sơ đánh giá tác động | API-09-197 | `DpiaRecord` | BR-09-052, 053 | EVT-09-29 (nhắc rà soát) | ERR-09-073, 074 |
| Ghi nhận, đánh giá, thông báo vi phạm | API-09-203, API-09-206, API-09-209 | `BreachCase` | BR-09-054, 055, 056 | EVT-09-30, EVT-09-31, EVT-09-32 | ERR-09-075, 076, 077 |

: Lệnh chính của PH-09

Data plane có các thao tác chỉ đọc và áp dụng: quyết định mục đích (`purpose:decide`, API-09-227), kế hoạch che (`mask-plans:resolve`, API-09-228), áp che bản tin (`messages:apply`, API-09-229), kiểm phân loại (`classification:check`, API-09-231), báo lượt khai thác (`usage-events:report`, API-09-237); dải API-09-227…237, lỗi ERR-09-101…113.

### 4.2. Truy vấn và mô hình đọc

Điểm khác của PH-09 là data plane trả lời từ **bản chụp bất biến trong bộ nhớ** (`PolicySnapshot`) với ba chỉ mục: chấp thuận `ACTIVE` theo (HTTT, mục đích, hợp đồng), kế hoạch che theo (vai trò, mục đích, kênh, hợp đồng) và mức phân loại theo đường dẫn trường. Bản chụp thay nguyên khối, nạp từ CSDL và làm mới theo sự kiện EVT-09-01, 06, 07, 08, 09, 12; data plane khởi động và phục vụ được kể cả khi CSDL tạm mất. Nếu không có kế hoạch che và không có bản chụp còn hạn: đường đọc trả chỉ trường `PUBLIC` kèm `X-Datahub-Masking: fallback`, đường luồng đóng an toàn (BR-09-027). Control plane có bảng điều khiển tuân thủ, báo cáo khai thác theo mục đích, danh mục phân loại có lịch sử, xuất sổ ROPA. Bản sao chỉ đọc giữ từ BC khác: danh sách phân loại do PH-06, PH-08 đăng ký (qua `register`), tín hiệu sự cố từ PH-18.

### 4.3. Sự kiện miền

Ghi bằng outbox cùng giao dịch, `partition_key = tenantId` (SDD §8.2); sự kiện thu hồi (EVT-09-07, 08, 12) đi hàng đợi ưu tiên thăm dò 200 ms để đạt mốc 15 giây. Sự kiện chỉ mang mã, trạng thái, thời điểm (BR-09-025).

| EVT | Topic (sau `{tenant}.privacy.`) | Phát khi | Khóa phân vùng | Bên nghe (PH) |
|---|---|---|---|---|
| EVT-09-01 | `classification.changed.v1` | Phân loại đổi | `tenantId` | PH-02, 04, 06, 08, 13, 17 |
| EVT-09-02 | `classification.scan-finished.v1` | Quét xong | `tenantId` | PH-13 |
| EVT-09-03 | `contract-level.changed.v1` | Mức hợp đồng đổi | `tenantId` | PH-02, 03, 04, 10, 17 |
| EVT-09-04 | `activity.activated.v1` | Hoạt động xử lý `ACTIVE` | `tenantId` | PH-13 |
| EVT-09-05 | `purpose-request.submitted.v1` | Yêu cầu khai thác gửi thẩm định | `tenantId` | PH-11, chủ quản dữ liệu |
| EVT-09-06 | `purpose-grant.approved.v1` | Chấp thuận | `tenantId` | PH-02, 03, 12, HTTT |
| EVT-09-07 | `purpose-grant.suspended.v1` | Tạm dừng | `tenantId` | PH-02, 03, 12 |
| EVT-09-08 | `purpose-grant.revoked.v1` | Thu hồi | `tenantId` | PH-02, 03, 04, 12, 14 |
| EVT-09-09 | `purpose-grant.expired.v1` | Hết hạn | `tenantId` | PH-02, 03, 12 |
| EVT-09-10 | `purpose-grant.expiring.v1` | Sắp hết hạn | `tenantId` | thông báo HTTT, chủ quản |
| EVT-09-11 | `bundle.published.v1` | Phát hành bundle | `tenantId` | PH-12 (OPA), PH-03, PH-13 |
| EVT-09-12 | `mask-policy.activated.v1` | Kích hoạt chính sách che | `tenantId` | PH-03, 04, 06, 14, 19 |
| EVT-09-13 | `usage.anomaly-detected.v1` | Khai thác bất thường | `tenantId` | PH-13, 18, SO |
| EVT-09-14 | `secret-label.blocked.v1` | Chặn dữ liệu nhãn bí mật | `tenantId` | PH-13, 18, SO |
| EVT-09-15 | `reveal.granted.v1` | Cấp phiếu xem đầy đủ | `tenantId` | PH-13, SO |
| EVT-09-16 | `pseudonym-key.state-changed.v1` | Khóa giả danh đổi trạng thái | `tenantId` | PH-13, 18 |
| EVT-09-17 | `reidentification.executed.v1` | Đã khôi phục giá trị gốc | `tenantId` | PH-13, SO |
| EVT-09-18 | `dataset.status-changed.v1` | Tập ẩn danh đổi trạng thái | `tenantId` | PH-17, 13 |
| EVT-09-19 | `retention.task-finished.v1` | Tác vụ lưu giữ xong | `tenantId` | PH-13, 18 |
| EVT-09-20 | `legal-hold.changed.v1` | Giữ pháp lý đổi | `tenantId` | PH-06, 13, 19 |
| EVT-09-21 | `crypto-shred.completed.v1` | Đã xóa mật mã tenant | `tenantId` | PH-20, 13 |
| EVT-09-22 | `dsr.received.v1` | Nhận yêu cầu chủ thể | `tenantId` | PH-06, 19, 13 |
| EVT-09-23 | `dsr.due-soon.v1` | Sắp tới hạn | `tenantId` | SO, Việc của tôi |
| EVT-09-24 | `dsr.overdue.v1` | Quá hạn | `tenantId` | SO, PH-13 |
| EVT-09-25 | `dsr.closed.v1` | Đóng yêu cầu | `tenantId` | PH-06, 13 |
| EVT-09-26 | `dsr.restriction-changed.v1` | Hạn chế xử lý đổi | `tenantId` | PH-06, 19, 14 |
| EVT-09-27 | `consent.given.v1` | Ghi nhận đồng ý | `tenantId` | HTTT có tiện ích liên quan |
| EVT-09-28 | `consent.withdrawn.v1` | Rút đồng ý | `tenantId` | HTTT liên quan, PH-13 |
| EVT-09-29 | `dpia.review-due.v1` | Tới hạn rà soát hồ sơ | `tenantId` | SO, Việc của tôi |
| EVT-09-30 | `breach.recorded.v1` | Ghi nhận vi phạm | `tenantId` | SO, PH-13, 18 |
| EVT-09-31 | `breach.deadline-near.v1` | Gần hết 72 giờ | `tenantId` | SO, TA, PH-18 |
| EVT-09-32 | `breach.notified.v1` | Đã thông báo Cục A05 | `tenantId` | PH-13 |
| (kiểm toán) | `audit.recorded.v1` | Ghi vết thao tác bảo vệ dữ liệu | `tenantId` | PH-13 |

: Sự kiện miền của PH-09

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| Đăng ký phân loại từ PH-06, PH-08 | Tạo `DataElement` và phân loại `PROPOSED` (`ClassificationLookupApi.register`) | Qua `inbox_event`; không tự `CONFIRMED` (BR-09-003) |
| Sự cố có DLCN từ PH-18 | Mở hoặc nhập vụ việc vi phạm | Có thể nhập tay |
| Hoàn tất tác vụ DSR từ PH-06, PH-19 | Đóng tác vụ con `SubjectTask` | `retention:purge` và tác vụ con mang khóa idempotency |
| Sự kiện chính sách của chính PH-09 (EVT-09-01, 06, 07, 08, 09, 12) | `PolicySnapshot` thay bản chụp trong data plane | Thu hồi tới điểm thực thi ≤ 15 giây |
| Nhận lượt khai thác từ PEP (`usage-events:report`) | `UsageCounter` đếm, `AnomalyDetector` cảnh báo | Vượt hạn ngạch thì cảnh báo ≤ 5 phút (BR-09-020) |
| Hết hạn lịch lưu giữ | `RetentionTaskRunner` xóa, giả danh hoặc ẩn danh theo lịch | Bỏ qua đối tượng đang giữ pháp lý |

Mọi consumer chống trùng bằng `ce_id`; trước khi xử lý ghi `inbox_event` theo (tenant, consumer, event_id).

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu quan hệ DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PH-06 Dữ liệu chủ | Hai chiều | Customer–Supplier (PH-06 là khách), PH-09 hỏi lại `MdmGoldenLookupApi` cho DSR | `PrivacyDecisionApi`, `MaskPlanApi`, EVT-09-01, 12, 20, 22, 25, 26 | Xem điểm lệch mục 9 về phụ thuộc vòng |
| PH-08 Chất lượng dữ liệu | Hạ nguồn | Open Host Service | `ClassificationLookupApi`, EVT-09-01 | PH-08 đề xuất phân loại CDE ở `PROPOSED` |
| PH-04 Tích hợp | Hạ nguồn | Open Host Service + Published Language | `mask-plans:resolve`, `messages:apply`, `classification:check` | Đóng an toàn khi hết đệm |
| PH-02, PH-03 | Hai chiều | Customer–Supplier | FR-09-022, EVT-09-03, 06…09 | Chặn kích hoạt hợp đồng `SENSITIVE` khi chưa có chấp thuận |
| PH-14 Kết nối quốc gia | Hạ nguồn | Open Host Service | `purpose:decide`, `classification:check` (`OUT_OF_PROVINCE`), EVT-09-08, 12, 26 | PH-14 không gửi nếu kiểm không trả lời, p95 ≤ 200 ms |
| PH-19 Thanh toán | Hạ nguồn | Open Host Service | tác vụ DSR, EVT-09-12, 20, 22, 26 | |
| PH-12 Định danh, phân quyền | Hạ nguồn | Published Language | Bundle OPA ký, EVT-09-06…09, 11 | OPA nạp bundle; bundle cũ còn hiệu lực đến `validUntil` |
| PH-13 Giám sát, kiểm toán | Hạ nguồn | Published Language | Kênh `audit.recorded` và hầu hết EVT-09 | Thao tác đặc quyền bị từ chối nếu không ghi được (ERR-09-010) |
| PH-17 Trợ lý AI | Hạ nguồn | Published Language | EVT-09-01, 03, 18; API-09-137 | Chỉ dữ liệu ẩn danh cho AI (BR-09-037) |
| PH-18, PH-20, PH-11 | Hạ nguồn | Published Language | EVT-09-13, 14, 16, 19, 30, 31 (PH-18); EVT-09-21 (PH-20); EVT-09-05, 23 (PH-11) | |
| PH-07 Danh mục | Thượng nguồn | Customer–Supplier | `rdm::api` | Danh mục mức, loại dữ liệu, mục đích |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md). PH-09 là thượng nguồn về chính sách của gần mọi BC.

## 6. Hợp đồng

- OpenAPI: [`ph09/openapi-privacy.yaml`](../../../datahub-docs/03-thiet-ke/api/ph09/openapi-privacy.yaml); gốc `/api/privacy/v1` cho control plane; data plane ở máy chủ nội bộ `privacy-decide.dh-data.svc:8443` (mTLS, API-09-227…237).
- AsyncAPI: [`ph09/asyncapi-privacy.yaml`](../../../datahub-docs/03-thiet-ke/api/ph09/asyncapi-privacy.yaml), 32 kênh sự kiện và kênh kiểm toán.
- Dải lỗi ERR-09-001…081 (control plane), ERR-09-101…113 (data plane); các mã ERR-09-009, 010 (phụ thuộc, kiểm toán) dùng chung.
- Quy tắc riêng: lệnh tạo và chuyển trạng thái nhận `Idempotency-Key`, khác thân trả ERR-09-081; sửa dùng `If-Match` (ERR-09-004); data plane không đòi `Idempotency-Key` và đệm quyết định ≤ 15 giây; lỗi trả không nêu trường mang nhãn `STATE_SECRET` (BR-09-005); phân quyền PERM-09-* kèm `PERM-09-unmask`, `PERM-09-reidentify` (D02-08).

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Chính sách quyền riêng tư giữ bất biến

  @BR-09-001 @FR-09-004
  Kịch bản: Trường chưa xác nhận phân loại được xử lý như nhạy cảm
    Biết phần tử "hoTen" của hợp đồng "HO_TICH_V1" ở tenant T68 có phân loại "PROPOSED"
    Khi tính mức của hợp đồng
    Thì mức hợp đồng là "SENSITIVE" kèm cờ "provisional"

  @BR-09-003 @FR-09-004
  Kịch bản: Người đề xuất không tự xác nhận phân loại
    Biết "ds01" đã đề xuất phân loại "RESTRICTED" cho một trường
    Khi chính "ds01" gửi lệnh xác nhận
    Thì hệ thống trả lỗi ERR-09-005 và phân loại vẫn "PROPOSED"

  @BR-09-015 @FR-09-017
  Kịch bản: Chấp thuận không gia hạn ngầm và không quá ba lần
    Biết chấp thuận đã được gia hạn 3 lần
    Khi người dùng gửi lệnh gia hạn lần thứ tư
    Thì hệ thống trả lỗi ERR-09-031

  @BR-09-017 @FR-09-017 @FR-09-019
  Kịch bản: Thu hồi chấp thuận có hiệu lực tại điểm thực thi trong 15 giây
    Biết chấp thuận "ACTIVE" cho HTTT "HT-TUPHAP" với mục đích "TTHC-HO-TICH"
    Khi DO thu hồi chấp thuận đó
    Thì EVT-09-08 được phát và sau 15 giây lệnh quyết định mục đích trả "DENY" với lỗi ERR-09-102

  @BR-09-005 @FR-09-007
  Kịch bản: Nhãn bí mật nhà nước chặn toàn bộ bản tin
    Biết một trường của bản tin mang nhãn "STATE_SECRET"
    Khi luồng PH-04 gọi áp che bản tin
    Thì kết quả là ERR-09-101 và thân lỗi không nêu trường nào mang nhãn

  @BR-09-032 @FR-09-033
  Kịch bản: Khôi phục giá trị gốc cần ba người khác nhau
    Biết đề nghị khôi phục do "do01" lập và "do02" đã duyệt cấp một
    Khi "do02" gửi tiếp lệnh duyệt cấp hai
    Thì hệ thống trả lỗi ERR-09-005 và đề nghị vẫn "PENDING_L2"

  @BR-09-054 @FR-09-059
  Kịch bản: Đồng hồ 72 giờ không tạm dừng
    Biết vụ vi phạm có "detectedAt" cách đây 70 giờ và chưa thông báo Cục A05
    Khi người dùng tạm dừng vụ việc để điều tra
    Thì đồng hồ vẫn chạy và EVT-09-31 được phát
```

### 7.2. Kiểm thử hợp đồng

| Cặp (bên dùng → bên cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| PH-04 → PH-09 data plane (`mask-plans:resolve`, `messages:apply`) | Pact HTTP | Kế hoạch đúng; đóng an toàn khi PH-09 không trả lời; p95 theo NFR-09-001 |
| PH-14 → PH-09 (`classification:check`, `purpose:decide`) | Pact HTTP | `egressBlocked` đúng, p95 ≤ 200 ms (NFR-09-027) |
| PH-06, PH-08 → PH-09 (`ClassificationLookupApi`) | Spring Modulith test | Chỉ qua `privacy::api`; p95 ≤ 100 ms (NFR-09-002) |
| Lược đồ EVT-09-01…32 | Apicurio BACKWARD | Không khóa `value`, `identifier`; chỉ mã, trạng thái, thời điểm |
| Bundle OPA | Kiểm thử chính sách Rego (tương đương 100%) | Bundle ký, hạn 60 phút; OPA từ chối bundle sai chữ ký |
| PH-02, PH-03 → PH-09 (`activation-checks`, API-09-088) | Pact HTTP | Chặn kích hoạt hợp đồng `SENSITIVE` thiếu chấp thuận (ERR-09-035) |

### 7.3. Kịch bản sẵn có

[`05-kiem-thu/test-case/ph09/gherkin/`](../../../datahub-docs/05-kiem-thu/test-case/ph09/gherkin/): 42 tệp TS-09-nn và một tệp nghiệm thu người dùng. Tiêu biểu: TS-09-01 (danh mục mức phân loại), TS-09-04 (quét trường nghi DLCN), TS-09-07 (sổ hoạt động xử lý), TS-09-10 (thẩm định chấp thuận), TS-09-13 (quyết định mục đích trực tuyến), TS-09-16 (kiểu che, chính sách che), TS-09-19 (áp che bản tin PH-04), TS-09-22 (miền giả danh, vòng đời khóa), TS-09-25 (ẩn danh hóa, k ≥ 10), TS-09-28 (giữ pháp lý, xóa mật mã), TS-09-37 (không lộ DLCN ở sự kiện, tệp xuất), TS-09-40 (hiệu năng).

## 8. Bắt đầu phát triển

Cây `vn.datahub.data.privacy` (SDD §3.1): `api/` (`PrivacyDecisionApi`, `MaskPlanApi`, `ClassificationLookupApi`, `ConsentLookupApi`, `PseudonymApi`), `events/` (EVT-09-01…32), `internal/` gồm `classification`, `scanner`, `ropa`, `purpose`, `policy`, `pseudonym`, `anonymize`, `retention`, `dsr`, `consent`, `dpia`, `breach`, `decision`, `bundle`, `reporting`, `crypto`, `audit`, `web`, `persistence`, `config`. Ngoài cây: `libs/dh-privacy-client/` (PEP) và `apps/data/jobs/privacy-arx/` (ARX, ảnh tối giản).

Ba luật ArchUnit riêng: chỉ `internal.crypto`, `internal.audit` gọi OpenBao; giá trị DLCN rõ chỉ ở biến cục bộ của `RevealService`, `ReidentificationService`, `SubjectHasher`; `dh-privacy-client` không import `internal`. Gói `decision` chỉ phụ thuộc `persistence` ở chế độ đọc để data plane tự khởi động từ bản chụp.

Theo mẫu PH-07 ([PH-07 mục 8](PH07-danh-muc.md#8-bắt-đầu-phát-triển)): tenant từ JWT, RLS phiên, `ETag` + `If-Match`, outbox kiểm toán cùng giao dịch, kiểm thử rò rỉ chéo tenant. ADR liên quan: ADR-001, 003, 004, 006, 041, 042, 046 (phát hành chính sách che); SEC-32, 36, 37, 38, 39 (log, bundle ký, ROPA, k-ẩn danh, sao lưu).

Lộ trình SDD §13.1: M1 `classification`, `scanner`, `crypto`, `audit` → M2 `purpose`, `bundle`, `decision`, `dh-privacy-client` (thu hồi ≤ 15 giây) → M3 `policy` che, `pseudonym` → M4 `ropa`, `dpia`, `consent`, `retention` → M5 `dsr`, `breach`, `reporting`, `anonymize` → M6 chuyển PH-14, PH-19, DR (RTO 30 phút, RPO 5 phút).

Task đầu tiên (D04-03): TK-SPEC-09-001 gói đặc tả, TK-SPEC-09-002 khóa hợp đồng, TK-DB-09-001 khung schema, TK-DB-09-002 bảng phân loại, TK-SEC-09-001 chính sách PERM-09-*, TK-BE-09-000 khung module, TK-BE-09-001 (FR-09-001) trở đi; nhóm quyết định: TK-BE-09-019 (quyết định mục đích trực tuyến), TK-BE-09-018 (bundle). PH-09 thuộc PD4 nên làm trước PH-06 (PD5). Cổng CI-1…9 áp dụng, kèm kiểm thử Rego tương đương và kiểm thử không lộ DLCN.

## 9. Giả định và điểm cần đồng bộ

- Giả định wiki: cột "Khóa phân vùng" đều `tenantId` theo SDD §8.2 (`partition_key = tenantId`); khác với PH-06 giữ thứ tự theo bản ghi vàng.
- Giả định của tài liệu gốc (giữ nguyên): hạn trả lời yêu cầu chủ thể 10 ngày làm việc chờ Q09-02 (BR-09-043).
- Lệch: PH-06 SDD §3.1 khai `allowedDependencies = {"rdm::api","privacy::api","shared"}` cho `mdm`, còn PH-09 SDD §3.1 khai `{"mdm::api","rdm::api","shared"}` cho `privacy`; hai chiều này tạo chu trình phụ thuộc module mà Spring Modulith cấm. Cần chốt một chiều (gợi ý: PH-09 chỉ giữ SPI và sự kiện, PH-06 gọi `privacy::api`) trước khi viết `ApplicationModules.verify()`.
- Lệch: SDD §8.3 nói gọi lặp cùng `Idempotency-Key` khác thân trả `422`, FRS ERR-09-081 và BR-09-061 ghi `409`; theo FRS.
- Lệch: PH-06 SDD §3.3 liệt kê `MdmGoldenLookupApi` dùng bởi PH-08, PH-09, nhưng PH-09 SDD §3.1 khai phụ thuộc `mdm::api` chỉ để hỏi DSR; chưa rõ PH-09 gọi phương thức nào, cần làm rõ khi hiện thực FR-09-047.
