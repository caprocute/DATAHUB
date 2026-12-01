---
trang: luong/L03
ten: Công bố API và đăng ký sử dụng
phan_he: PH-02, PH-03, PH-15, PH-12, PH-01, PH-04, PH-14, PH-18
nguon: D03-02-PH02 §4.9 §4.10 §5.1 §5.3 §8.4, D02-03-PH02 FR-02-034…036 FR-02-046…048 FR-02-059, D03-02-PH03 §ảnh chụp cấu hình, D03-02-PH15 §4.12, D03-01 SAD §7.3
cap_nhat: 2026-12-01
---

# L03 · Công bố API và đăng ký sử dụng

> Trang điều hướng. Nguồn sự thật: [FRS PH-02](../../datahub-docs/02-yeu-cau/frs/D02-03-PH02-frs-danh-muc-dich-vu.md), [SDD PH-02](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH02-sdd-danh-muc-dich-vu.md), [SDD PH-03](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH03-sdd-cong-api.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Một HTTT đã `ACTIVE` ([L02](L02-ket-nap-httt.md)) muốn chia sẻ dịch vụ: chủ dịch vụ đăng ký API, nạp đặc tả OpenAPI, khai backend và gói sử dụng, gửi duyệt. Sau khi API công bố, HTTT khác đăng ký sử dụng, được duyệt và được cấp quyền gọi.

**Kết quả mong đợi.**
1. Phiên bản API `PUBLISHED` trong danh mục, route đã nạp ở APISIX, hiện ở cổng nhà phát triển (PH-15).
2. Đăng ký sử dụng `ACTIVE` với `grantStatus = GRANTED`: phạm vi `api:{apiCode}:{planCode}` gắn ở PH-12, consumer ở APISIX, p95 không quá 30 giây từ lúc duyệt (NFR-02-005).
3. Gọi dữ liệu thật tiếp theo đi qua [L04](L04-tra-cuu-dong-bo-qua-cong.md).

**Tác nhân.** SV chủ dịch vụ, CA người duyệt dịch vụ, OR cán bộ đầu mối của tổ chức khai thác, TA quản trị tỉnh, TO vận hành tỉnh, SO cán bộ ATTT (viết tắt theo FRS PH-02).

**Bounded context.** Chủ luồng: [PH-02 Danh mục dịch vụ](../01-mien/bc/PH02-danh-muc-dich-vu.md) (control plane). [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) (nạp route, consumer vào APISIX). [PH-15 Cổng nhà phát triển](../01-mien/bc/PH15-cong-nha-phat-trien.md) (hiển thị, gửi ủy thác). [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (scope, OPA). [PH-01](../01-mien/bc/PH01-ket-nap-httt.md) (định danh máy). [PH-04](../01-mien/bc/PH04-tich-hop.md) (API sinh từ luồng REST). [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md) (đồng bộ danh mục lên nền tảng quốc gia). [PH-18](../01-mien/bc/PH18-van-hanh.md) (việc, thông báo). PH-02, PH-03 (phần control), PH-15 cùng DU `dh-connect`, khác module Modulith.

**NFR then chốt.** Duyệt tới cấp phạm vi p95 ≤ 30 giây (NFR-02-005). Data plane tiếp tục phục vụ ≥ 24 giờ khi `dh-connect` ngừng (NFR-02-008). Cấu hình tới nút APISIX thường dưới 10 giây qua ảnh chụp có chữ ký.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  actor SV as Chủ dịch vụ
  actor CA as Người duyệt
  actor OR as Đầu mối HTTT khai thác
  participant P15 as PH-15 cổng
  participant P2 as PH-02 catalog
  participant P3 as PH-03 gateway
  participant AX as APISIX
  participant P12 as PH-12
  participant K as Kafka
  SV->>P2: API-02-014 đăng ký API, API-02-015 nạp đặc tả
  SV->>P2: API-02-027 backend, API-02-034 gói, API-02-036 chính sách
  SV->>P2: API-02-042 gửi duyệt phiên bản
  P2->>K: EVT-02-04 version.submitted
  CA->>P2: API-02-045 duyệt, bốn mắt
  P2->>P3: API-02-080 PublishedConfigApi lấy dữ liệu công bố
  P3->>AX: Ảnh chụp ký, nạp nguyên tử
  P3->>P2: API-02-082 xác nhận đã nạp
  P2->>K: EVT-02-05 version.published, PH-15 làm mới
  OR->>P15: API-15-087 đăng ký sử dụng API
  P15->>P2: API-02-058 gửi đăng ký, ủy thác kèm token người dùng
  CA->>P2: API-02-045 duyệt đăng ký hoặc tự duyệt theo chính sách
  P2->>P12: SCOPE_ATTACH gắn scope vào client và OPA
  P2->>P3: GATEWAY_APPLY thêm consumer vào nhóm của gói
  P3->>P2: API-02-082 xác nhận
  P2->>K: EVT-02-10 subscription.activated
  P2-->>OR: Đã cấp quyền, kèm đường dẫn gọi
```

PH-02 là nguồn sự thật của cấu hình công bố, PH-03 chỉ nạp và thực thi. Hai saga nối tiếp nhau: công bố (chờ gateway xác nhận rồi mới ghi `PUBLISHED`) và cấp phạm vi (PH-12 đứng trước PH-03 có chủ ý).

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 Đăng ký API | PH-02 | API-02-014 `POST /apis`, API-02-015 `POST /spec-uploads` (hoặc API-02-017 từ luồng PH-04) | `apiCode`, context-path `/{nhóm}/{apiCode}/v{major}`, đặc tả OpenAPI 3.1, chủ quản | BR-02-021 mã bất biến; BR-02-022 context-path duy nhất; BR-02-032 SV chỉ sửa API của tổ chức mình; BR-02-030 API `origin = FLOW` không sửa tay hợp đồng | ERR-02-019 context-path xung đột |
| 2 Kiểm đặc tả | PH-02 | API-02-021 `lint-runs`, API-02-022 `spec-lint` | Lớp 1 chuẩn OpenAPI, lớp 2 quy ước nền tảng, quét bí mật | BR-02-015 không bí mật hoặc DLCN thật trong ví dụ, chặn gửi duyệt | API-02-092 chấp nhận cảnh báo kèm lý do; API-02-093, API-02-094 tranh luận bí mật |
| 3 Backend, SLA | PH-02 | API-02-027, API-02-028, API-02-073 | Backend, trọng số, kiểm tra sức khỏe, SLA | BR-02-023 đích trong danh sách cho phép, TLS ≥ 1.2; BR-02-024 ít nhất một backend `ACTIVE` | Không có backend thì không gửi duyệt |
| 4 Gói sử dụng | PH-02 | API-02-034, API-02-036, API-02-037 | Kiểu xác thực, hạn mức, đường dẫn cho phép, `autoApprove` | BR-02-016 kiểu xác thực theo mức phân loại; BR-02-017 gói `PUBLISHED` chỉ sửa theo hướng tương thích | Gói thiếu thì không gửi duyệt |
| 5 Gửi duyệt | PH-02 | API-02-042 `:submit`, EVT-02-04 | `review_request OPEN`, phiên bản `PENDING` | `SubmissionGate` chạy lint, backend, gói, SLA, thử `TEST` | API-02-043 rút lại |
| 6 Duyệt bốn mắt | PH-02 | API-02-045 `:approve` hoặc API-02-046 `:reject` | Quyết định, `publish_job QUEUED`, `sourceVersion N+1` | Người duyệt khác người gửi, chạy lại gate, so băm đặc tả | ERR-02-011, ERR-02-015 hai người duyệt cùng lúc |
| 7 Công bố ra gateway | PH-02, PH-03 | API-02-047 `:publish`, API-02-080 (`catalog:gateway-read`), API-02-082 (`catalog:gateway-ack`), EVT-03-01 | Ảnh chụp cấu hình ký bằng `transit/keys/dh-gateway-snapshot`, route, consumer | "Kích hoạt chờ xác nhận mới ghi, hạn chế ghi ngay rồi xác nhận sau" | ERR-02-033 cổng không nhận trong 30 giây thì thử lại; EVT-03-12 ảnh chụp bị từ chối |
| 8 Danh mục và cổng | PH-02, PH-15 | EVT-02-05, EVT-02-06; API-02-081 | Danh mục theo mức hiển thị, đặc tả đã gộp | BR-02-039 bản `DRAFT`, `PENDING` chỉ chủ quản thấy; BR-02-037 mức hiển thị theo phân loại | API-02-053 đặt hoặc gỡ khỏi cổng |
| 9 Đăng ký sử dụng | PH-15, PH-02 | API-15-087 → API-02-058 `POST /subscriptions`, EVT-02-09 | Mục đích, khối lượng, căn cứ pháp lý khi dữ liệu cá nhân hoặc từ mức Hạn chế | BR-02-011 HTTT `ACTIVE`, phiên bản và gói `PUBLISHED`; BR-02-012; BR-02-027 một đăng ký hiệu lực cho một phiên bản; BR-02-041 không vượt trần phạm vi ở PH-01 | ERR-02-025, ERR-02-026, ERR-02-027, ERR-02-028, ERR-02-029 |
| 10 Duyệt đăng ký | PH-02 | API-02-045 hoặc tự duyệt | `ACTIVE`, `grant_job NEW` | BR-02-026 tự duyệt chỉ khi `autoApprove` và không vượt `02.subscription.auto-approve.max-class` | Từ `RESTRICTED` trở lên cần CA hoặc TA |
| 11 Cấp phạm vi | PH-02, PH-01, PH-12, PH-03 | `GrantOrchestrator`: `CREDENTIAL_CHECK`, `SCOPE_ATTACH`, `GATEWAY_APPLY`, `GRANTED`; khóa `grant:{subscriptionId}:{bước}`; EVT-02-10 | Scope `api:{apiCode}:{planCode}`, tối đa 50 phạm vi mỗi đăng ký | BR-02-025 không có đường cấp tay | ERR-02-033, ERR-02-034 thử lại |
| 12 Cấp khóa | PH-01 | `CREDENTIAL_CHECK` hỏi định danh máy; thiếu thì `AWAITING_CREDENTIAL`, việc cho OR, tiếp tục khi nhận sự kiện PH-01 | Client OAuth, chứng thư mTLS hoặc khóa `API_KEY` (PH-01 cấp, PH-03 giữ băm) | Khóa không cấp ở PH-02 | Không phải lỗi, là trạng thái chờ |
| 13 Đồng bộ quốc gia | PH-02, PH-14 | API-02-069 `national-sync/runs`, EVT-02-14 | Bản ghi danh mục lên nền tảng quốc gia | Sau `PUBLISHED` | Lùi dần, cảnh báo sau 7 ngày |

## 4. Nhất quán, bù trừ và thời gian

**Mô hình.** Hai saga điều phối bền ở PH-02, không dùng giao dịch phân tán: `publish_job` cho công bố và `grant_job` cho cấp phạm vi. Cả hai tạo trong cùng giao dịch với quyết định duyệt. Tính nhất quán dựa trên trạng thái bền, bước lũy đẳng và nguyên tắc `PublishCoordinator`.

**Nguyên tắc chính.** Kích hoạt (công bố phiên bản, tiếp tục, công bố gói, cấp phạm vi) chờ gateway xác nhận rồi mới ghi `PUBLISHED` hoặc `GRANTED`, nên trạng thái "gọi được" trong CSDL không nói dối. Hạn chế (tạm ngừng, ngừng dùng, thu hồi, hạ mức hiển thị) ghi ngay rồi xác nhận sau, nên chặn có hiệu lực ngay cả khi cổng chậm.

**Cấu hình tới cổng.** `ConfigEpoch` tăng `sourceVersion` ở câu lệnh cuối của mỗi giao dịch đổi dữ liệu gateway cần. PH-03 gọi `changesSince(sourceVersion)` sau khi nhận sự kiện và định kỳ 5 phút bù sự kiện mất. Phản hồi có `ETag` là `sourceVersion`, `304` khi chưa đổi, `gap = true` nếu hỏi quá cũ quá 30 ngày. Hỏi thông qua định danh SPIFFE của bên gọi (SEC-15).

**Lũy đẳng và outbox.** `requestApply` lũy đẳng theo `(env, sourceVersion)`; mỗi bước cấp phạm vi theo `grant:{subscriptionId}:{bước}`. Sự kiện EVT-02-* qua outbox, bên nhận khử trùng theo `ce_id` ở `inbox_event`.

**Bù trừ theo điểm hỏng** (SDD PH-02 §8.4):

| Điểm hỏng | Trạng thái để lại | Hồi phục |
|---|---|---|
| Cổng không xác nhận trong 30 giây | Phiên bản `PENDING`, `publish_job FAILED_RETRY` | Thử lại 5 lần, hết lần thì cảnh báo TO và nút "Thử lại công bố" |
| `worker` chết giữa `requestApply` và xác nhận | `publish_job REQUESTED`, thuê hết hạn | Bản sao khác nhận, không đẩy hai lần |
| Xung đột context-path sau duyệt | Phiên bản giữ `PENDING` | ERR-02-019, TA đổi đường dẫn rồi thử lại |
| PH-12 hỏng khi cấp quyền | `grant_job` thử lại, sau 5 lần `FAILED` | Phần đã gắn giữ nguyên và đánh `cleanup_mark`. TO "Cấp lại" hoặc "Hủy cấp", `GrantJanitor` dọn. Gọi vẫn bị từ chối 403 vì PH-12 đứng trước PH-03 |
| Thu hồi: gateway đã gỡ, PH-12 chưa gỡ phạm vi | Đăng ký `REVOKED` | Gỡ lặp tới khi xong, lượt gọi đã chặn ở gateway |
| `dh-connect` ngừng | Cấu hình gateway không đổi | API đang chạy tiếp tục ≥ 24 giờ, `DriftReconciler` đối soát khi bật lại (API-02-084) |
| HTTT khai thác bị tạm ngừng hoặc thu hồi ở PH-01 | Đăng ký `ACTIVE` sang `SUSPENDED` hoặc `REVOKED` | Xử lý EVT-01-03 qua `inbox_event`, tăng `sourceVersion` để gỡ consumer |
| Kafka ngừng | Sự kiện nằm ở `outbox_event` | Phát bù, cảnh báo khi cũ hơn 5 phút |

**Đối soát.** Mỗi 5 phút `DriftReconciler` so route, upstream, consumer với dữ liệu công bố. Route thừa không tự gỡ mà cảnh báo SO (EVT-02-15). Ảnh chụp lỗi quay lui bằng API-03-061 `:rollback`.

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Tenant lấy từ token người dùng, mọi bảng `ph02_catalog` có RLS theo `tenant_id`. Mỗi ảnh chụp ở bucket có mảnh theo `{tenant}-{gate}`; khóa Valkey có tiền tố tenant. PH-15 chuyển tiếp token của chính người dùng sang PH-02, PH-02 tự kiểm quyền và ghi kiểm toán theo người thật.
- **Cách ly.** Đối tượng của tenant khác trả `404` cùng thân (BR-02-033, SEC-87). Backend chỉ trỏ tới kết nối PH-05 hoặc luồng PH-04 cùng tenant, không trỏ vào địa chỉ nội bộ control plane (BR-02-023).
- **Toàn vẹn cấu hình.** Ảnh chụp ký ECDSA bằng khóa OpenBao không xuất được, `dh-sync` kiểm chữ ký trước khi nạp, bộ luật WAF nằm trong ảnh nên người dùng không đưa luật vào runtime (BR-03-017). Lược đồ kiểm yêu cầu sinh từ đặc tả (SEC-43).
- **Bí mật.** Khóa API chỉ giữ băm, bí mật client ở OpenBao qua PH-01, `SecretFieldGuard` của PH-03 từ chối thân `ConsumerUpsert` chứa bí mật (ERR-03-003).
- **Nhóm dữ liệu D02-06.** Đặc tả và cấu hình công bố là nội bộ nền tảng; mức phân loại của API quyết định kiểu xác thực tối thiểu và mức hiển thị.
- **Kiểm toán.** Mọi chuyển trạng thái cần lý do và ghi giá trị trước sau (BR-02-028); EVT-02-* và EVT-03-* tới PH-13.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L03 @FR-02-036 @FR-02-048 @BR-02-025
Tính năng: Công bố API và đăng ký sử dụng

  Kịch bản: Đường chính, từ công bố tới gọi được
    Biết HTTT `ho-tich` của Sở Tư pháp T68 ACTIVE, có backend và gói `chuan` đã khai
    Khi chủ dịch vụ gửi duyệt phiên bản 1.0.0 và người duyệt khác người gửi duyệt
    Thì APISIX nạp ảnh chụp mới, xác nhận qua API-02-082 và phiên bản sang PUBLISHED, EVT-02-05 được phát
    Khi HTTT `bo-ngoai` ACTIVE gửi đăng ký sử dụng gói `chuan` kèm mục đích và khối lượng
    Và đăng ký được duyệt
    Thì scope `api:tra-cuu-ho-tich:chuan` gắn ở PH-12, consumer vào nhóm của gói, grantStatus GRANTED trong 30 giây
    Và lượt gọi tiếp theo qua cổng nhận 200

  @BR-02-024
  Kịch bản: Gửi duyệt khi thiếu backend
    Biết phiên bản 1.0.0 chưa có backend ACTIVE
    Khi chủ dịch vụ gọi API-02-042 gửi duyệt
    Thì hệ thống từ chối, phiên bản vẫn DRAFT và nêu mục thiếu

  @BR-02-041
  Kịch bản: Đăng ký vượt trần phạm vi đã duyệt ở PH-01
    Biết trần phạm vi của HTTT `bo-ngoai` chỉ gồm loại dữ liệu "hộ tịch"
    Khi HTTT gửi đăng ký sử dụng API thuộc loại dữ liệu "lý lịch tư pháp"
    Thì đăng ký bị chặn vào đường "Đề nghị mở rộng phạm vi" của PH-01 (API-01-060)
    Và không có scope hay consumer nào được tạo

  @FR-02-036 @NFR-02-008
  Kịch bản: Hỏng giữa chừng, gateway không xác nhận khi công bố
    Biết người duyệt đã duyệt phiên bản 1.0.0 và APISIX không phản hồi trong 30 giây
    Khi PublishJobWorker thử lại 5 lần mà vẫn không có xác nhận
    Thì phiên bản vẫn PENDING, không có route nào của phiên bản này hoạt động và TO nhận cảnh báo
    Và khi cổng phục hồi, nút "Thử lại công bố" đưa phiên bản sang PUBLISHED mà không đẩy trùng cấu hình

  @FR-02-048
  Kịch bản: Hỏng giữa chừng, PH-12 ngừng khi cấp phạm vi rồi hủy cấp
    Biết đăng ký đã ACTIVE và bước SCOPE_ATTACH ở PH-12 thất bại 5 lần
    Khi grant_job chuyển FAILED
    Thì phần đã gắn giữ nguyên và đánh cleanup_mark, HTTT gọi API nhận 403
    Và khi TO chọn "Hủy cấp", GrantJanitor gỡ phần đã gắn và đăng ký không còn quyền gọi

  @FR-02-048
  Kịch bản: Chưa có định danh máy thì chờ, không lỗi
    Biết HTTT khai thác ACTIVE nhưng chưa có client ở PH-01
    Khi đăng ký được duyệt
    Thì grantStatus là AWAITING_CREDENTIAL, đầu mối nhận việc xin cấp định danh
    Và khi PH-01 phát sự kiện cấp định danh máy thì grant_job tự chạy tiếp tới GRANTED

  @BR-02-033 @SEC-87
  Kịch bản: Cách ly tenant, API của tenant khác không thấy và không gọi được
    Biết API `tra-cuu-ho-tich` PUBLISHED ở T68 và HTTT `so-y-te` ở T91 có client hợp lệ
    Khi `so-y-te` gọi đường dẫn của API đó, và tra cứu mã API qua danh mục của T91
    Thì lượt gọi dừng ở APISIX vì tenant của token (T91) không khớp tenant của route, danh mục trả 404 cùng thân với "không tồn tại"
    Và không đăng ký nào của T68 hiện trong danh sách của T91

  @BR-02-036 @FR-01-032
  Kịch bản: HTTT khai thác bị tạm ngừng thì đăng ký bị chặn
    Biết đăng ký của HTTT `bo-ngoai` ACTIVE và Cán bộ ATTT tạm ngừng khẩn HTTT đó
    Khi PH-02 nhận EVT-01-03
    Thì đăng ký sang SUSPENDED với lý do SYSTEM_SUSPENDED và consumer bị gỡ khỏi nhóm của gói
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| PH-03 → PH-02 | `ph02/openapi-catalog.yaml` API-02-080 (ndjson, `ETag`), API-02-082 | Pact (can-i-deploy), Spectral, oasdiff | PH-02 (nhà cung cấp), PH-03 |
| PH-15 → PH-02 | `ph02/openapi-catalog.yaml` API-02-058, API-02-081; `ph15/openapi-portal.yaml` API-15-087 | Pact | PH-02 |
| PH-02 → PH-12 | `ph12/openapi-iam.yaml` API-12-068 (thay tập scope) | Pact | PH-12 |
| PH-02 → PH-01 | `ph01/openapi-onboarding.yaml` API-01-063, 064 (bản sao đọc); `ph01/asyncapi-onboarding.yaml` EVT-01-03, 11 | Apicurio BACKWARD, Pact | PH-01 |
| PH-04 → PH-02 | API-02-017 `PUT /internal/flow-apis/{flowCode}`, EVT-04-04, 07 | Pact | PH-02 |
| PH-02, PH-15, PH-13 → sự kiện | `ph02/asyncapi-catalog.yaml` EVT-02-01…16; `ph03/asyncapi-gateway.yaml` EVT-03-01, 03, 07, 12 | Apicurio BACKWARD | PH-02, PH-03 |
| PH-03 → APISIX | Ảnh chụp cấu hình (`manifest.json`, `manifest.sig`) | Kiểm lược đồ ảnh chụp, test nạp nguyên tử | PH-03 |

Kiểm thử miền: TC-02-039 (gửi duyệt, duyệt, công bố), TC-02-041 (gateway không nhận cấu hình) trong [D05-02-PH02](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH02-test-case.md). Giả lập APISIX và PH-12 bằng WireMock; Testcontainers cho PostgreSQL và Kafka.

## 8. Nguồn và trang liên quan

- [FRS PH-02](../../datahub-docs/02-yeu-cau/frs/D02-03-PH02-frs-danh-muc-dich-vu.md): FR-02-010…036, FR-02-046…048, FR-02-059, FR-02-060
- [SDD PH-02](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH02-sdd-danh-muc-dich-vu.md): §4.9, §4.10, §5.1, §5.3, §8.4
- [SDD PH-03](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH03-sdd-cong-api.md): ảnh chụp cấu hình, `dh-sync`, đường bền và đường nhanh
- [SDD PH-15](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH15-sdd-cong-nha-phat-trien.md): §4.12 ủy thác đăng ký
- Trang bc: [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-15](../01-mien/bc/PH15-cong-nha-phat-trien.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md)
- Luồng liên quan: [L02](L02-ket-nap-httt.md) (điều kiện đầu vào), [L04](L04-tra-cuu-dong-bo-qua-cong.md) (gọi API sau khi cấp quyền)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. FRS PH-03 (bảng sự kiện) ghi PH-01 gọi API-03-013…015 để tạo consumer, trong khi SDD PH-02 §4.9 bước `GATEWAY_APPLY` thêm consumer vào nhóm của gói bằng cách tăng `sourceVersion` qua PH-02. Cần hiểu hai thao tác khác nhau: PH-01 tạo consumer từ định danh máy (L02), PH-02 gắn consumer vào gói khi đăng ký.
2. SDD PH-02 mô tả PH-03 lấy dữ liệu qua giao diện Java `PublishedConfigApi` (API-02-080 là ndjson); SDD PH-03 mô tả ảnh chụp ký ở bucket Garage rồi `dh-sync` nạp. Hai mô tả bổ sung nhau (PH-03 dựng ảnh chụp từ dữ liệu PH-02), không mâu thuẫn, nhưng sơ đồ PH-02 §5.1 vẽ gọn bước này.
