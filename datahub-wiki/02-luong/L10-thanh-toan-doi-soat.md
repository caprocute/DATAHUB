---
trang: luong/L10
ten: Thanh toán và đối soát
phan_he: PH-19, PH-03, PH-13, PH-16 (cùng PH-12, PH-07, PH-09 hỗ trợ; PayGov là hệ ngoài)
nguon: D02-06 §6.5, D03-02-PH19 §5 §6 §10 §11 §12 §14, D02-03-PH19 FR-19-022…048 và FR-19-060…062, D03-04-PH19 (API-19-101, 201…205), D03-01-sad §7.4 (cách đọc), D02-03-PH16 (EVT-19-07)
cap_nhat: 2026-12-01
---

# L10 · Thanh toán và đối soát

> Trang điều hướng. Nguồn sự thật: D02-06 §6.5 (DFD mức 2), D03-02-PH19 (SDD), D02-03-PH19 (FRS), D03-04-PH19 (API và `openapi-payment-*.yaml`). Hợp đồng với PayGov là **giả định** (OQ-19-02, OQ-19-06) cho tới khi có đặc tả chính thức; khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** HTTT đối tác (dịch vụ công) cần thu phí, lệ phí của người nộp: gọi `API-19-101` tạo giao dịch. Người nộp thanh toán trên trang của PayGov. PayGov báo kết quả qua IPN (`API-19-201`). Mỗi ngày PH-19 đối soát với dữ liệu của PayGov.

**Kết quả mong đợi.**
1. Mỗi giao dịch có đúng một kết cục cuối xác lập từ nguồn có xác thực (BR-19-014): IPN đã xác minh, truy vấn chủ động NCC, hoặc quyết định xử lý chênh lệch đã duyệt.
2. Đối tác nhận kết quả qua webhook ký HMAC, theo thứ tự `sequence`, có đường kéo dự phòng `API-19-109`.
3. Tổng tiền theo ngày của Datahub khớp tệp PayGov tới từng đồng (dung sai 0 đ), mọi chênh lệch có bản ghi và người phụ trách, phiên chốt với biên bản bất biến.

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| `ROLE-PARTNER_SYSTEM` (HTTT đối tác) | Tạo, truy vấn, hủy giao dịch, lập yêu cầu hoàn, nhận webhook |
| Người nộp | Thanh toán trên trang PayGov; Datahub không bao giờ nhận số thẻ (D02-06 §6.5-d, BR-19-032) |
| `ROLE-PAYMENT_OPERATOR` | Theo dõi giao dịch, đồng bộ thủ công, xử lý lại IPN |
| `ROLE-PAYMENT_ACCOUNTANT` | Lập hoàn tiền, nạp tệp đối soát, đề xuất xử lý chênh lệch, chốt phiên (MFA) |
| `ROLE-PAYMENT_APPROVER` | Duyệt bốn mắt hoàn tiền, xử lý chênh lệch, mở lại phiên |
| `ROLE-PAYMENT_ADMIN` | Khai báo NCC, dịch vụ, đối tác, cấu hình |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-19 Thanh toán](../01-mien/bc/PH19-thanh-toan.md) | Chủ luồng: giao dịch, adapter PayGov, inbox IPN, webhook, hoàn tiền, đối soát |
| [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) | APISIX: tuyến `payment-partner`, `payment-callback`, allowlist IP và mTLS cho PayGov, cửa ra tới PayGov và webhook |
| [PH-13 Giám sát, kiểm toán](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | Nhận kiểm toán `{tenant}.audit.recorded.v1`, cảnh báo, kho WORM |
| [PH-16 Báo cáo chỉ tiêu](../01-mien/bc/PH16-bao-cao-chi-tieu.md) | Nhận `EVT-19-07` cho chỉ tiêu giao dịch thanh toán trực tuyến |
| [PH-12 Định danh, phân quyền](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) | Client của đối tác, JWT, OPA |
| [PH-07](../01-mien/bc/PH07-danh-muc.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md) | Mã danh mục dịch vụ, chính sách che họ tên, điện thoại người nộp |

**Hạ tầng riêng.** Cụm `pg-payment` tách khỏi `pg-core` (DS-06), kho `dh-{tenant}-payment` (DS-11) và `dh-{tenant}-payment-worm` (DS-12) theo D02-06. Đơn vị `dh-payment` không gọi đồng bộ DU control plane trên đường thu tiền (SDD §14).

**NFR then chốt.** `API-19-101` p95 ≤ 300 ms không tính PayGov (NFR-19-001); IPN trả lời p95 ≤ 200 ms (NFR-19-003); webhook đầu tiên p95 ≤ 5 giây (NFR-19-005); phiên 100.000 dòng mỗi phía so khớp ≤ 10 phút (NFR-19-008); API đối tác, callback sẵn sàng ≥ 99,9% (NFR-19-010); RPO = 0, RTO ≤ 15 phút (NFR-19-011); lưu giao dịch, IPN, biên bản ≥ 10 năm (NFR-19-014); IPN qua bốn lớp xác minh (NFR-19-020); webhook HMAC-SHA256 (NFR-19-021).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    participant DT as HTTT đối tác
    participant GW as PH-03 APISIX
    participant P19 as PH-19 dh-payment
    participant PG as PayGov (IF-05)
    actor NN as Người nộp
    participant K as Kafka, PH-13, PH-16
    actor KT as Kế toán, người duyệt
    DT->>GW: API-19-101 POST payments, Idempotency-Key
    GW->>P19: token ROLE-PARTNER_SYSTEM, mTLS
    P19->>P19: tx1 CREATED, EVT-19-05, outbox
    P19->>PG: khởi tạo, ký theo đặc tả NCC
    PG-->>P19: paymentUrl hoặc lỗi
    P19->>P19: tx2 PENDING hoặc FAILED hoặc init_uncertain
    P19-->>DT: 201 transactionCode, paymentUrl
    NN->>PG: nhập thẻ hoặc tài khoản trên trang NCC
    PG->>GW: API-19-201 IPN có ký
    GW->>P19: allowlist IP, mTLS, định tuyến theo connectionKey
    P19->>P19: xác minh 7 bước, ghi callback_inbox
    P19-->>PG: xác nhận trong 200 ms
    P19->>P19: InboxProcessor, chuyển SUCCEEDED, EVT-19-07
    P19-->>DT: webhook ký HMAC, sequence tăng dần
    P19->>K: EVT-19-07 và kiểm toán qua outbox
    P19->>PG: lấy tệp đối soát cuối ngày hoặc nhận tải lên
    P19->>P19: lưu tệp gốc SHA-256, so khớp, EVT-19-17 nếu lệch
    KT->>P19: API-19-073 đề xuất, API-19-050 duyệt bốn mắt
    KT->>P19: API-19-068 chốt phiên, biên bản WORM, EVT-19-16
```

Sơ đồ cho thấy giao dịch được cam kết trước khi gọi PayGov, IPN được ghi nguyên văn trước khi xử lý, và chỉ đối soát cùng quyết định có duyệt mới đổi được một kết cục đã sai.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 1. Qua cổng | PH-03 | Tuyến `/api/payment-partner/v1`; JWT từ PH-12 | Token client của đối tác (`API-19-037` cấp tại PH-12) | BR-19-004 kiểm tra theo thứ tự cố định, dừng ở lỗi đầu | ERR-19-005 đối tác không hoạt động; ERR-19-049 phân hệ chưa bật cho tenant; ERR-19-048 vượt tần suất |
| 2. Tạo giao dịch | PH-19 | `API-19-101` POST `/payments` kèm `Idempotency-Key` (FR-19-022, FR-19-023) | `partner_order_id`, dịch vụ, số tiền `T-MONEY`, người nộp (CN1, mã hóa trường) | BR-19-001 chỉ `VND`; BR-19-006 khóa 16–64 ký tự; BR-19-007 một giao dịch mở mỗi `partner_order_id`; BR-19-005 hạn mức ngày; BR-19-013 mạch ngắt mở thì từ chối trước khi ghi | ERR-19-002 thiếu khóa; ERR-19-003 khóa dùng cho nội dung khác; ERR-19-004 đang xử lý; ERR-19-009 chưa gán dịch vụ; ERR-19-010…014 số tiền, hạn mức; ERR-19-015 trùng mã đơn; ERR-19-017 kênh không khả dụng |
| 3. Cam kết trước | PH-19 | tx1: `CREATED`, `transaction_event`, outbox `EVT-19-05` | `transactionCode` dạng mã tenant + `yyMMdd` + 10 ký tự Base32 (BR-19-002), `expires_at` | BR-19-029 kiểm toán vào outbox cùng giao dịch; BR-19-030 lịch sử chỉ thêm | ERR-19-050 không ghi được kiểm toán thì từ chối thao tác |
| 4. Khởi tạo tại NCC | PH-19 → PayGov | `PaymentProviderPort.initiate` qua cửa ra của PH-03 (FR-19-024) | Yêu cầu có ký, `paymentUrl` | BR-19-012 từ chối rõ ràng thì `FAILED`, lỗi không xác định thì giữ `CREATED` với `init_uncertain` | ERR-19-018 NCC từ chối (502); ERR-19-019 chưa rõ kết quả (504); ERR-19-022 thiếu thông tin xác thực NCC |
| 5. Chuyển `PENDING` | PH-19 | tx2: `CREATED → PENDING`, `EVT-19-06` | `provider_reference` | ADR-043 chỉ nguồn hợp lệ mới đổi trạng thái | ERR-19-021 chuyển không hợp lệ |
| 6. Người quay về | PH-19 | `API-19-202` GET `/return` (FR-19-025) | Tham số quay về, chuyển người nộp về đối tác | BR-19-014 lượt quay về **không** đổi trạng thái | ERR-19-016 địa chỉ quay về không được phép |
| 7. Nhận IPN | PH-19 | `API-19-201` POST `/paygov/{connectionKey}/ipn` (FR-19-029) | IPN nguyên văn ≤ 256 KB, chữ ký, nonce | NFR-19-020 bốn lớp: nguồn, chữ ký, cửa sổ thời gian, chống phát lại; chỉ INSERT, p95 ≤ 200 ms | ERR-19-024 chữ ký sai; ERR-19-025 quá hạn; ERR-19-026 nonce phát lại khác nội dung; ERR-19-027 nguồn không phép |
| 8. Xử lý IPN đúng một lần | PH-19 | `InboxProcessor` (FR-19-030), `ResultMapper` | `callback_inbox` `RECEIVED → PROCESSED` hoặc `QUARANTINED` | BR-19-015 số tiền dung sai 0 đ và tham chiếu phải khớp; khóa hàng giao dịch tuần tự hóa | ERR-19-028 cách ly (200 để NCC không gửi lại) kèm chênh lệch `AMOUNT_MISMATCH`, `REF_MISMATCH`, `NOT_FOUND`, `UNMAPPED_CODE`, `CONFLICT_FINAL` |
| 9. Kết cục cuối | PH-19 | `EVT-19-07` succeeded, `EVT-19-08` failed, `EVT-19-09` cancelled, `EVT-19-10` expired | `status`, `sequence`, `paid_at` | BR-19-021 `sequence` tăng dần; BR-19-018 thanh toán muộn thành `SUCCEEDED` với `late_paid` và sinh chênh lệch `LATE_PAYMENT` | Truy vấn bù: lịch 2, 5, 10, 15 phút, 30 phút, 1, 2, 4 giờ, rồi mỗi 6 giờ (BR-19-016); `API-19-053` đồng bộ tay (ERR-19-023 vượt tần suất) |
| 10. Báo đối tác | PH-19 | Webhook ký `X-Datahub-Signature` (FR-19-060), `API-19-078` gửi lại tay, `API-19-109` kéo dự phòng | CloudEvents JSON, `Webhook-Id`, `sequence` | BR-19-020 thử 11 lần trong khoảng 16 giờ rồi `EXHAUSTED`; BR-19-021 đối tác bỏ bản có `sequence` cũ; ADR-044 | ERR-19-044 địa chỉ webhook không hợp lệ (HTTPS, không địa chỉ riêng) |
| 11. Hoàn tiền | PH-19 | `API-19-059` (kế toán) hoặc `API-19-105` (đối tác), duyệt `API-19-050`, thực thi `API-19-062`; `EVT-19-11…14` | `refund_request`, `refunded_amount` | BR-19-022 chỉ hoàn giao dịch `SUCCEEDED`, trong hạn; BR-19-023 từ ngưỡng cần hai người khác nhau và khác người lập | ERR-19-029…032 điều kiện hoàn; ERR-19-033 tách nhiệm; ERR-19-034 đề nghị không còn chờ |
| 12. Lập phiên, thu thập | PH-19 | Cron `19.recon.cutoff-time`; `API-19-063` phiên tay, `API-19-065` tải tệp, `API-19-204` thông báo dữ liệu sẵn sàng (FR-19-042, FR-19-043) | `reconciliation_session` theo (tenant, NCC, ngày), `recon_provider_line`, tệp gốc | BR-19-025 ngày theo giờ Việt Nam; tệp gốc lưu trước khi phân tích với SHA-256, không nạp lại tệp trùng | ERR-19-040 phiên đã có; ERR-19-041 tệp không hợp lệ |
| 13. So khớp | PH-19 | `Matcher` (FR-19-044); `EVT-19-15` matched, `EVT-19-17` discrepancy.detected | `reconciliation_item`: `MATCHED`, `MISSING_PROVIDER`, `MISSING_DH`, `AMOUNT_MISMATCH`, `STATUS_MISMATCH`, `DUPLICATE` | BR-19-028 khớp theo mã tham chiếu NCC, dự phòng `transaction_code`; giao dịch thử và bóng (`is_test`, `is_shadow`) bị loại (BR-19-033) | `NFR-19-008` quá 10 phút thì cảnh báo |
| 14. Xử lý chênh lệch | PH-19 | `API-19-072` giao việc, `API-19-073` đề xuất, `API-19-050` duyệt (FR-19-045, FR-19-046); `EVT-19-18` resolved | `discrepancy`, ghi chú chỉ nối thêm, bản ghi bù `transaction_adjustment` | BR-19-011 bốn mắt theo định danh PH-12; BR-19-030 không sửa lịch sử, chỉ ghi bản bù tham chiếu bản gốc | ERR-19-033, ERR-19-034, ERR-19-045 `If-Match` lệch |
| 15. Chốt, biên bản | PH-19 | `API-19-068` chốt; mở lại `API-19-069`; `EVT-19-16` closed (FR-19-047, FR-19-048) | PDF, XLSX, SHA-256 in chân trang, bucket WORM `dh-{tenant}-payment-worm` | Chỉ chốt khi hết chênh lệch; mở lại thì `run_no + 1`, biên bản cũ giữ | ERR-19-042 còn chênh lệch (SDD §11 ghi ERR-19-035, xem mục 4); ERR-19-043 phiên đã chốt |
| 16. Kiểm toán, giám sát, chỉ tiêu | PH-13, PH-16 | `{tenant}.audit.recorded.v1`; `EVT-19-01`, `EVT-19-02`, `EVT-19-17` (PH-18 nhắc); `EVT-19-07` (PH-16) | Chỉ siêu dữ liệu, không số thẻ | BR-19-032 không lưu số thẻ, CVV, OTP; quét mẫu Luhn ở DS-06, DS-16 | Kiểm toán nằm trong outbox chờ phát khi PH-13 ngừng |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Không dùng saga điều phối cho thu tiền: PayGov không hỗ trợ giao dịch phân tán, nên PH-19 dùng ba cơ chế đan nhau: (a) cam kết cục bộ trước khi gọi ngoài (tx1 trước `initiate`), (b) nguồn sự thật có xác thực duy nhất cho kết cục (IPN, truy vấn, quyết định duyệt), (c) đối soát hằng ngày để phát hiện mọi lệch còn sót. Bù trừ là bản ghi bù có tham chiếu bản gốc, không sửa lịch sử (BR-19-030, ADR-043).

**Điểm hỏng và xử lý.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| Pod `api` chết sau tx1, trước khi gọi PayGov | Giao dịch `CREATED` không có tham chiếu | Quá 2 phút coi là `init_uncertain`, truy vấn bù; PayGov báo không tồn tại thì giữ mở tới `expires_at` rồi `EXPIRED`. Đối tác gửi lại cùng `Idempotency-Key` nhận cùng giao dịch, không tạo trùng |
| Pod chết sau khi PayGov đã khởi tạo, trước tx2 | PayGov có giao dịch, Datahub chưa biết | Truy vấn bù tìm thấy thì sang `PENDING` hoặc kết cục cuối |
| PayGov timeout lúc khởi tạo | Chưa rõ kết quả | `init_uncertain`, trả ERR-19-019 (504), không báo sai "thất bại" (BR-19-012); hạn mức không hoàn lại cho tới khi rõ |
| PayGov từ chối rõ ràng | Không có giao dịch ở NCC | `CREATED → FAILED`, `EVT-19-08`, hoàn hạn mức; ERR-19-018 |
| IPN đến trước phản hồi khởi tạo (đua) | Trạng thái `CREATED` nhận IPN | Máy trạng thái cho phép `CREATED → SUCCEEDED` nguồn `IPN` |
| IPN trùng, đảo thứ tự | Áp hai lần | Nonce `SET … NX EX 86400` cộng ràng buộc duy nhất; khóa hàng giao dịch; chỉ chuyển hợp lệ được áp, trùng trả xác nhận `DUPLICATE` |
| IPN số tiền sai | Thu thiếu hoặc thừa | Cách ly `QUARANTINED`, chênh lệch `AMOUNT_MISMATCH`, trạng thái không đổi (BR-19-015); xử lý qua đề xuất và duyệt bốn mắt |
| Người nộp trả tiền sau khi hết hạn | Giao dịch `EXPIRED`, tiền đã thu | IPN hoặc truy vấn hợp lệ chuyển `SUCCEEDED` với `late_paid = true`, sinh chênh lệch `LATE_PAYMENT` (BR-19-018) |
| Webhook đến đối tác lỗi | Đối tác không biết kết quả | Thử 11 lần trong khoảng 16 giờ, `API-19-078` gửi lại tay, `API-19-109` kéo; thứ tự giữ nhờ `sequence` |
| Hoàn tiền: pod chết sau khi gọi NCC | Nguy cơ gửi hai lệnh hoàn | `PROCESSING` cam kết trước khi gọi; khóa lũy đẳng gửi NCC là `refundCode` cộng `executionCount`, chờ `REFUND_IPN` hoặc truy vấn, trần 72 giờ; `CHECK refunded_amount ≤ amount` là lớp cuối |
| Kafka hoặc PH-13 ngừng | Mất sự kiện, kiểm toán | Outbox tích lũy (Debezium hoặc `OutboxRelay`), không mất; webhook đọc outbox trực tiếp nên vẫn gửi |
| Valkey ngừng | Lũy đẳng, hạn mức, nonce | Rơi về PostgreSQL và ràng buộc duy nhất; chậm hơn nhưng đúng |
| OpenBao ngừng | Không ký được | Bí mật đệm trong bộ nhớ ≤ 1 giờ; ký qua transit lỗi thì ERR-19-017 cho NCC đó |
| PH-07 ngừng | Không kiểm mã danh mục mới | Đệm mã; chặn thao tác ghi cần kiểm tra mới (ERR-19-039); thu tiền không bị ảnh hưởng |
| Phiên đối soát lệch dai dẳng | Không chốt được | Phiên `IN_REVIEW`, chênh lệch có người phụ trách, nhắc theo SLA; chốt bị chặn tới khi hết chênh lệch |

**Thứ tự và thời gian.** `sequence` tăng theo từng giao dịch, Kafka giữ thứ tự theo khóa `transaction_id`. Hết hạn: `ExpiryScheduler` quá `expires_at` 30 phút mà chưa có kết quả thì truy vấn lần cuối rồi `EXPIRED` (BR-19-017). `PendingQueryScheduler` chạy mỗi 30 giây theo lô 200. Hoàn tiền thủ công nhắc sau 1 ngày. Khóa xoay `connectionKey` và bí mật webhook có 7 ngày chuyển tiếp hai giá trị.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. Thời hạn lưu biên bản WORM: D02-06 §6.5-m ghi Object Lock 5 năm, trong khi NFR-19-014 và SDD PH-19 §11.6 ghi ≥ 10 năm. Triển khai theo giá trị lớn hơn (10 năm) và đề nghị đồng bộ D02-06.
2. Mã lỗi khi chốt phiên còn chênh lệch: SDD PH-19 §11 ghi ERR-19-035, nhưng D03-04-PH19 định nghĩa ERR-19-035 là "checklist kích hoạt chưa đạt" và ERR-19-042 là "còn chênh lệch chưa xử lý". Dùng D03-04-PH19 làm chuẩn.
3. D02-03-PH16 dòng chỉ tiêu `giao-dich-thanh-toan-truc-tuyen` ghi nguồn "EVT-19-07 (lọc `isTest = true`)". Theo BR-19-033 giao dịch thử bị loại khỏi báo cáo, nên bộ lọc phải loại `isTest = true`, không giữ lại. Đội PH-16 cần xác nhận với đội PH-19 trước khi hiện thực.
4. D02-06 §6.5 gọi chặng PayGov một chiều "IPN"; `API-19-201`, `API-19-203`, `API-19-204` (hoàn tiền, thông báo đối soát) mang nhãn "nếu PayGov hỗ trợ" (OQ-19-06). Mặc định luồng đối soát dựa vào tệp, không vào thông báo.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Với đối tác: từ token (client thuộc tenant), không từ thân. Với IPN: từ `connectionKey` (160 bit ngẫu nhiên, CSDL chỉ lưu `sha256`), sau đó `TenantSession.call(provider.tenantId())` trước mọi truy cập dữ liệu (ADR-045). Mã đơn vị kết nối trong nội dung đã ký phải khớp `merchant_ref` của NCC, không khớp thì `REJECTED` lý do `TENANT_MISMATCH` và cảnh báo khẩn.
- **Cách ly.** RLS trên mọi bảng `ph19_payment`; khóa Valkey có tiền tố `{tenant}:payment:*`; bucket riêng `dh-{tenant}-payment` và `-worm`; KEK mã hóa trường người nộp riêng tenant (ADR-048). Cụm `pg-payment` tách khỏi `pg-core`. Một tenant không thấy `connectionKey`, giao dịch, tệp đối soát của tenant khác (trả như không tồn tại, ERR-19-020).
- **Nhóm dữ liệu (D02-06 §6.5).** TC cho giao dịch, số tiền, tệp đối soát; CN1 cho họ tên, thông tin liên hệ người nộp (mã hóa trường, ADR-048); hoàn tiền vào tài khoản cá nhân là CN2 chỉ vai trò thanh toán có MFA xem được. Số thẻ, tài khoản đầy đủ, CVV, OTP không bao giờ vào Datahub (BR-19-032).
- **Biện pháp SEC.** Webhook ký HMAC-SHA256 (ADR-044), egress qua `apisix-int` kiểm lại IP trước khi gửi (chống DNS rebinding); khóa NCC trong OpenBao `kv/dh/{tenant}/payment/...` (NFR-19-022), ký bằng transit không xuất khóa; che dữ liệu theo PH-09, mặc định BR-19-031, `FailMode = CLOSED` khi PH-09 không sẵn sàng; chống phát lại bằng nonce; MFA cho `ROLE-PAYMENT_ACCOUNTANT`.
- **Kiểm toán.** Mọi thao tác ghi và quyết định phê duyệt có bản ghi kiểm toán vào outbox cùng giao dịch (BR-19-029); lịch sử trạng thái, IPN nguyên văn, phiên đã chốt, biên bản không sửa không xóa (BR-19-030). Nhật ký tích hợp quá 12 tháng chuyển kho lưu trữ (ADR-047).

## 6. Kịch bản chấp nhận

```gherkin
@L10 @FR-19-022 @FR-19-029 @FR-19-030 @BR-19-014
Kịch bản: Thanh toán thành công từ tạo giao dịch tới webhook
  Điều kiện tenant "T68" có đối tác "DT-DVC" ACTIVE, dịch vụ "LE-PHI-01" được gán và PayGov ACTIVE
  Khi DT-DVC gọi API-19-101 với Idempotency-Key mới, số tiền 150000 VND
  Thì phản hồi 201 kèm transactionCode, paymentUrl và giao dịch ở PENDING
  Và sự kiện EVT-19-05 rồi EVT-19-06 xuất hiện trên topic "t68.payment.transaction.*.v1"
  Khi PayGov gọi API-19-201 IPN có chữ ký hợp lệ, số tiền 150000
  Thì PH-19 trả xác nhận trong 200 ms và giao dịch chuyển SUCCEEDED
  Và EVT-19-07 được phát và đối tác nhận webhook có X-Datahub-Signature, sequence tăng dần
  Và lượt người nộp quay về trang dịch vụ không làm đổi trạng thái giao dịch

@L10 @FR-19-033 @BR-19-006 @BR-19-007
Kịch bản: Đối tác gửi lại yêu cầu, không tạo giao dịch thứ hai
  Điều kiện đối tác đã tạo giao dịch cho partner_order_id "HS-001" với Idempotency-Key "K-1"
  Khi đối tác gửi lại cùng khóa và cùng nội dung sau timeout
  Thì nhận lại đúng giao dịch cũ kèm tiêu đề Idempotent-Replayed
  Khi đối tác gửi khóa "K-1" với số tiền khác
  Thì nhận ERR-19-003
  Khi đối tác gửi khóa mới cho cùng partner_order_id khi giao dịch cũ còn PENDING
  Thì nhận ERR-19-015

@L10 @FR-19-024 @BR-19-012
Kịch bản: PayGov timeout lúc khởi tạo, giao dịch không mất dấu và được bù bằng truy vấn
  Điều kiện PayGov không phản hồi trong thời gian chờ khi khởi tạo
  Khi đối tác gọi API-19-101
  Thì đối tác nhận ERR-19-019 (504) và giao dịch ở CREATED với init_uncertain
  Và hạn mức ngày vẫn được giữ chỗ
  Khi PayGov phục hồi và PendingQueryScheduler truy vấn sau 2 phút
  Thì nếu PayGov đã có giao dịch, trạng thái sang PENDING hoặc kết cục cuối, không tạo giao dịch thứ hai
  Và nếu PayGov báo không tồn tại, giao dịch vẫn mở tới expires_at rồi EXPIRED

@L10 @FR-19-029 @FR-19-031 @BR-19-015
Kịch bản: IPN sai số tiền bị cách ly và xử lý bằng bốn mắt
  Điều kiện giao dịch "T68261121K7M2Q9XW4P" PENDING số tiền 150000
  Khi PayGov gửi IPN thành công có số tiền 15000
  Thì PH-19 trả xác nhận (ERR-19-028) nhưng giao dịch vẫn PENDING và IPN ở QUARANTINED
  Và có chênh lệch AMOUNT_MISMATCH và phát EVT-19-17
  Khi kế toán "KT-A" đề xuất xử lý qua API-19-073
  Và chính "KT-A" gọi API-19-050 duyệt
  Thì nhận ERR-19-033
  Khi người duyệt "AP-B" khác "KT-A" duyệt
  Thì trạng thái đổi bằng bản ghi bù tham chiếu bản gốc, lịch sử cũ không bị sửa

@L10 @FR-19-029 @BR-19-018
Kịch bản: Người nộp trả tiền muộn sau khi giao dịch hết hạn
  Điều kiện giao dịch đã EXPIRED do quá expires_at 30 phút không có kết quả
  Khi PayGov gửi IPN thành công hợp lệ
  Thì giao dịch chuyển SUCCEEDED với late_paid là đúng
  Và có chênh lệch LATE_PAYMENT chờ xử lý, EVT-19-07 được phát
  Và đối tác nhận webhook kết quả với sequence lớn hơn webhook EXPIRED trước đó

@L10 @FR-19-038 @FR-19-040 @BR-19-023
Kịch bản: Hoàn tiền vượt ngưỡng cần hai người duyệt, hỏng giữa chừng không gửi hai lệnh
  Điều kiện giao dịch SUCCEEDED 50000000, ngưỡng hai cấp 20000000
  Khi kế toán lập yêu cầu hoàn 50000000 qua API-19-059
  Thì yêu cầu cần required_approvals là 2 và chờ duyệt cấp 1
  Khi hai người duyệt khác nhau và đều khác người lập duyệt xong
  Thì yêu cầu APPROVED và RefundExecutor chuyển PROCESSING, cam kết trước khi gọi PayGov
  Khi pod chết ngay sau khi gửi lệnh hoàn tới PayGov
  Thì lượt chạy lại dùng khóa lũy đẳng "refundCode-executionCount" nên PayGov không nhận hai lệnh
  Và khi có kết quả giao dịch chuyển REFUNDED, EVT-19-13 được phát, refunded_amount không vượt amount

@L10 @FR-19-042 @FR-19-044 @FR-19-047 @BR-19-028
Kịch bản: Đối soát cuối ngày phát hiện lệch, chốt phiên sinh biên bản WORM
  Điều kiện ngày 2026-11-30 Datahub có 1.000 giao dịch SUCCEEDED, tệp PayGov có 999 dòng
  Khi SessionScheduler tạo phiên và Collector lưu tệp gốc cùng SHA-256 trước khi phân tích
  Thì Matcher ghi 1 dòng MISSING_PROVIDER, EVT-19-17 được phát và phiên ở IN_REVIEW
  Khi kế toán gọi API-19-068 chốt phiên ngay
  Thì nhận lỗi còn chênh lệch chưa xử lý (ERR-19-042) kèm danh sách missing
  Khi chênh lệch được xử lý có duyệt bốn mắt rồi chốt phiên
  Thì biên bản PDF và XLSX được ghi vào bucket WORM, EVT-19-16 được phát
  Và nạp lại cùng tệp PayGov không tạo phiên thứ hai (ERR-19-040)

@L10 @BR-19-032 @BR-14-029 @NFR-19-020
Kịch bản: Cách ly tenant trên IPN và dữ liệu thanh toán
  Điều kiện tenant "T68" có connectionKey "CK-68" của PayGov và tenant "T91" có connectionKey "CK-91"
  Khi kẻ gửi dùng chữ ký hợp lệ của T91 nhưng gọi API-19-201 trên "CK-68"
  Thì IPN bị REJECTED lý do TENANT_MISMATCH, giao dịch của T68 không đổi và có cảnh báo khẩn
  Khi người dùng tenant "T91" gọi tra cứu giao dịch "T68261121K7M2Q9XW4P"
  Thì nhận ERR-19-020 như không tồn tại
  Và tệp đối soát, bucket WORM và khóa Valkey của T68 không truy cập được bằng thông tin của T91
  Và không có bảng, log hay nhật ký tích hợp nào của cả hai tenant chứa số thẻ
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| HTTT đối tác → PH-19 | `openapi-payment-partner.yaml`: `API-19-101`…`105`, `API-19-109`, `API-19-110` | Spectral, oasdiff; Pact cho đối tác nội bộ (hệ cũ tương thích `API-19-110`) | Đội PH-19 giữ hợp đồng |
| PH-19 → PayGov (khởi tạo, truy vấn, hoàn, tệp đối soát) | `PaymentProviderPort`, đặc tả NCC (giả định, OQ-19-02) | Microcks hoặc WireMock giả lập PayGov; Testcontainers | Đội PH-19 |
| PayGov → PH-19 (IPN) | `openapi-payment-callback.yaml`: `API-19-201`…`205` | WireMock phát IPN mẫu, kiểm thử chữ ký, nonce, thời gian | Đội PH-19, chuyên gia ATTT |
| PH-19 → đối tác (webhook) | Lược đồ CloudEvents webhook, tiêu đề `X-Datahub-Signature` | Kiểm thử chữ ký HMAC, giả lập đầu nhận (WireMock) | Đội PH-19; đối tác giữ pact bên dùng nếu nội bộ |
| PH-19 → Kafka (EVT-19-01…18) | `asyncapi-payment.yaml` | Apicurio BACKWARD | Đội PH-19 |
| PH-16 → PH-19 (EVT-19-07), PH-18 → PH-19 (EVT-19-01, 02, 17) | `asyncapi-payment.yaml` | Pact bản tin | Đội PH-16, PH-18 |
| PH-19 → PH-13 (kiểm toán) | `{tenant}.audit.recorded.v1` | Apicurio, Pact | Đội PH-13 |
| PH-19 → PH-09, PH-07, PH-12 | API chính sách che (`dh-privacy-client`), tra mã, client | Pact, WireMock | Mỗi đội cung cấp |
| Ranh giới | `dh-payment` không gọi đồng bộ DU control plane trên đường thu tiền | ArchUnit, Spring Modulith test, kiểm thử RLS T90…T99 | Đội PH-19 |

Cổng CI-1…9 (D04-02), RG-1…5 (D05-01). Kiểm thử hợp đồng trên PayGov dùng giả lập vì PayGov là hệ ngoài; việc khớp thuật toán ký thật chỉ làm được sau khi chốt OQ-19-02.

## 8. Nguồn và trang liên quan

- [D02-06 §6.5](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 2 thanh toán và đối soát; §2.4 quy tắc nhóm TC
- [D03-02-PH19 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH19-sdd-thanh-toan.md) §5, §6, §10, §11, §12, §14
- [D02-03-PH19 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH19-frs-thanh-toan.md), [D03-04-PH19 API](../../datahub-docs/03-thiet-ke/api/D03-04-PH19-api-thanh-toan.md)
- Trang bc: [PH-19](../01-mien/bc/PH19-thanh-toan.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md)
- Luồng liên quan: [L11 Xử lý bản tin lỗi](L11-xu-ly-ban-tin-loi.md), [L13 Di trú hệ cũ](L13-di-tru-he-cu.md), [L14 Báo cáo chỉ tiêu](L14-bao-cao-chi-tieu.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
