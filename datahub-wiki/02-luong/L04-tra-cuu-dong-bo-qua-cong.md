---
trang: luong/L04
ten: Tra cứu đồng bộ giữa hai HTTT qua cổng
phan_he: PH-03, PH-12, PH-02, PH-04, PH-05, PH-09, PH-13, PH-20
nguon: D02-06 §6.1, D03-01 SAD §7.4.1, D03-02-PH03 §4.4 §4.5 §5.1 §5.2 §5.3 §5.11, D03-02-PH09 §5.1 §5.2, D03-02-PH04 §4.6
cap_nhat: 2026-12-01
---

# L04 · Tra cứu đồng bộ giữa hai HTTT qua cổng

> Trang điều hướng. Nguồn sự thật: [D02-06 §6.1](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md), [SAD §7.4.1](../../datahub-docs/03-thiet-ke/D03-01-sad.md), [SDD PH-03](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH03-sdd-cong-api.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** HTTT A (đã `ACTIVE`, đã có đăng ký sử dụng `GRANTED` theo [L03](L03-cong-bo-va-dang-ky-api.md)) gọi API do HTTT B công bố. Backend có thể là HTTT B trực tiếp, một luồng Camel của PH-04 trong `dh-runtime` khi cần chuyển đổi định dạng, hoặc adapter hệ cũ của PH-05. APISIX xử lý ba trường hợp như nhau.

**Kết quả mong đợi.** Phản hồi trả về HTTT A trong ngưỡng độ trễ của gói, nội dung không được lưu ở bất kỳ kho nào của Datahub, siêu dữ liệu lượt gọi (ai gọi gì khi nào, kết quả, kích thước) đủ để kiểm toán và thống kê.

**Tác nhân.** Tài khoản máy của HTTT A (client `T68-{systemCode}`). Gián tiếp: TO, SO xem nhật ký truy cập (quyền `log-read`).

**Bounded context.** [PH-12 Định danh](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (token, OPA). [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) (APISIX, Valkey). [PH-02 Danh mục](../01-mien/bc/PH02-danh-muc-dich-vu.md) (cấu hình công bố, gói). [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md) và [PH-05 Bộ điều hợp](../01-mien/bc/PH05-bo-dieu-hop.md) (backend là luồng hoặc hệ cũ). [PH-09 Quyền riêng tư](../01-mien/bc/PH09-quyen-rieng-tu.md) (mục đích, che). [PH-13 Giám sát](../01-mien/bc/PH13-giam-sat-kiem-toan.md) (siêu dữ liệu). [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) (hạn mức tenant, cấp từ [L01](L01-khoi-tao-tenant.md)).

**NFR then chốt.** Control plane không nằm trên đường đi: mọi quyết định dùng dữ liệu đã nạp ở APISIX, OPA, Valkey (nguyên tắc 5 của SDD PH-03). Thu hồi token và tạm ngừng consumer hiệu lực không quá 60 giây (BR-03-021). Đây là luồng lưu lượng lớn nhất của nền tảng.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  participant A as HTTT A gọi
  participant KC as Keycloak realm dh-t68
  participant AX as APISIX apisix-int
  participant VK as Valkey
  participant OPA as OPA sidecar
  participant RT as dh-runtime luồng PH-04
  participant B as HTTT B hoặc adapter PH-05
  participant PV as PH-09 kế hoạch che
  participant OB as OTel Collector và PH-13
  A->>KC: client_credentials, private_key_jwt hoặc mTLS
  KC-->>A: Token máy 5 phút, claim tenant T68, scope api và purpose
  A->>AX: HTTPS, Bearer, traceparent
  AX->>AX: dh-auth kiểm chữ ký bằng JWKS đệm, tenant, consumer, đăng ký, phạm vi
  AX->>AX: Xóa X-DH-* của client, đặt X-DH-Tenant X-DH-Consumer
  AX->>VK: dh-limit đếm hạn mức HTTT, chu kỳ, tenant
  VK-->>AX: Còn hạn mức
  AX->>OPA: Hỏi quyết định vai trò, tenant, phân loại, purpose
  OPA-->>AX: allow
  AX->>RT: Chuyển tiếp qua mTLS mesh, kèm X-DH-Tenant
  RT->>B: receive, schema, authz, transform, enrich, route, deliver
  B-->>RT: Phản hồi
  RT->>PV: respond, mask-plans:resolve, messages:apply cho trường cần che
  RT-->>AX: Phản hồi đã che theo mục đích
  AX-->>A: Phản hồi, X-RateLimit-Remaining
  AX-)OB: Siêu dữ liệu lượt gọi, không có thân
```

Một lượt gọi đi một chiều qua chuỗi chốt của APISIX rồi tới backend. Khi không cần chuyển đổi, APISIX chuyển thẳng tới HTTT B và các khối PH-04, PH-09 trong hình bị bỏ.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 Lấy token | PH-12 | OAuth `client_credentials`, `private_key_jwt` hoặc mTLS (API-12-064, API-12-065 đã đăng ký ở [L02](L02-ket-nap-httt.md)) | Token ES256 hoặc PS256, sống 5 phút, claim `tenant`, `azp`, `scope` | BR-03-004 token ràng buộc chứng thư `cnf` với HTTT Nhạy cảm | Client bị vô hiệu thì không cấp token |
| 2 Chốt biên | PH-03 | `dh-edge`, `dh-ip-block`, WAF Coraza | TLS 1.3, IP, luật WAF | BR-03-003 TLS 1.3 | ERR-03-109 WAF chặn; ERR-03-110 IP bị chặn |
| 3 Xác thực | PH-03 | `dh-auth` (12 bước) | Chữ ký, `iss`, `aud`, `exp`, tenant, consumer, `cnf`, đăng ký, phạm vi | BR-03-002 tenant chỉ từ token; BR-03-004 không gọi Keycloak mỗi lượt | ERR-03-102, 103, 104 token; ERR-03-106 sai tenant; ERR-03-127 consumer bị tạm ngừng; ERR-03-108 lệch chứng thư; ERR-03-111 chưa đăng ký sử dụng; ERR-03-107 thiếu phạm vi |
| 4 Gán tiêu đề nội bộ | PH-03 | `X-DH-Tenant`, `X-DH-Client`, `X-DH-Consumer` | Tiêu đề do cổng đặt, `X-DH-*` của client bị xóa | SEC-80 | Không |
| 5 Thu hồi, kill-switch, đường dẫn | PH-03 | `dh-revocation`, `dh-kill-switch`, `dh-path-acl` | Danh sách chặn token, consumer, route; cây đường dẫn cho phép | BR-03-021 hiệu lực không quá 60 giây | ERR-03-113 đường dẫn ngoài phạm vi gói; ERR-03-123 route bị dừng hoặc tạm ngừng |
| 6 Hạn mức | PH-03, Valkey | `dh-limit`, `dh-adaptive-throttle` | Ba tầng: tần suất theo HTTT, hạn ngạch chu kỳ, hạn mức tenant (từ PH-20) | BR-03-005 theo HTTT không theo IP; BR-03-024 tiêu đề `X-RateLimit-*` | ERR-03-116, ERR-03-117, ERR-03-118 (429); Valkey mất thì suy giảm cục bộ có cảnh báo (BR-03-025) |
| 7 Kiểm lược đồ | PH-03 | `request-validation` | Lược đồ yêu cầu sinh từ đặc tả (SEC-43) | Chỉ phương thức, đường dẫn đã công bố | 4xx do cổng sinh, RFC 9457 (BR-03-023) |
| 8 Ủy quyền | PH-12 OPA | Plugin `opa` | Vai trò, tenant, mức phân loại, `purpose` | BR-03-008 cổng chỉ kiểm thô, chi tiết ở OPA; SEC-37 mục đích được chấp thuận cho hợp đồng Nhạy cảm | ERR-03-112 OPA từ chối; ERR-03-124 OPA không phản hồi thì đóng an toàn |
| 9 Mục đích | PH-09 | `PurposeDecisionService` (API-09-227 `purpose:decide`) chỉ khi bundle OPA quá hạn hoặc cần giải thích; báo lượt qua API-09-237 | `decision`, `allowedFields`, `obligations` | BR-09-019 mục đích theo mức hợp đồng; BR-09-018 bundle ký, hạn 60 phút | ERR-09-102 mục đích không được phép (403) |
| 10 Chuyển đổi | PH-04, PH-05 | Khung chín chặng `dh-stage-receive` … `dh-stage-respond` | Bản tin theo hợp đồng, chuyển mã qua PH-07 | BR-04-002 đủ chín chặng đúng thứ tự | Lỗi chuyển đổi vào DLQ theo L11, không ghi log |
| 11 Gọi backend | PH-03, HTTT B | Proxy qua mTLS mesh, `api-breaker` | Yêu cầu, phản hồi (chỉ trong bộ nhớ) | BR-03-011 backend hỏng thì 503 kèm `Retry-After` | ERR-03-120 mạch mở (503), ERR-03-121 quá hạn (504), ERR-03-122 phản hồi không hợp lệ (502) |
| 12 Che | PH-09, PH-04 | API-09-228 `mask-plans:resolve`, API-09-229 `messages:apply`, API-09-231 `classification:check` | Kế hoạch che theo vai trò, mục đích, kênh | BR-09-021 `SENSITIVE` che mặc định; BR-09-027 không có kế hoạch thì chỉ trả `PUBLIC` với `X-Datahub-Masking: fallback` | Luồng đóng an toàn (từ chối) khi hết đệm |
| 13 Ghi siêu dữ liệu | PH-13 | `file-logger` → OTel Collector → ClickHouse | Ai gọi, API, thời điểm, kết quả, kích thước, `traceId` | BR-03-007 không ghi thân, tiêu đề xác thực, giá trị tham số truy vấn | Collector ngừng thì giữ ở đĩa gửi lại, đầy thì bỏ cũ nhất |

## 4. Nhất quán, bù trừ và thời gian

**Không có saga.** Luồng này là đồng bộ, không có ghi nghiệp vụ nhiều phân hệ nên không cần bù trừ. Nhất quán nằm ở chỗ dữ liệu cấu hình mà APISIX, OPA, Valkey dùng đã được nạp bằng ảnh chụp có phiên bản và chữ ký ([L03](L03-cong-bo-va-dang-ky-api.md)).

**Hỏng giữa chừng.**

| Điểm hỏng | Ứng xử |
|---|---|
| Keycloak ngừng | Token đã cấp vẫn kiểm được bằng JWKS đệm; JWKS quá 24 giờ không làm mới thì ERR-03-124 (503) đóng an toàn |
| Valkey mất | Hạn ngạch mở có cảnh báo, tần suất và hạn mức tenant đếm cục bộ chia theo số bản sao; danh sách chặn dùng bộ đệm gần nhất (BR-03-025) |
| OPA không phản hồi quá `gw.opa.timeoutMs` | Chốt bảo mật đóng an toàn, từ chối |
| Backend không khỏe hoặc mạch mở | 503 nhanh kèm `Retry-After`, thăm dò định kỳ, không dồn tải (BR-03-011) |
| PH-04 chuyển đổi lỗi | Bản tin vào DLQ theo luồng xử lý bản tin lỗi (L11), phản hồi lỗi chuẩn hóa, không ghi vào log |
| PH-09 không phản hồi | Dùng kế hoạch che đệm; hết đệm thì luồng đóng an toàn |
| PH-13 hoặc Collector ngừng | Lượt gọi không bị chặn; siêu dữ liệu giữ cục bộ rồi gửi lại |
| `dh-connect` ngừng | Không ảnh hưởng lượt gọi (control plane ngoài đường đi) |

**Thời gian.** Token 5 phút (SEC-25). Đệm quyết định mục đích `ALLOW` tối đa 15 giây, xóa ngay khi nhận EVT-09-07 hoặc EVT-09-08 (chấp thuận bị tạm ngừng hoặc thu hồi). Chặn nhanh qua khóa Valkey, hiệu lực dưới 60 giây.

**Thứ tự chốt.** `dh-edge`, IP, WAF, CORS, `dh-auth`, thu hồi, kill-switch, đường dẫn, hạn mức, kiểm lược đồ, `opa`, `api-breaker` (SDD PH-03 §4.2). `request-validation` đứng trước `opa` vì khác pha, không đổi ý nghĩa bảo vệ.

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Chỉ từ token đã xác minh, đối chiếu với tenant của realm `iss` qua bảng `issuers` (không đọc tên realm từ chuỗi `iss`) và tenant của route. Cổng xóa mọi `X-DH-*` của client rồi tự đặt (BR-03-002, SEC-80). `dh-runtime` kiểm lại `X-Dh-Tenant` ở chặng `receive` (`TenantGuard`) và cấm `setHeader` tên `dh-tenant` trong luồng (lint VR-14).
- **Cách ly.** Host hoặc tiền tố đường dẫn thuộc đúng một tenant; route tenant này không bao giờ khớp lượt gọi của tenant kia (BR-03-026). Khóa Valkey có tiền tố tenant. Tenant không khớp ghi sự kiện an ninh EVT-03-09 (ERR-03-106). Nhật ký tra cứu tự thêm điều kiện tenant từ token (BR-03-028).
- **Nội dung không lưu.** Thân bản tin chỉ ở bộ nhớ APISIX và `dh-runtime`. Định dạng nhật ký chỉ liệt kê biến cho phép nên nội dung không có đường nào vào log; OTel Collector che lần hai và từ chối bản ghi thiếu nhãn tenant. Bước `log` trong luồng bị lint cấm ghi thân bản tin hợp đồng Nhạy cảm (SEC-46).
- **Mức hợp đồng.** mTLS bắt buộc với hợp đồng Nhạy cảm (SEC-24), OPA từ chối nếu `purpose` chưa được chấp thuận cho HTTT gọi (SEC-37).
- **Nhóm dữ liệu D02-06 §6.1.** Chặng a, c, d, e: theo hợp đồng (nội dung theo mức của API); bộ đếm hạn mức, siêu dữ liệu: nội bộ nền tảng.
- **Kiểm toán.** Siêu dữ liệu lượt gọi và sự kiện an ninh qua PH-13. Che dữ liệu ghi số lượng theo trường, không ghi giá trị.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L04 @FR-03-012 @BR-03-002
Tính năng: Tra cứu đồng bộ giữa hai HTTT qua cổng

  Kịch bản: Đường chính, HTTT A gọi API của HTTT B
    Biết HTTT `bo-ngoai` ở T68 có đăng ký sử dụng GRANTED cho API `tra-cuu-ho-tich` gói `chuan`
    Khi `bo-ngoai` lấy token máy rồi gọi API qua apisix-int kèm traceparent
    Thì APISIX kiểm token bằng JWKS đệm, đặt X-DH-Tenant là T68, hạn mức còn, OPA cho phép
    Và HTTT B trả 200, phản hồi tới A kèm X-RateLimit-Remaining
    Và PH-13 nhận một bản ghi siêu dữ liệu không có thân bản tin và không có giá trị tham số truy vấn

  @BR-03-005 @BR-03-024
  Kịch bản: Vượt hạn mức, dừng tại cổng
    Biết gói `chuan` có hạn mức 40 lượt mỗi giây cho HTTT `bo-ngoai`
    Khi `bo-ngoai` gửi 60 lượt trong một giây
    Thì các lượt vượt nhận 429 ERR-03-116 kèm Retry-After và backend không nhận các lượt đó
    Và HTTT khác dùng chung địa chỉ IP sau NAT không bị ảnh hưởng

  @FR-03-017 @SEC-37
  Kịch bản: Hợp đồng Nhạy cảm, mục đích không được chấp thuận
    Biết API có trường Nhạy cảm và HTTT A chưa có chấp thuận mục đích `TTHC-HO-TICH` ở PH-09
    Khi A gọi API với token chứa scope purpose đó
    Thì OPA từ chối, A nhận 403 ERR-03-112 hoặc ERR-09-102 và không có lượt nào tới backend
    Và lượt từ chối được ghi siêu dữ liệu và đếm cho phát hiện khai thác

  @FR-09-019 @BR-09-018
  Kịch bản: Hỏng giữa chừng, bundle OPA quá hạn
    Biết bundle ký của OPA quá hạn validUntil và PH-09 vẫn phục vụ
    Khi HTTT gọi API mức Nhạy cảm
    Thì điểm thực thi hỏi PH-09 qua API-09-227 để quyết định và vẫn trả đúng ALLOW hoặc DENY
    Và khi PH-09 cũng không phản hồi, hợp đồng Nhạy cảm bị từ chối thay vì cho qua

  @BR-03-011
  Kịch bản: Hỏng giữa chừng, backend không khỏe
    Biết mọi backend của upstream của API `tra-cuu-ho-tich` đều không khỏe và api-breaker đã mở mạch
    Khi HTTT A gọi API
    Thì cổng trả 503 kèm Retry-After ngay mà không chờ hết thời hạn và không dồn lưu lượng vào backend
    Và khi backend phục hồi, thăm dò định kỳ đóng mạch và lượt gọi tiếp theo nhận 200

  @BR-03-026 @SEC-80
  Kịch bản: Cách ly tenant, token T91 không gọi được route của T68
    Biết API `tra-cuu-ho-tich` là route của T68 và HTTT `so-y-te` ở T91 có token hợp lệ cho realm dh-t91
    Khi `so-y-te` gọi host và đường dẫn của route T68, kèm tiêu đề X-DH-Tenant là T68
    Thì tiêu đề giả bị xóa, dh-auth thấy tenant của token khác tenant của route và trả ERR-03-106
    Và sự kiện an ninh EVT-03-09 được ghi và không có lượt nào chạm backend của T68

  @BR-03-021
  Kịch bản: Tạm ngừng HTTT có hiệu lực dưới 60 giây
    Biết HTTT A đang gọi liên tục và PH-01 tạm ngừng HTTT A
    Khi 60 giây trôi qua
    Thì mọi lượt gọi của A bị chặn ở cổng với ERR-03-127 dù token còn hạn
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| HTTT A → APISIX | Hợp đồng OpenAPI của API được công bố (`ph02/openapi-catalog.yaml` là nguồn đặc tả đã nạp); lỗi RFC 9457 `ERR-03-1xx` | Spectral, oasdiff (phá vỡ), kiểm tổng hợp bằng WireMock giả lập HTTT B | Chủ dịch vụ (HTTT B) |
| APISIX → Keycloak | JWKS, `client_credentials` (`ph12/openapi-iam.yaml`) | Testcontainers Keycloak | PH-12 |
| APISIX → OPA | Bundle ký, quyết định (`purpose:decide` API-09-227 khi cần) | Kiểm thử chính sách OPA, Pact cho `ph09/openapi-privacy.yaml` | PH-09, PH-12 |
| PH-04 runtime → PH-09 | API-09-228, 229, 231 (`ph09/openapi-privacy.yaml`) | Pact (can-i-deploy) | PH-09 |
| PH-04 runtime → PH-05 | `ph05/openapi-adapter.yaml` | Pact, WireMock hệ cũ | PH-05 |
| APISIX → PH-13 (siêu dữ liệu) | Lược đồ bản ghi `access.log`, nhãn tenant bắt buộc | Kiểm lược đồ, Testcontainers OTel Collector | PH-13, PH-03 |
| PH-03 ↔ PH-02 | Cấu hình công bố (xem L03) | Pact | PH-02 |
| Sự kiện an ninh, ngưỡng | `ph03/asyncapi-gateway.yaml` EVT-03-07, EVT-03-09, EVT-03-12 | Apicurio BACKWARD | PH-03 |

Kiểm thử miền: TC-03-030 (token tenant khác), TC-03-042 và TC-03-043 (hạn mức theo HTTT), TC-03-047 (hạn mức tenant và cách ly) trong [D05-02-PH03](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH03-test-case.md). Kiểm tải và kiểm tổng hợp theo kế hoạch hiệu năng của PH-03.

## 8. Nguồn và trang liên quan

- [D02-06 §6.1](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md); [SAD §7.4.1](../../datahub-docs/03-thiet-ke/D03-01-sad.md)
- [SDD PH-03](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH03-sdd-cong-api.md): bảng thứ tự plugin, `dh-auth` 12 bước, §5.1 đến §5.3, §5.11
- [SDD PH-09](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH09-sdd-quyen-rieng-tu.md): §5.1 quyết định mục đích, §5.2 áp che; [SDD PH-04](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH04-sdd-tich-hop.md) §4.6 khung chín chặng
- Trang bc: [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md), [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md), [PH-04](../01-mien/bc/PH04-tich-hop.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md)
- Luồng liên quan: [L03](L03-cong-bo-va-dang-ky-api.md) (cấp quyền), [L05 Tra cứu CSDL quốc gia](L05-tra-cuu-csdl-quoc-gia.md) (backend là adapter PH-14), [L11](L11-xu-ly-ban-tin-loi.md) (DLQ)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. SAD §7.4.1 và D02-06 §6.1 vẽ plugin `limit-count`; SDD PH-03 thay bằng plugin `dh-limit` (ba tầng đếm trong một lượt Valkey, cửa sổ trượt) và thêm bốn plugin Datahub ngoài FRS. Hành vi giữ nguyên.
2. SDD PH-03 đảo thứ tự chốt 9 (OPA) và chốt 10 (kiểm tra lược đồ) so với FRS PH-03 mục 2.4 vì khác pha APISIX (`rewrite` trước `access`); ý nghĩa bảo vệ không đổi.
3. D02-06 §6.1 ghi siêu dữ liệu vào `DS-16 LGTM` và `DS-17 dh-olap`; SDD PH-03 §5.11 ghi qua OTel Collector vào ClickHouse của PH-13.
