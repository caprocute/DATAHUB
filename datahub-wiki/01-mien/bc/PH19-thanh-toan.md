---
trang: bc/PH19
ten: Thanh toán điện tử
phan_he: PH-19
ngu_canh: Payment
nguon: D02-03-PH19 (FRS, khung truy vết), D03-02-PH19 (SDD), D03-03-PH19 (CSDL), D03-04-PH19 (API), api/ph19/openapi-payment-admin.yaml, openapi-payment-partner.yaml, openapi-payment-callback.yaml, asyncapi-payment.yaml, test-case/ph19/gherkin
cap_nhat: 2026-12-01
---

# PH-19 · Thanh toán điện tử (bounded context `Payment`)

> Trang điều hướng. Nguồn sự thật: [FRS](../../../datahub-docs/02-yeu-cau/frs/D02-03-PH19-frs-thanh-toan.md) · [SDD](../../../datahub-docs/03-thiet-ke/sdd/D03-02-PH19-sdd-thanh-toan.md) · [CSDL](../../../datahub-docs/03-thiet-ke/csdl/D03-03-PH19-csdl-thanh-toan.md) · [API](../../../datahub-docs/03-thiet-ke/api/D03-04-PH19-api-thanh-toan.md) · OpenAPI [admin](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-admin.yaml), [partner](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-partner.yaml), [callback](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-callback.yaml) · [AsyncAPI](../../../datahub-docs/03-thiet-ke/api/ph19/asyncapi-payment.yaml). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt

PH-19 là cổng thanh toán trung gian của tỉnh. Các HTTT (đối tác) gọi một API duy nhất để thu phí, lệ phí; Datahub ghi nhận giao dịch, nhận kết quả có xác minh từ nhà cung cấp (NCC), báo lại cho HTTT bằng webhook ký, hoàn tiền có phê duyệt và đối soát hằng ngày. PayGov (Nền tảng thanh toán của Cổng Dịch vụ công quốc gia) là hệ ngoài: lõi nghiệp vụ không biết PayGov, chỉ biết cổng `PaymentProviderPort`, adapter PayGov là lớp chống nhiễm (ADR-040). Phân hệ chạy ở DU riêng với cụm `pg-payment` riêng nên công dân vẫn thanh toán khi control plane ngừng.

| Mục | Giá trị |
|---|---|
| Miền con | Hỗ trợ |
| Nhóm DFD | 5.0 Thanh toán |
| DU | `dh-payment` (vùng Z3, tầng phục hồi `TPH-0`; ba vai trò `api`, `callback`, `worker` trong một ảnh) |
| Package | `vn.datahub.payment.{provider, catalog, partner, transaction, callback, refund, reconciliation, approval, notification, reporting, config, migration, audit}` |
| Schema | `ph19_payment` trên cụm `pg-payment` (không dùng `pg-core`) |
| Nhóm REST | Quản trị `/api/payment/v1`; đối tác `/api/payment-partner/v1`; callback `/api/payment-callback/v1` |
| Miền topic | `{tenant}.payment.*` |
| Đợt | Theo kế hoạch D04-03, PH-19 mở ở PD4 |

## 2. Ngôn ngữ chung

| Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với |
|---|---|---|---|
| Nhà cung cấp (NCC) | `payment_provider` (EN-19-01) | Một kết nối tới nền tảng thanh toán; PayGov là loại `PAYGOV` | Đối tác |
| Adapter | `PayGovAdapter` qua `PaymentProviderPort` | Lớp dịch mô hình nội bộ và đặc tả NCC (ADR-040) | Adapter của PH-05 |
| Đối tác | `payment_partner` (EN-19-06) | HTTT của tỉnh được gọi PH-19, gắn một HTTT của PH-01 | Người nộp |
| Dịch vụ thanh toán | `payment_service` (EN-19-05) | Khoản thu gắn đúng một NCC và mã danh mục PH-07 (BR-19-008, BR-19-009) | Dịch vụ của PH-02 |
| Giao dịch | `payment_transaction` (EN-19-10) | Một lần thu, mã `transaction_code` theo BR-19-002 | Giao dịch cơ sở dữ liệu |
| IPN | `callback_inbox` (EN-19-13) | Thông báo kết quả từ máy chủ NCC, ghi nguyên văn rồi xử lý | Lượt quay về của người nộp (chỉ hiển thị) |
| Kết thúc mềm | `FAILED`, `CANCELLED`, `EXPIRED` | Trạng thái kết thúc nhưng có thể về `SUCCEEDED` (BR-19-015, BR-19-018) | Kết thúc cứng `REFUNDED` |
| Thanh toán muộn | `late_paid` | Kết quả thành công đến sau khi `CANCELLED` hoặc `EXPIRED` (BR-19-018) | Chênh lệch |
| Yêu cầu hoàn | `refund_request` (EN-19-15) | Hoàn một phần hoặc toàn phần, có phê duyệt (BR-19-022, BR-19-023) | Hủy giao dịch |
| Phiên đối soát | `reconciliation_session` (EN-19-17) | So khớp dữ liệu một NCC cho một ngày | Đối soát PH-16 |
| Chênh lệch | `discrepancy` (EN-19-19) | Dòng không khớp hoặc IPN bất thường, có vòng đời | Lỗi nghiệp vụ |
| Đề nghị phê duyệt | `approval_request` (EN-19-16) | Máy trạng thái bốn mắt dùng chung (ADR-046) | Phê duyệt tham số PH-18 |
| Chế độ định tuyến | `LEGACY`, `SHADOW`, `DATAHUB` | Trạng thái chuyển đổi của đối tác (BR-19-034) | Định tuyến APISIX |
| `connectionKey` | khóa 32 ký tự trong đường dẫn callback | Xác định tenant và kết nối của callback (ADR-045) | Khóa API |

## 3. Mô hình miền

### 3.1. Aggregate

Bảng EN theo FRS (EN-19-01…25) khớp với bảng CSDL. Khóa đồng thời: cột `version` và `If-Match`; mọi lệnh tạo từ đối tác bắt buộc `Idempotency-Key` (ERR-19-002).

| Aggregate (gốc) | Thực thể, VO bên trong | Bất biến | Ranh giới nhất quán |
|---|---|---|---|
| `PaymentProvider` | `provider_credential` (EN-19-02), `provider_check_run` (EN-19-03), `provider_result_mapping`, `callback_route` | Kích hoạt khi đủ checklist bốn điều kiện (BR-19-010) và bốn mắt (BR-19-011); đổi kết nối chỉ hiệu lực sau kiểm tra thành công (BR-19-026); ngừng hẳn khi không còn việc dở (BR-19-027); mã chưa biết luôn ra `UNKNOWN` | Một NCC; bí mật chỉ là tham chiếu OpenBao |
| `PaymentService` | `payment_service_group` (EN-19-04) | Đúng một NCC (BR-19-008); `ACTIVE` khi NCC `ACTIVE` và mã PH-07 còn hiệu lực (BR-19-009) | Một dịch vụ |
| `PaymentPartner` | `partner_client` (EN-19-07), `partner_service_grant` (EN-19-08), `partner_webhook_endpoint` (EN-19-09), `partner_quota_usage` | Một chế độ định tuyến (BR-19-034); hạn mức ngày (BR-19-005) | Một đối tác |
| `PaymentTransaction` | `transaction_event` (EN-19-11), `transaction_adjustment`, `transaction_order_guard`, `idempotency_record` (EN-19-12) | Số tiền nguyên dương VND (BR-19-001); mỗi `partner_order_id` tối đa một giao dịch sống (BR-19-007); trạng thái cuối chỉ từ nguồn có xác thực (BR-19-014); lịch sử bất biến (BR-19-030); không lưu thẻ, OTP (BR-19-032) | Một giao dịch; `TransactionStateMachine`; sự kiện có `sequence` tăng dần (BR-19-021) |
| `RefundRequest` | tham chiếu giao dịch | Chỉ giao dịch `SUCCEEDED` hoặc `PARTIALLY_REFUNDED`, không thử, trong hạn; tổng hoàn ≤ số tiền gốc (BR-19-022); từ ngưỡng cần hai người (BR-19-023) | Một yêu cầu hoàn |
| `ReconciliationSession` | `recon_provider_line`, `reconciliation_item` (EN-19-18), `discrepancy` (EN-19-19) | Ngày đối soát theo `paid_at` giờ Việt Nam (BR-19-025); so khớp dung sai 0 đ (BR-19-028); phiên đã chốt bất biến (BR-19-030) | Một phiên (NCC, ngày, `run_no`) |
| `ApprovalRequest` | quyết định | Người duyệt khác người lập (BR-19-011) | Một đề nghị |
| `WebhookDelivery` | lịch thử lại | Lịch 11 lần rồi `EXHAUSTED` (BR-19-020) | Một lần gửi |
| `TenantPaymentConfig` | phiên bản cấu hình, `legacy_mapping` (EN-19-25) | Cấu hình có ngày hiệu lực | Một tenant |

```mermaid
classDiagram
  PaymentProvider "1" --> "*" ProviderCredential
  PaymentService ..> PaymentProvider : ID NCC
  PartnerServiceGrant ..> PaymentService : ID dịch vụ
  PaymentPartner "1" --> "*" PartnerServiceGrant
  PaymentPartner "1" --> "*" WebhookEndpoint
  PaymentTransaction ..> PaymentPartner : ID đối tác
  PaymentTransaction ..> PaymentService : ID dịch vụ
  PaymentTransaction "1" --> "*" TransactionEvent
  RefundRequest ..> PaymentTransaction : ID giao dịch
  ReconciliationSession "1" --> "*" ReconciliationItem
  ReconciliationSession "1" --> "*" Discrepancy
  Discrepancy ..> PaymentTransaction : mã giao dịch
```

Các aggregate tham chiếu nhau bằng ID; mã danh mục PH-07 và HTTT PH-01 là chuỗi kiểm ở dịch vụ, không khóa ngoại chéo phân hệ.

### 3.2. Vòng đời

Máy trạng thái trung tâm là giao dịch (FRS §4.2, khung truy vết §7.4). Bộ trạng thái là nội bộ Datahub, cờ đối soát `recon_status` tách riêng (GĐ-03).

```mermaid
stateDiagram-v2
  [*] --> CREATED
  CREATED --> PENDING: NCC khởi tạo thành công
  CREATED --> FAILED: NCC từ chối khởi tạo
  CREATED --> CANCELLED: Hủy
  CREATED --> EXPIRED: Quá hạn
  PENDING --> SUCCEEDED: IPN hoặc truy vấn thành công
  PENDING --> FAILED: IPN hoặc truy vấn thất bại
  PENDING --> CANCELLED: Hủy
  PENDING --> EXPIRED: Quá hạn
  CANCELLED --> SUCCEEDED: Thanh toán muộn
  EXPIRED --> SUCCEEDED: Thanh toán muộn
  FAILED --> SUCCEEDED: Xử lý chênh lệch đã duyệt
  SUCCEEDED --> FAILED: Xử lý chênh lệch đã duyệt
  SUCCEEDED --> PARTIALLY_REFUNDED: Hoàn một phần
  SUCCEEDED --> REFUNDED: Hoàn toàn phần
  PARTIALLY_REFUNDED --> PARTIALLY_REFUNDED: Hoàn thêm
  PARTIALLY_REFUNDED --> REFUNDED: Tổng hoàn bằng gốc
```

Ba nhóm: đang xử lý (`CREATED`, `PENDING`), kết thúc mềm có thể đảo (`FAILED`, `CANCELLED`, `EXPIRED`), sau hoàn tiền. Trạng thái cuối chỉ đến từ IPN đã xác minh, truy vấn NCC có xác thực hoặc xử lý chênh lệch đã duyệt (BR-19-014); không khớp số tiền thì cách ly (BR-19-015).

Các máy khác (FRS §4.2 và khung §7): NCC, dịch vụ, đối tác (`DRAFT` → `PENDING_APPROVAL` → `ACTIVE` ⇄ `SUSPENDED` → `RETIRED` hoặc tương đương), yêu cầu hoàn, phiên đối soát (có chốt và mở lại), chênh lệch, lần gửi webhook, đề nghị phê duyệt; xem FRS để biết chuyển cụ thể.

### 3.3. Value object và kiểu chuẩn

| Value object | Nội dung | Mã |
|---|---|---|
| `Money` (`T-MONEY`) | Số nguyên dương VND ≤ 999.999.999.999 trong `[min_amount, max_amount]` của dịch vụ | BR-19-001 |
| `TxnCode` | Mã tenant, `yyMMdd`, 10 ký tự Base32 Crockford, ví dụ `T68261121K7M2Q9XW4P` | BR-19-002 |
| `IdempotencyKey` | 16 đến 64 ký tự `[A-Za-z0-9_-]`; phạm vi (tenant, client, method, path); so băm SHA-256 thân yêu cầu | BR-19-006 |
| Thời hạn | `expires_at = created_at + thời hạn` theo dịch vụ hoặc tenant | BR-19-003 |
| `sequence` | Số thứ tự tăng dần của sự kiện và webhook; khóa phân vùng `transaction_id` | BR-19-021 |
| Ngày đối soát | Ngày lịch UTC+7 theo `paid_at` | BR-19-025 |
| Quy tắc che | Họ tên, điện thoại, thư điện tử che mặc định khi PH-09 không trả chính sách | BR-19-031 |
| Cờ `is_test` | Giao dịch thử loại khỏi báo cáo, hạn mức, đối soát chính thức | BR-19-033 |

Kiểu chuẩn T-* của D00-01 §5: `T-MONEY`, UUIDv7, `tenant_id`, `version`, `timestamptz`.

## 4. Hành vi

### 4.1. Lệnh

Ba nhóm API: quản trị (`API-19-0nn`), đối tác (`API-19-1nn`), callback (`API-19-2nn`). Lỗi chính theo dải ERR-19-001…099 (FRS); danh mục đầy đủ ở [danh mục OpenAPI](../../03-hop-dong/02-danh-muc-openapi.md).

| Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính |
|---|---|---|---|---|---|
| Tạo giao dịch (đối tác) | API-19-101 `POST /payments` | `PaymentTransaction` | Kiểm 15 bước theo BR-19-004; BR-19-005, BR-19-006, BR-19-007 | EVT-19-05, EVT-19-06 hoặc EVT-19-08 | ERR-19-002, ERR-19-005, ERR-19-008, ERR-19-013, ERR-19-015, ERR-19-017, ERR-19-018, ERR-19-019 |
| Hủy giao dịch (đối tác) | API-19-104 `POST /payments/{transactionCode}/cancellations` | `PaymentTransaction` | BR-19-019 | EVT-19-09 | ERR-19-021 |
| Lập yêu cầu hoàn (đối tác) | API-19-105 `POST /refunds` | `RefundRequest` | BR-19-022 | EVT-19-11 | ERR-19-029, ERR-19-030, ERR-19-031, ERR-19-032 |
| Mặt nạ API hệ cũ | API-19-110 `POST /legacy-compat/{operation}` | `PaymentTransaction` | BR-19-034 | như API-19-101 | ERR-19-006 |
| Nhận IPN | API-19-201 `POST /paygov/{connectionKey}/ipn` | `PaymentTransaction` | Chữ ký, nonce, thời gian (BR-19-014, BR-19-015) | EVT-19-07, EVT-19-08, EVT-19-17 | ERR-19-024, ERR-19-025, ERR-19-026, ERR-19-027, ERR-19-028 |
| Nhận IPN hoàn tiền | API-19-203 `…/refund-ipn` | `RefundRequest` | BR-19-024 | EVT-19-13, EVT-19-14 | ERR-19-024 |
| Thông báo dữ liệu đối soát | API-19-204 `…/reconciliation-notices` | `ReconciliationSession` | BR-19-025 | EVT-19-15 | ERR-19-024 |
| Khai báo NCC | API-19-002 `POST /providers` | `PaymentProvider` | Trùng mã | EVT-19-01 | ERR-19-038 |
| Kiểm tra kết nối | API-19-009 `…/connection-tests` | `PaymentProvider` | BR-19-010 | EVT-19-02 | ERR-19-022 |
| Đề nghị kích hoạt hoặc ngừng NCC | API-19-012 `…/lifecycle-requests` | `ApprovalRequest` | BR-19-010, BR-19-027 | EVT-19-01 | ERR-19-035, ERR-19-036 |
| Quyết định phê duyệt | API-19-050 `POST /approval-requests/{approvalId}/decisions` | `ApprovalRequest` | BR-19-011 | theo đối tượng | ERR-19-033, ERR-19-034 |
| Kích hoạt dịch vụ | API-19-025 `…/services/{serviceId}/activations` | `PaymentService` | BR-19-009 | EVT-19-03 | ERR-19-039 |
| Cấp client đối tác | API-19-037 `…/partners/{partnerId}/clients` | `PaymentPartner` | Cấp tại PH-12 | EVT-19-04 | ERR-19-005 |
| Gán dịch vụ, hạn mức | API-19-040 `PUT …/service-grants/{serviceId}` | `PaymentPartner` | Hạn mức | không | ERR-19-009 |
| Đề nghị đổi chế độ định tuyến | API-19-047 `…/routing-mode-requests` | `PaymentPartner` | BR-19-034 | EVT-19-04 | ERR-19-006 |
| Đồng bộ trạng thái thủ công | API-19-053 `…/transactions/{transactionId}/status-syncs` | `PaymentTransaction` | BR-19-014 | EVT-19-07 hoặc khác | ERR-19-023 |
| Hủy giao dịch (cán bộ) | API-19-055 `…/cancellations` | `PaymentTransaction` | BR-19-019 | EVT-19-09 | ERR-19-021 |
| Xử lý lại IPN | API-19-058 `POST /callbacks/{callbackId}/replays` | `PaymentTransaction` | BR-19-015 | theo kết quả | ERR-19-026 |
| Thực thi hoàn tiền | API-19-062 `…/refunds/{refundId}/executions` | `RefundRequest` | BR-19-023, BR-19-024 | EVT-19-13, EVT-19-14 | ERR-19-033 |
| Tạo phiên đối soát | API-19-063 `POST /reconciliation-sessions` | `ReconciliationSession` | Một phiên mỗi (NCC, ngày) | EVT-19-15 | ERR-19-040 |
| Chốt phiên | API-19-068 `…/closures` | `ReconciliationSession` | BR-19-030 | EVT-19-16 | ERR-19-021 |
| Đề xuất xử lý chênh lệch | API-19-073 `…/discrepancies/{discrepancyId}/resolution-proposals` | `ApprovalRequest` | BR-19-011 | EVT-19-18 khi duyệt | ERR-19-033 |
| Gửi lại webhook | API-19-078 `…/webhook-deliveries/{deliveryId}/resends` | `WebhookDelivery` | BR-19-020 | không | ERR-19-021 |
| Lô nhập hệ cũ | API-19-089 `POST /migration-runs` | `TenantPaymentConfig` | BR-19-034 | không | ERR-19-001 |

: Lệnh chính của PH-19

### 4.2. Truy vấn và mô hình đọc

Có 48 API `GET` (danh sách, tra cứu nâng cao, chi tiết giao dịch, dashboard, nhật ký tích hợp). Mô hình đọc: bảng thống kê giờ `payment_stats_hourly` với con trỏ `stats_cursor` cho dashboard (FR-19-056, FR-19-057); `notification_feed` cho đối tác; chỉ mục `transaction_code_index` tra nhanh theo mã. Bản sao đọc (SDD §8.1) giữ cấu hình, danh mục PH-07 và chính sách che PH-09 theo sự kiện, có đệm; khi PH-09 không trả chính sách dùng quy tắc che mặc định (BR-19-031). Dữ liệu cá nhân người nộp mã hóa mức trường, tìm bằng băm HMAC (ADR-048). Valkey giữ khóa lũy đẳng nhanh; `idempotency_record` là bản bền.

### 4.3. Sự kiện miền

Khóa phân vùng theo FRS (cột khóa); Kafka giữ thứ tự theo `transaction_id` (BR-19-021). Webhook kèm ký HMAC-SHA256 (ADR-044).

| EVT | Topic (`{tenant}.payment.` +) | Phát khi | Khóa phân vùng | Bên nghe |
|---|---|---|---|---|
| EVT-19-01 | `provider.status-changed.v1` | NCC đổi trạng thái | `providerId` | PH-13, PH-16, PH-18 |
| EVT-19-02 | `provider.health-changed.v1` | Sức khỏe, mạch ngắt đổi | `providerId` | PH-13, PH-18 |
| EVT-19-03 | `service.status-changed.v1` | Dịch vụ đổi trạng thái | `serviceId` | HTTT đối tác, PH-16 |
| EVT-19-04 | `partner.status-changed.v1` | Đối tác đổi trạng thái hoặc chế độ định tuyến | `partnerId` | PH-13, PH-03 |
| EVT-19-05 | `transaction.created.v1` | Giao dịch tạo | `transactionId` | PH-16, lớp dữ liệu dùng chung |
| EVT-19-06 | `transaction.pending.v1` | NCC khởi tạo thành công | `transactionId` | PH-16 |
| EVT-19-07 | `transaction.succeeded.v1` | Giao dịch thành công, có `latePaid` | `transactionId` | HTTT đối tác (webhook), PH-16 |
| EVT-19-08 | `transaction.failed.v1` | Thất bại | `transactionId` | HTTT đối tác, PH-16 |
| EVT-19-09 | `transaction.cancelled.v1` | Hủy | `transactionId` | HTTT đối tác, PH-16 |
| EVT-19-10 | `transaction.expired.v1` | Hết hạn | `transactionId` | HTTT đối tác, PH-16 |
| EVT-19-11, 12 | `refund.requested.v1`, `refund.decided.v1` | Lập, quyết định hoàn | `transactionId` | PH-13, PH-16, HTTT đối tác |
| EVT-19-13, 14 | `refund.succeeded.v1`, `refund.failed.v1` | Hoàn thành công, thất bại | `transactionId` | HTTT đối tác, PH-16, PH-13 |
| EVT-19-15, 16 | `reconciliation.matched.v1`, `reconciliation.closed.v1` | So khớp xong, chốt phiên | `sessionId` | PH-16, PH-13, HTTT đối tác |
| EVT-19-17 | `discrepancy.detected.v1` | Phát hiện chênh lệch | `discrepancyId` | PH-13, PH-18 |
| EVT-19-18 | `discrepancy.resolved.v1` | Chênh lệch xử lý xong | `discrepancyId` | PH-13, PH-16 |

Sự kiện ghi qua outbox cùng giao dịch CSDL (ADR-042); webhook không phụ thuộc Kafka (có bộ phát outbox riêng khi chưa có Debezium).

### 4.4. Chính sách phản ứng

| Khi nghe | Thì làm | Ghi chú |
|---|---|---|
| IPN từ PayGov (`/paygov/{connectionKey}/ipn`) | `CallbackVerifier` xác minh, `InboxWriter` ghi nguyên văn, `InboxProcessor` xử lý tuần tự theo giao dịch | Chống trùng bằng `callback_nonce`; tenant từ `connectionKey` kiểm chéo với nội dung đã ký (ADR-045) |
| EVT-09-07 (PH-09) và các sự kiện chính sách che | Xóa đệm chính sách che của `dh-privacy-client` | `FailMode = CLOSED`; thiếu kế hoạch dùng quy tắc mặc định (BR-19-031) |
| Sự kiện danh mục PH-07 hết hiệu lực | `CatalogValidityListener` đánh dấu `catalogInvalid`, dịch vụ không nhận giao dịch mới | BR-19-009; phát EVT-19-03 |
| EVT-20-07 `platform.tenant.module-enabled` và EVT-20-08 `module-disabled` (PH-20) | `ModuleProvisioner` khởi tạo hoặc tạm ngừng phân hệ theo tenant, rồi báo kết quả bước `S15_MODULES` của saga qua API-20-166 | FR-19-064; EVT-20-04 `tenant.status-changed` cũng được PH-19 nghe |
| Lịch nội bộ: giao dịch `PENDING` chưa có IPN | `PendingQueryScheduler` truy vấn NCC theo lịch 2, 5, 10, 15 phút rồi thưa dần | BR-19-016; quá hạn 30 phút truy vấn lần cuối (BR-19-017) |
| Webhook gửi lỗi | `WebhookDispatcher` thử lại 11 lần rồi `EXHAUSTED` | BR-19-020; đối tác bỏ qua `sequence` cũ (BR-19-021) |

PH-19 không đọc CSDL phân hệ khác; mọi trao đổi qua API hoặc sự kiện.

## 5. Quan hệ ngữ cảnh

| BC liên quan | Hướng | Kiểu DDD | Qua | Ghi chú |
|---|---|---|---|---|
| PayGov (hệ ngoài) | Thượng nguồn | Anticorruption Layer (`PaymentProviderPort`, `PayGovAdapter`) | API-19-201, 203, 204 | Mã kết quả qua bảng ánh xạ có phê duyệt (ADR-040, ADR-043) |
| HTTT đối tác (qua PH-01, PH-12) | Hạ nguồn | Open Host Service + Published Language (API đối tác, webhook) | API-19-101, 104, 105, webhook EVT-19-0x | Hợp đồng `openapi-payment-partner.yaml` |
| PH-03 Cổng API | Hạ nguồn | Customer–Supplier | EVT-19-04 | Định tuyến strangler `LEGACY`, `SHADOW`, `DATAHUB` |
| PH-12 Định danh | Thượng nguồn | Conformist | Cấp client (API-19-037) | Client đối tác cấp tại Keycloak |
| PH-07 Danh mục | Thượng nguồn | Customer–Supplier | Mã danh mục của dịch vụ | `CatalogLookupClient` |
| PH-09 Quyền riêng tư | Thượng nguồn | Conformist | `dh-privacy-client`, EVT-09-07 | Chính sách che |
| PH-13 Giám sát kiểm toán | Hạ nguồn | Open Host Service | Kiểm toán qua outbox (BR-19-029), EVT-19-* | Cùng giao dịch CSDL |
| PH-16 Báo cáo chỉ tiêu | Hạ nguồn | Customer–Supplier | EVT-19-07 và EVT-19-05, 06, 08…, EVT-19-11, 13, 15, 16, 18 | Quan sát thanh toán; loại giao dịch thử (BR-19-019 của PH-16) |
| PH-18 Vận hành | Hạ nguồn | Customer–Supplier | EVT-19-01, 02, 17 | Cảnh báo, sự cố |
| PH-20 Quản trị tenant | Thượng nguồn | Shared Kernel (tenant, module) | EVT-20-07, EVT-20-08, EVT-20-04, API-20-166 | Bật, tạm ngừng phân hệ; PH-19 báo bước saga qua API-20-166 |

Xem [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng

- Ba tệp OpenAPI: [admin](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-admin.yaml) gốc `https://{host}/api/payment/v1`; [partner](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-partner.yaml) gốc `/api/payment-partner/v1`; [callback](../../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-callback.yaml) gốc `/api/payment-callback/v1`.
- AsyncAPI: [`asyncapi-payment.yaml`](../../../datahub-docs/03-thiet-ke/api/ph19/asyncapi-payment.yaml), EVT-19-01…18.
- Dải lỗi: ERR-19-001…099 (RFC 9457); callback hợp lệ nhưng bị cách ly vẫn trả `200` (ERR-19-028).
- Quy tắc riêng: `Idempotency-Key` bắt buộc cho API ghi của đối tác (BR-19-006; thiếu: ERR-19-002; khác nội dung: ERR-19-003; đang xử lý: ERR-19-004); webhook ký HMAC-SHA256 dạng `t=,v1=` và xoay bí mật có chuyển tiếp (ADR-044); callback không dùng token, tenant theo `connectionKey` 160 bit, kiểm chữ ký, nonce, lệch thời gian ±5 phút, IP hoặc mTLS (ERR-19-024…027); lệnh phê duyệt dùng `approval_request`.

## 7. Kiểm thử hướng miền

### 7.1. Đặc tả aggregate

```gherkin
# language: vi
Tính năng: Aggregate PaymentTransaction, RefundRequest và PaymentProvider của PH-19

  @BR-19-006 @FR-19-033
  Kịch bản: Cùng Idempotency-Key khác nội dung bị từ chối
    Biết đối tác `dtac-t90` đã tạo giao dịch với `Idempotency-Key` `k-0001` số tiền 150000
    Khi gọi lại `POST /payments` cùng khóa với số tiền 200000
    Thì trả `422` với ERR-19-003 và không tạo giao dịch mới

  @BR-19-007 @FR-19-034
  Kịch bản: Mã đơn hàng trùng với giao dịch đang sống
    Biết `partner_order_id` `DH-001` đang có giao dịch `PENDING`
    Khi đối tác tạo giao dịch mới cùng `DH-001`
    Thì trả `409` với ERR-19-015 kèm mã giao dịch cũ

  @BR-19-015 @FR-19-030
  Kịch bản: IPN sai số tiền bị cách ly
    Biết giao dịch `PENDING` số tiền 150000
    Khi IPN hợp lệ về chữ ký báo số tiền 140000
    Thì giao dịch vẫn `PENDING`, sinh chênh lệch `AMOUNT_MISMATCH` và phát EVT-19-17

  @BR-19-018 @FR-19-029
  Kịch bản: Thanh toán muộn chuyển giao dịch đã hết hạn thành công
    Biết giao dịch `EXPIRED`
    Khi nhận IPN thành công hợp lệ
    Thì giao dịch `SUCCEEDED` với `late_paid = true`, sinh chênh lệch `LATE_PAYMENT` và phát EVT-19-07

  @BR-19-013 @FR-19-011
  Kịch bản: Mạch ngắt mở thì từ chối trước khi ghi CSDL
    Biết mạch ngắt của NCC đang mở
    Khi đối tác gọi `POST /payments`
    Thì trả `503` với ERR-19-017 kèm `Retry-After` và không có dòng giao dịch mới

  @BR-19-023 @FR-19-039
  Kịch bản: Hoàn tiền từ ngưỡng cần hai người duyệt khác nhau
    Biết yêu cầu hoàn có số tiền bằng ngưỡng, do `U-T90-KT1` lập
    Khi `U-T90-KT1` duyệt
    Thì trả `403` với ERR-19-033 và yêu cầu vẫn chờ duyệt
```

### 7.2. Kiểm thử hợp đồng

| Cặp (dùng → cung cấp) | Kiểu | Điều kiện đạt |
|---|---|---|
| HTTT đối tác → PH-19 API đối tác | Pact HTTP (cặp rủi ro cao) với Pact Broker, `can-i-deploy` | Mã lỗi, `Idempotency-Key`, phản hồi `paymentUrl` ổn định |
| PH-19 → PayGov | Microcks hoặc WireMock giả lập PayGov | Adapter dịch đúng chữ ký, mã kết quả; mã lạ ra `UNKNOWN` |
| PayGov → PH-19 callback | Pact HTTP giả lập IPN | Xác minh chữ ký, nonce, cách ly sai số tiền |
| PH-19 → HTTT đối tác (webhook) | Pact message | Chữ ký `t=,v1=`, `sequence` tăng dần |
| PH-16, PH-18 → EVT-19-* | Apicurio BACKWARD | Tương thích ngược |
| `openapi-payment-*.yaml`, `asyncapi-payment.yaml` | Spectral, oasdiff | Lint sạch, không phá vỡ |
| Cụm `pg-payment` | Testcontainers | RLS `FORCE` chặn chéo tenant |

### 7.3. Kịch bản sẵn có

Thư mục [`gherkin`](../../../datahub-docs/05-kiem-thu/test-case/ph19/gherkin/): 35 tệp. Ma trận ca trong thư mục [`ph19`](../../../datahub-docs/05-kiem-thu/test-case/ph19/).

## 8. Bắt đầu phát triển

Cấu trúc theo SDD §3.1, gốc `vn.datahub.payment`. Cổng SPI `provider.spi.PaymentProviderPort`; adapter `provider.adapter.paygov` và `provider.adapter.mock` (chỉ ngoài PROD). Máy trạng thái ở `transaction.internal.state`; kiểm 15 bước ở `PaymentValidator`; `ApprovalService` và `FourEyesGuard` dùng chung. Ba vai trò tiến trình chọn bằng hồ sơ Spring: `api`, `callback`, `worker`.

ADR: ADR-040 (adapter chống nhiễm), ADR-041 (idempotency hai tầng), ADR-042 (inbox, outbox trong DU), ADR-043 (máy trạng thái nội bộ, ánh xạ mã NCC), ADR-044 (ký webhook HMAC), ADR-045 (tenant của callback bằng `connectionKey`), ADR-046 (phê duyệt bốn mắt), ADR-048 (mã hóa trường người nộp), ADR-030, ADR-031, ADR-012.

Task đầu tiên: TK-SPEC-19-001, TK-SPEC-19-002 (khóa ba hợp đồng), TK-DB-19-001 (khung schema), TK-SEC-19-001, TK-BE-19-000 (khung mô-đun `dh-payment`), TK-BE-19-001 (khai báo NCC), TK-BE-19-002. Cổng CI: CI-1…9, RG-1…5.

## 9. Giả định và điểm cần đồng bộ

- PH-19 nghe EVT-20-04, 07, 08 của PH-20 (FRS PH-20 §9) và báo tiến độ bước saga `S15_MODULES` bằng API-20-166.
- Giả định wiki: trạng thái đối tác và dịch vụ trong 3.2 tóm tắt; chuyển chi tiết ở FRS §4.2 và khung §7.
- Giả định wiki: lỗi trong bảng 4.1 chọn theo tên ERR-19 của FRS; lệnh quản trị khác tra OpenAPI.
- Dải lỗi ERR-19-001…099 trong FRS; bảng ERR của SDD có thể dùng thêm mã runtime, đối chiếu khi viết mã.
- FRS dùng nhãn GĐ-03 (D00-03 §6) thay Q03; cờ `recon_status` là đề xuất bổ sung EN-19-10.
- Các ADR-040…049 ở trạng thái đề xuất (D00-02).
