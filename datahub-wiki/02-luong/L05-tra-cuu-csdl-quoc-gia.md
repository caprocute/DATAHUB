---
trang: luong/L05
ten: Tra cứu CSDL quốc gia qua NDXP
phan_he: PH-14, PH-03, PH-12, PH-09, PH-05, PH-02, PH-13, PH-18
nguon: D02-06 §6.2, D03-02-PH14 §4.4 §4.5 §4.8 §4.10 §4.11 §4.12 §5.1 §5.2, D02-03-PH14 FR-14-010…038 BR-14-001…033, D03-02-PH09 §5.1
cap_nhat: 2026-12-01
---

# L05 · Tra cứu CSDL quốc gia qua NDXP

> Trang điều hướng. Nguồn sự thật: [D02-06 §6.2](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md), [FRS PH-14](../../datahub-docs/02-yeu-cau/frs/D02-03-PH14-frs-ket-noi-quoc-gia.md), [SDD PH-14](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH14-sdd-ket-noi-quoc-gia.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** HTTT của tỉnh (ví dụ hộ tịch, tư pháp) tra dữ liệu dân cư, lý lịch tư pháp, hộ tịch, BHXH hoặc đăng ký doanh nghiệp qua điểm gọi chung của PH-14, tới NDXP (IF-03). Cả tỉnh dùng chung một tài khoản và chứng thư với NDXP, nên Datahub là nơi duy nhất quyết định HTTT nào được tra gì vì mục đích gì.

**Kết quả mong đợi.** HTTT nhận kết quả đã xác minh chữ ký, chuẩn hóa JSON, lọc theo hợp đồng cung cấp lại, kèm `fromCache`, `signatureVerified`, `transactionCode` (đối soát với trung ương, BR-14-020). Thông tin xác thực quốc gia không bao giờ tới HTTT (BR-14-007).

**Tác nhân.** Tài khoản máy của HTTT tỉnh (client `T68-{systemCode}`), cán bộ ATTT (SO) xử lý sự cố chữ ký, quản trị tenant (TA) khai báo hạn mức và phân bổ, ROLE-INTEGRATION_ENGINEER cấu hình luật định tuyến.

**Bounded context.** Chủ luồng: [PH-14 Kết nối quốc gia](../01-mien/bc/PH14-ket-noi-quoc-gia.md) (`dh-runtime` hồ sơ `national-gateway`, mỗi tenant một Deployment). [PH-03](../01-mien/bc/PH03-cong-api.md) (cổng vào, tiêu đề tenant). [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (token, OPA). [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md) (mục đích, chấp thuận, che). [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md) (kết nối, bí mật OAuth của NDXP ở OpenBao, thư viện dùng chung). [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md) (API cung cấp lại). [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md) (sổ giao dịch, SIEM). [PH-18](../01-mien/bc/PH18-van-hanh.md) (thông báo).

**NFR then chốt.** Đệm sau mục đích và trước hạn mức: lượt trúng đệm không tốn hạn mức (NFR-14-005). Cổng quốc gia tối thiểu 3 bản sao trải 2 nút (NFR-14-012). Đây là luồng mang CN2 khối lượng lớn nhất, và là lý do chính khiến Datahub ở cấp độ 3.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  participant H as HTTT tỉnh
  participant AX as APISIX
  participant G as PH-14 cổng quốc gia
  participant OPA as OPA và PH-09
  participant V as Valkey
  participant B as OpenBao transit
  participant N as NDXP
  participant K as Kafka và PH-13
  H->>AX: API-14-075 invocations, token, purpose, mã thủ tục, mã hồ sơ
  AX->>G: Chuyển tiếp, X-DH-Tenant do APISIX đặt
  G->>G: Chặng 1 và 2 xác thực, tra dịch vụ ACTIVE, scope national.invoke
  G->>OPA: Chặng 3 kiểm HTTT, dịch vụ, mục đích, khung giờ
  OPA-->>G: allow
  G->>V: Chặng 5 tra đệm, khóa có tiền tố tenant
  alt Trúng đệm còn hạn
    V-->>G: Mục đệm đã mã hóa
    G-->>H: 200 fromCache true
  else Không trúng
    G->>V: Chặng 6 trừ hạn mức
    G->>B: Ký băm bản tin
    B-->>G: Chữ ký, khóa riêng không rời OpenBao
    G->>N: Bản tin ký số qua egress, mTLS
    N-->>G: Phản hồi ký số
    G->>G: Chặng 7 xác minh chữ ký, chuỗi tin cậy, thời điểm, lặp
    G->>G: Chặng 8 chuẩn hóa, lọc trường theo hợp đồng
    G->>V: Chặng 9 lưu đệm nếu cacheable và không Nhạy cảm
    G-->>H: 200 fromCache false, signatureVerified true
  end
  G-)K: EVT-14-11 giao dịch qua LedgerSpool
```

Mọi lượt gọi ra quốc gia đi qua một đường chín chặng duy nhất (`InvocationPipeline`), nên kiểm mục đích, đệm, hạn mức, ký, xác minh, ghi giao dịch không thể bị bỏ qua hay đảo thứ tự.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 identify | PH-14, PH-03 | API-14-075 `POST /internal/national/v1/invocations` (hoặc API cung cấp lại của PH-02) | JWT, `systemCode` từ `azp`, `transactionCode` `{TENANT}-{yyyyMMdd}-{10 ký tự}` | BR-14-007 mã HTTT lấy từ token, không từ nội dung; so `X-DH-Tenant` với claim | 401, 403; lệch tenant thì 403 và sự kiện an ninh |
| 2 resolve | PH-14 | Tra `SnapshotHolder` | Dịch vụ, nền tảng `ACTIVE`, chưa `securityHold`, scope `national.invoke.{group}` | BR-14-032 dịch vụ tạm ngừng từ chối lượt mới trong 30 giây | ERR-14-001, ERR-14-117 ngừng hoặc `SECURITY_HOLD`, ERR-14-003 |
| 3 purpose | PH-14, PH-12, PH-09 | `PurposeGuard` hỏi OPA; từ mức `RESTRICTED` gọi PH-09 (API-09-227, API-09-231) | `purposeCode`, `procedureCode`, `caseCode`, khung giờ `14.purpose.allowed-hours` | BR-14-008 mục đích hợp lệ, mã thủ tục và mã hồ sơ khi dịch vụ yêu cầu; BR-14-009 che, chấp thuận thuộc PH-09 | ERR-14-106 không được phép; ERR-14-107 thiếu mã hồ sơ; ERR-14-132 OPA hoặc PH-09 không khả dụng thì từ chối an toàn |
| 4 validate | PH-14 | Kiểm `params` theo JSON Schema | Tham số tra cứu (số định danh, họ tên), khoảng thời gian tối đa 31 ngày | Hợp đồng dịch vụ có phiên bản | ERR-14-108 |
| 5 cache | PH-14, Valkey | Khóa `{t68}:nat:c:{gen}:{service}:{operation}:{băm}` | Kết quả `cacheable`, mã hóa bằng khóa tenant | BR-14-014 không đệm dịch vụ `SENSITIVE`, thao tác ghi; BR-14-015 mục đích kiểm trước khi đọc đệm | Trúng thì rút gọn tới chặng 9; `freshData = true` bỏ qua đệm |
| 6 dispatch | PH-14, OpenBao | Ngắt mạch, hạn mức, token OAuth 2.1, ký `transit/sign`, gửi qua egress | Bản tin ký số (CN2), bộ đếm hạn mức theo HTTT và tenant | BR-14-001 bản tin phải ký; BR-14-004 khóa không rời OpenBao; BR-14-006 chỉ hồ sơ `national-gateway` ra egress; BR-14-012 hết hạn mức thì 429; BR-14-013 từ 70% hoãn `BACKGROUND`, từ 95% chỉ `ESSENTIAL` | ERR-14-104 hết hạn mức (kèm `resetAt`, thông tin đệm); ERR-14-112, ERR-14-113 không ký được; ERR-14-103 ngắt mạch; ERR-14-114, ERR-14-115, ERR-14-101 |
| 7 verify | PH-14 | `SignatureVerifier` | Chữ ký phản hồi, chuỗi tin cậy, thời điểm ký, `messageId` | BR-14-002 không đạt thì từ chối dữ liệu; BR-14-003 là sự cố an ninh | ERR-14-109, ERR-14-110, ERR-14-111 |
| 8 normalize | PH-14 | `NationalErrorMapper`, lọc theo `responseFields` | JSON chuẩn, lỗi nghiệp vụ trung ương đã che nội dung kỹ thuật | BR-14-009 chỉ trường cần thiết theo hợp đồng cung cấp lại | ERR-14-102, ERR-14-128 |
| 9 finalize | PH-14, PH-13 | EVT-14-11 `{tenant}.national.transaction.recorded.v1`; `PayloadVault` | Siêu dữ liệu giao dịch giữ 5 năm; nội dung mã hóa DEK tenant giữ mặc định 30 ngày | BR-14-020, BR-14-021 | ERR-14-127; thao tác ghi khi Valkey mất bị chặn |
| Báo lượt | PH-14 → PH-09 | API-09-237 `usage-events:report` theo lô | Lượt khai thác theo (HTTT, mục đích, hợp đồng) | BR-09-020 cảnh báo vượt hạn ngạch trong 5 phút | Hàng chờ thử lại, cảnh báo sau 24 giờ |

Cấu hình đi kèm luồng: dịch vụ và nền tảng (API-14-011, API-14-013), hạn mức trung ương áp (API-14-042), phân bổ theo HTTT (API-14-045), vô hiệu đệm (API-14-047). Bí mật OAuth của NDXP ghi và xoay ở PH-05 (API-05-012, API-05-020).

## 4. Nhất quán, bù trừ và thời gian

**Mô hình.** Luồng đồng bộ không có saga nhiều phân hệ. Giao dịch quốc gia có trạng thái cuối riêng (`COMPLETED_CACHE`, `SUCCEEDED`, `FAILED`, `REJECTED`, `QUOTA_EXCEEDED`, `TIMEOUT`, `SIGNATURE_FAILED`). Sổ giao dịch ghi qua `LedgerSpool` rồi Kafka, nên Kafka ngừng không mất giao dịch.

**Chống trùng cho thao tác ghi.** Thao tác ghi lên quốc gia bắt buộc `Idempotency-Key`, không đệm, không thử lại tự động khi kết quả chưa rõ; đối soát trạng thái trước khi gửi lại (BR-14-030). `IdempotencyStore` giữ 24 giờ; cùng khóa khác nội dung là ERR-14-116; Valkey mất thì chặn thao tác ghi bằng ERR-14-127 thay vì chạy không có bảo đảm.

**Hoàn lại hạn mức.** `QuotaTicket` hoàn bộ đếm khi lỗi xảy ra trước lúc gửi (không ký được, không lấy được token, ngắt mạch). Sau khi bản tin đã rời egress, lượt gọi vẫn tính hạn mức kể cả lỗi (BR-14-012).

**Gộp lượt trùng (single-flight).** Lượt đầu không trúng đệm giữ khóa và đi tiếp, các lượt cùng khóa chờ rồi đọc đệm. Lượt dẫn đầu lỗi thì người chờ tự đi tiếp.

**Hỏng giữa chừng.**

| Điểm hỏng | Ứng xử |
|---|---|
| NDXP lỗi hoặc ngắt mạch | Thử lại chỉ với thao tác đọc hoặc ghi lũy đẳng (BR-14-031). Dịch vụ `staleAllowed` dùng đệm quá hạn có cờ `stale = true` (BR-14-016). Không có đệm hoặc dự phòng thì ERR-14-103. Chuyển hướng dự phòng chỉ cho thao tác đọc cùng nhóm dữ liệu (BR-14-023) |
| Chữ ký phản hồi sai | Từ chối dữ liệu, giao dịch `SIGNATURE_FAILED`, 5 lần trong 10 phút thì nền tảng vào `SECURITY_HOLD`, mở sự cố `signature_incident`, báo SO trong 1 phút, EVT-14-06 tới PH-13. SO giải trừ có lý do (FR-14-031, SDD §5.2). Đường cưỡng chế dùng Valkey nên chặn ngay các lượt sau |
| Không ký được (OpenBao ngừng, chứng thư hết hạn) | Không gửi, ERR-14-112 hoặc ERR-14-113. Bản tin bất đồng bộ ở lại hàng chờ (BR-14-001) |
| Hết hạn mức | 429 ERR-14-104 kèm `resetAt` và thông tin đệm; không gọi ra quốc gia |
| OPA hoặc PH-09 không khả dụng | ERR-14-132, từ chối an toàn |
| Kafka ngừng | `LedgerSpool` giữ rồi đẩy bù |
| Worker chết giữa lượt ghi chưa rõ kết quả | Không tự gửi lại, đối soát bằng mã giao dịch |

**Thời gian.** Hạn chót toàn lượt `service.timeoutMs`, mỗi lời gọi ngoài dùng phần còn lại. Đệm có thời hạn theo dịch vụ, đệm chi tiết của bộ điều hợp ĐVQHNS ví dụ 300 giây (TC-14-155). Nội dung giao dịch tối đa 180 ngày.

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Từ token (`tenant` claim), so với tenant của Deployment (`TenantGuard`) và `X-DH-Tenant` do APISIX đặt (lệch: 403, SEC-80). Chiều vào lấy tenant từ điểm cuối đã đăng ký, không từ nội dung (BR-14-027).
- **Cách ly.** Mỗi tenant một Deployment `national-gateway`. Khóa Valkey có tiền tố `{tenant}:nat:`, người dùng ACL theo tenant (`~{tenant}:nat:*`). Kafka ACL theo tiền tố `{tenant}.national.*` (SEC-82). RLS `FORCE` ở bảng giao dịch (SEC-81). Đối tượng tenant khác trả `404` ERR-14-001 (BR-14-029). Đệm cô lập theo tenant và mục đích kiểm trước đệm, nên HTTT chưa được phép không đọc được kết quả HTTT khác đã làm nóng đệm (BR-14-015).
- **Dữ liệu CN2.** Chặng a, e, h: CN2, mTLS bắt buộc, `purpose` trong token, ký và xác minh chữ ký, egress chỉ tới địa chỉ NDXP (SEC-16). Đệm: đến CN1, mã hóa giá trị bằng khóa tenant, khóa đệm là băm tham số, không đệm dịch vụ Nhạy cảm. Nội dung giao dịch: mã hóa DEK tenant, xem đầy đủ cần quyền có lý do (FR-14-050). Metadata: không ghi tham số định danh rõ, chỉ băm có khóa (HMAC).
- **Khóa và bí mật.** Khóa ký ở OpenBao `transit`, không xuất khóa (SEC-36); thông tin xác thực quốc gia ghi một chiều (BR-14-005).
- **Phát hiện bất thường.** Cảnh báo khai thác bất thường theo HTTT (FR-14-053, EVT-14-16), quét mẫu bảo đảm không có kết quả Nhạy cảm trong Valkey.
- **Kiểm toán.** Mỗi lượt có `transactionCode`, siêu dữ liệu 5 năm; bằng chứng xuất bằng API-14-064; sự cố chữ ký là sự cố an ninh (BR-14-003).

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L05 @FR-14-010 @FR-14-011 @BR-14-008
Tính năng: Tra cứu CSDL quốc gia qua PH-14

  Kịch bản: Đường chính, tra lý lịch tư pháp có mục đích và mã hồ sơ
    Biết HTTT `tu-phap-t68` được cấp dịch vụ lý lịch tư pháp và mục đích `TTHC-LLTP` đã được chủ quản chấp thuận
    Khi HTTT gọi API-14-075 kèm mã thủ tục và mã hồ sơ hợp lệ
    Thì PH-14 kiểm mục đích, ký bản tin bằng OpenBao, gửi NDXP, xác minh chữ ký phản hồi
    Và HTTT nhận 200 với fromCache false, signatureVerified true và transactionCode dạng T68-yyyyMMdd
    Và giao dịch được ghi EVT-14-11, nội dung chỉ lưu mã hóa theo khóa tenant

  @BR-14-015
  Kịch bản: Mục đích không được chấp thuận không đọc được đệm của HTTT khác
    Biết HTTT A đã tra và làm nóng đệm cho dịch vụ đăng ký doanh nghiệp
    Khi HTTT B chưa được phép gọi cùng tham số
    Thì PurposeGuard từ chối trước chặng đệm với ERR-14-106 và không trả kết quả đệm
    Và với dịch vụ mức Nhạy cảm, mọi lượt bỏ qua đệm hoàn toàn

  @BR-14-012 @BR-14-013
  Kịch bản: Hết hạn mức và ưu tiên dịch vụ thiết yếu
    Biết hạn mức của tỉnh dùng tới 96% trong chu kỳ
    Khi một tác vụ nền BACKGROUND và một tra cứu ESSENTIAL cùng gọi
    Thì tác vụ nền bị hoãn, tra cứu ESSENTIAL vẫn đi
    Và khi chạm 100% HTTT nhận 429 ERR-14-104 kèm resetAt và thông tin đệm khả dụng, không có lượt nào ra quốc gia

  @FR-14-031 @BR-14-003
  Kịch bản: Hỏng giữa chừng, chữ ký phản hồi sai
    Biết NDXP trả phản hồi có chữ ký không khớp
    Khi PH-14 xác minh ở chặng 7
    Thì giao dịch SIGNATURE_FAILED, HTTT nhận lỗi ERR-14-109 và không nhận dữ liệu
    Và sau 5 lần trong 10 phút nền tảng vào SECURITY_HOLD, SO được báo và EVT-14-06 tới PH-13
    Và các lượt tiếp theo bị chặn ERR-14-117 cho tới khi SO giải trừ có lý do

  @FR-14-038 @FR-14-037 @BR-14-016
  Kịch bản: Hỏng giữa chừng, NDXP ngừng và dùng đệm quá hạn có cờ
    Biết NDXP trả lỗi liên tục, bộ ngắt mạch mở, dịch vụ tra hộ tịch có staleAllowed và đệm quá hạn
    Khi HTTT gọi thao tác đọc
    Thì kết quả trả kèm stale true, bên gọi có thể từ chối dữ liệu quá hạn
    Và với dịch vụ không staleAllowed hoặc thao tác ghi, HTTT nhận ERR-14-103 và không có gửi lại tự động

  @BR-14-030
  Kịch bản: Thao tác ghi gửi lại cùng khóa không nhân đôi
    Biết HTTT gửi thao tác ghi với Idempotency-Key K và kết nối bị ngắt trước khi nhận phản hồi
    Khi HTTT gửi lại cùng K cùng nội dung
    Thì PH-14 trả lại kết quả đã lưu hoặc 202 kèm transactionCode cũ, không gửi lượt thứ hai tới NDXP
    Và gửi cùng K khác nội dung thì nhận 409 ERR-14-116

  @BR-14-029 @BR-14-015 @SEC-87
  Kịch bản: Cách ly tenant, giao dịch và đệm không chéo tỉnh
    Biết T68 và T91 cùng tra một số định danh qua dịch vụ cacheable
    Khi HTTT của T91 tra kết quả mà T68 đã làm nóng đệm
    Thì khóa đệm của T91 mang tiền tố T91 nên không trúng đệm của T68 và PH-14 của T91 gọi riêng
    Và cán bộ T91 truy vấn giao dịch có transactionCode của T68 nhận 404 ERR-14-001
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| HTTT tỉnh → PH-14 | `ph14/openapi-national.yaml` API-14-075, API cung cấp lại | Spectral, oasdiff, Pact | PH-14 |
| PH-14 → NDXP (IF-03) | Hợp đồng dịch vụ quốc gia theo từng bộ điều hợp (tư pháp, BHXH, doanh nghiệp…) | Giả lập NDXP bằng Microcks hoặc WireMock, phản hồi mẫu có chữ ký đúng và sai | PH-14 |
| PH-14 → PH-09 | `ph09/openapi-privacy.yaml` API-09-227, API-09-231, API-09-237 | Pact (can-i-deploy), chính sách OPA | PH-09 |
| PH-14 → PH-05 | `ph05/openapi-adapter.yaml` API-05-012, API-05-020 (bí mật kết nối OAuth) | Pact | PH-05 |
| PH-14 → PH-02 | Cung cấp lại thành API: `ph02/openapi-catalog.yaml` (FR-14-009) | Pact | PH-02 |
| PH-14, PH-03 → sự kiện | `ph14/asyncapi-national.yaml` EVT-14-01, 06, 07, 10, 11, 13 | Apicurio BACKWARD | PH-14 |
| PH-13, PH-16 ← PH-14 | EVT-14-01, EVT-14-11, EVT-14-12 | Apicurio BACKWARD | PH-14 |

Kiểm thử miền: TC-14-028 (gọi dịch vụ DLCN đủ mục đích), TC-14-029 (từ chối), TC-14-044 (chữ ký phản hồi sai), TC-14-115 (xác minh chữ ký theo chế độ) trong [D05-02-PH14](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH14-test-case.md). NDXP là hệ ngoài nên mọi kiểm thử dùng giả lập, không gọi NDXP thật trong CI.

## 8. Nguồn và trang liên quan

- [D02-06 §6.2](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) và bảng chặng 6.2-a…h
- [FRS PH-14](../../datahub-docs/02-yeu-cau/frs/D02-03-PH14-frs-ket-noi-quoc-gia.md) FR-14-010, 011, 024…038; [SDD PH-14](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH14-sdd-ket-noi-quoc-gia.md) §4.4, §4.5, §4.8, §4.10 đến §4.12, §5.1, §5.2
- [SDD PH-09](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH09-sdd-quyen-rieng-tu.md) §5.1
- Trang bc: [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md), [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md), [PH-03](../01-mien/bc/PH03-cong-api.md)
- Luồng liên quan: [L04](L04-tra-cuu-dong-bo-qua-cong.md) (chuỗi chốt của cổng), [L08](L08-dong-bo-danh-muc.md) (cổng tiếp hợp danh mục cho PH-07)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. D02-06 §6.2 vẽ PH-14 chuẩn bị `6.2.1 Cổng API xác thực` và nói đường tới NDXP là một chuỗi năm khối; SDD PH-14 §4.4 hiện thực thành chín chặng (`identify` đến `finalize`), trong đó chặng 4 (validate) và chặng 8, 9 không có trong sơ đồ D02-06. Không mâu thuẫn, SDD chi tiết hơn.
2. D02-06 §6.2 ghi giữ nội dung giao dịch mặc định 30 ngày, tối đa 180; FRS BR-14-021 ghi mặc định 30 ngày "có thể 0".
