---
trang: luong/L02
ten: Kết nạp hệ thống thông tin (HTTT)
phan_he: PH-01, PH-12, PH-03, PH-02, PH-10, PH-05, PH-04, PH-13, PH-18, PH-11
nguon: D02-06 §6.7, D03-01 SAD §7.3, D02-03-PH01 FR-01-003…024 (§4.3 §4.4), D03-02-PH01 §4.6 §4.7 §2.3, D03-02-PH10 §PartySyncConsumer
cap_nhat: 2026-12-01
---

# L02 · Kết nạp hệ thống thông tin (HTTT)

> Trang điều hướng. Nguồn sự thật: [FRS PH-01](../../datahub-docs/02-yeu-cau/frs/D02-03-PH01-frs-ket-nap-httt.md), [SDD PH-01](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH01-sdd-ket-nap-httt.md), [D02-06 §6.7](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Cán bộ đầu mối của một đơn vị (ROLE-ORG_REQUESTER) lập hồ sơ kết nạp HTTT và nộp. Luồng kết thúc khi HTTT `ACTIVE` ở môi trường thật và đầu mối kỹ thuật đã nhận thông tin xác thực đúng một lần.

**Kết quả mong đợi.** HTTT có hồ sơ được thẩm định, trần phạm vi khai thác, client ở Keycloak, consumer ở APISIX, bí mật ở OpenBao, và mọi phân hệ khác biết trạng thái HTTT qua EVT-01-03. Chưa có quyền dữ liệu nào: scope dữ liệu chỉ gắn khi đăng ký sử dụng ở PH-02 được duyệt ([L03](L03-cong-bo-va-dang-ky-api.md)).

**Tác nhân.** ROLE-ORG_REQUESTER (lập, nộp), ROLE-DATA_OWNER và các vai thẩm định, ROLE-INTEGRATION_ENGINEER (đầu mối kỹ thuật, kiểm thử SANDBOX), ROLE-TENANT_ADMIN (TA, phê duyệt, `PERM-01-approve`, kích hoạt), ROLE-SECURITY_OFFICER (thao tác khẩn).

**Bounded context tham gia.** Chủ saga: [PH-01 Kết nạp HTTT](../01-mien/bc/PH01-ket-nap-httt.md). Bên thực hiện: [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (client Keycloak), [PH-03](../01-mien/bc/PH03-cong-api.md) (consumer APISIX, cùng DU `dh-connect` nên gọi trong tiến trình qua `ConsumerGatewayApi`), OpenBao (bí mật, PKI), [PH-18](../01-mien/bc/PH18-van-hanh.md) (thư, việc, tham số `onboarding.*`). Bên nhận trạng thái: [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md), [PH-10](../01-mien/bc/PH10-su-kien.md), [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md), [PH-04](../01-mien/bc/PH04-tich-hop.md), [PH-15](../01-mien/bc/PH15-cong-nha-phat-trien.md), [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md). Kiểm toán: [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md). PH-11 không tham gia ở MVP (xem mục 8).

**NFR then chốt.** Cấp định danh SANDBOX không quá 5 phút p95 (NFR-01-004, FR-01-020); tạm ngừng hiệu lực ở cổng không quá 60 giây (BR-01-023); bí mật chỉ hiện ở OpenBao và gói bàn giao mở một lần (BR-01-007, FR-01-022).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  actor OR as Cán bộ đầu mối
  actor TA as Quản trị tỉnh
  actor KT as Đầu mối kỹ thuật
  participant P1 as PH-01 dh-connect
  participant P12 as PH-12 Keycloak
  participant BAO as OpenBao
  participant P3 as PH-03 APISIX
  participant K as Kafka
  participant NH as PH-02 PH-10 PH-05 PH-13
  OR->>P1: API-01-004 tạo nháp, API-01-023 nộp
  P1->>K: EVT-01-01 system.submitted
  TA->>P1: API-01-024 thẩm định, API-01-032 phê duyệt
  P1->>P1: Tạo trần phạm vi, APPROVED, saga PROVISIONING
  P1->>K: EVT-01-02 review.decided, EVT-01-03 state-changed
  P1->>P12: CLIENT tạo client SANDBOX, Idempotency-Key sagaId
  P12->>BAO: Ghi bí mật kv/dh/T68/clients
  P12-->>P1: clientId, secretRef
  P1->>P3: CONSUMER tạo consumer, hạn mức sandbox
  P1->>P1: FINALIZE định danh ACTIVE, SANDBOX_READY
  P1->>K: EVT-01-05 credential.issued
  P1->>BAO: HANDOVER bọc bí mật, API-01-039
  P1-->>KT: Thư chỉ có liên kết một lần
  KT->>P1: API-01-040 mở liên kết, đăng nhập hai yếu tố
  P1-->>KT: Bí mật hiện một lần, EVT-01-09
  TA->>P1: API-01-044 kích hoạt PRODUCTION
  P1->>K: EVT-01-03 ACTIVE
  K-->>NH: Bản sao HTTT, ACL, kiểm toán
```

Một saga lưu bền ở PH-01 điều phối hai hệ ngoài (PH-12, PH-03) và OpenBao, mỗi bước có bù trừ. Duyệt người do PH-01 tự điều phối bằng máy trạng thái; hai môi trường (SANDBOX rồi PRODUCTION) chạy cùng saga với tham số khác.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 Lập hồ sơ | PH-01 | API-01-004 `POST /systems`, API-01-010, API-01-012, API-01-015, API-01-007 | Hồ sơ nháp, năng lực kỹ thuật, nhu cầu khai thác có căn cứ pháp lý, đầu mối, tài liệu | BR-01-018 mã bất biến, không dùng lại; BR-01-013 có đầu mối kỹ thuật | ERR-01-002 mã trùng |
| 2 Kiểm tra, nộp | PH-01 | API-01-022 `:validate`, API-01-023 `:submit`, EVT-01-01 | Hồ sơ `DRAFT` sang `SUBMITTED` | BR-01-001 căn cứ pháp lý; BR-01-004 bí mật nhà nước bị từ chối tuyệt đối | Thiếu mục thì không nộp được |
| 3 Thẩm định | PH-01, PH-14 | API-01-028 phân công, API-01-024 kỹ thuật, API-01-025 pháp lý và ATTT, API-01-026 tác động hạn mức quốc gia | Kết luận từng mục nhu cầu `APPROVED`, `NARROWED`, `REJECTED` | BR-01-002 người thực hiện thẩm định pháp lý; BR-01-016 | API-01-031 trả bổ sung về `DRAFT`; ERR-01-019 thu hẹp phải có phạm vi |
| 4 Phê duyệt | PH-01 | API-01-032 `:approve` hoặc API-01-033 `:reject`, EVT-01-02, EVT-01-03, EVT-01-11 | Trần phạm vi (EN-01-04), `provisionStage = PROVISIONING` | BR-01-003 trần bằng đúng phạm vi duyệt; BR-01-017 bốn mắt; hai yếu tố trong 5 phút | ERR-01-017 người tham gia tự duyệt; ERR-01-020 chưa đủ kết luận; ERR-01-033 từ chối thiếu lý do; ERR-01-035 hết hạn xác thực lại |
| 5 CLIENT | PH-12 | `Ph12Port.createClient` (API-12-058), `Idempotency-Key = sagaId:CLIENT` | Client `T68-{systemCode}-sbx`, scope môi trường thử, không scope dữ liệu | BR-01-003, BR-01-019 phương thức xác thực theo mức phân loại | ERR-01-021 PH-12 không khả dụng thì thử lại; ERR-01-022 client trùng thì dừng `PROVISION_FAILED` |
| 6 CONSUMER | PH-03 | `ConsumerGatewayApi.createConsumer` (API-03-013), `sagaId:CONSUMER` | Consumer gắn client, hạn mức `sandbox.quotaPerDay`, IP cho phép | BR-01-034 SANDBOX chỉ dữ liệu giả | Lỗi tạm thì thử lại; bù: API-03-015 gỡ consumer |
| 7 FINALIZE | PH-01 | Giao dịch cục bộ, outbox EVT-01-05 | Định danh `ACTIVE`, `SANDBOX_READY` hoặc `AWAITING_KEY` | BR-01-007 chỉ lưu `secret_ref`, băm | Khóa duy nhất `(system_code, environment, saga_id)` |
| 8 Khóa công khai, CSR | PH-01, PH-12, OpenBao | API-01-037 đăng ký khóa, API-01-038 ký CSR, API-12-064, API-12-065 | JWKS hoặc chứng thư mTLS | BR-01-019 Hạn chế trở lên cần mTLS | ERR-01-023 kho bí mật không khả dụng |
| 9 HANDOVER | PH-01, OpenBao | API-01-039 tạo liên kết, API-01-040 mở | Bí mật bọc phản hồi, `link_hash`, hạn 24 giờ | BR-01-005 không gửi bí mật qua thư; BR-01-006 mở đúng một lần | ERR-01-024 liên kết hết hạn hoặc đã dùng (410); ERR-01-025 sai người mở (403); ERR-01-026 khóa sau nhiều lần sai (429) |
| 10 Kiểm thử SANDBOX | PH-01, PH-13 | API-01-042 `sandbox-tests` (FR-01-023) | Kết quả gọi thử, lần dùng cuối từ PH-13 | BR-01-008 phải đạt trước PRODUCTION | ERR-01-031 chưa đạt |
| 11 Kích hoạt PRODUCTION | PH-01, PH-12, PH-03 | API-01-044 `:activate`, saga lặp với `completeWith = ACTIVATE`, EVT-01-03, EVT-01-05 | Client `T68-{systemCode}`, consumer PRODUCTION, scope dữ liệu rỗng | BR-01-017 người nộp không kích hoạt; hạn mức đã thẩm định | ERR-01-017, ERR-01-032 thiếu điều kiện, ERR-01-021; trả 202 kèm `progressUrl` API-01-036 nếu quá 10 giây |
| 12 Nhận trạng thái | PH-02, PH-10, PH-05, PH-04, PH-15, PH-16 | EVT-01-03, EVT-01-04; đối chiếu API-01-063, API-01-064 (`onboarding:internal-read`) | Bản sao đọc HTTT | Đọc qua API hoặc bản sao cập nhật bằng sự kiện, không đọc chéo CSDL | Ảnh chụp hằng giờ phát hiện lệch |

Mô tả đầy đủ saga ở SDD PH-01 §4.6 (bảng năm bước `RECORD`, `CLIENT`, `CONSUMER`, `FINALIZE`, `HANDOVER`).

## 4. Nhất quán, bù trừ và thời gian

**Mô hình.** Saga điều phối lưu bền ở PH-01 (`provisioning_saga`, `saga_step`), không dùng Flowable vì không có bước người duyệt xen giữa saga (D03-01 §7.3). Bộ chạy `SagaRunner` quét 2 giây một lần với `FOR UPDATE SKIP LOCKED`, nên hai bản sao `dh-connect` chạy cùng không giẫm chân nhau. Mỗi `(systemCode, environment)` tối đa một saga đang chạy.

**Lũy đẳng.** Mọi lệnh sang PH-12, PH-03 mang `Idempotency-Key = sagaId:{bước}`. Bước `RUNNING` quá 60 giây coi như chưa rõ kết quả và gọi lại cùng khóa. Callback bất đồng bộ API-01-087 (scope `onboarding:provision-callback`) lũy đẳng theo `(sagaId, step)`, bước chờ `ACCEPTED` tối đa 5 phút (giả định của SDD).

**Outbox.** Mọi chuyển trạng thái ghi lịch sử, kiểm toán và sự kiện outbox trong cùng giao dịch (SAD §7.3). Bên nhận khử trùng theo `ce_id`.

**Bù trừ theo điểm hỏng.**

| Điểm hỏng | Bù trừ | Hệ quả |
|---|---|---|
| Sau CLIENT, CONSUMER lỗi | Không gọi bù cho bước chưa tạo gì. Đã tạo client thì `disableClients(DELETE)` rồi `destroyVersions` bí mật | HTTT giữ `APPROVED`, `PROVISIONING` |
| Sau CONSUMER, FINALIZE lỗi | Gỡ consumer ở PH-03, rồi bù tiếp CLIENT | Không để định danh nửa vời ở PH-12 hay PH-03 |
| PH-12 không khả dụng | Thử lại 1, 2, 4, 8, 15 phút rồi mỗi 15 phút tới 24 giờ | ERR-01-021, màn hình "Đang chờ dịch vụ định danh" |
| Client trùng | Dừng ngay, không thử lại | `PROVISION_FAILED`, ERR-01-022, cảnh báo TA |
| Quá 24 giờ | `FAILED`, cảnh báo mức cao tới TA và PO ở PH-13 | TA sửa nguyên nhân rồi API-01-035 `credentials:provision`; saga đã `FAILED` thì tạo saga mới với `sagaId` mới |
| Chết giữa chừng | Chạy lại bước cùng khóa | PH-12, PH-03 trả kết quả cũ, không tạo trùng |
| Gửi thư bàn giao lỗi | HANDOVER chạy sau `SUCCEEDED`, không nằm trong chuỗi bù | Bàn giao `CANCELLED`, TA tạo lại bằng API-01-041 |

**Thời gian.** Liên kết bàn giao hết hạn sau 24 giờ theo BR-01-006 (tham số `handover.ttlHours`); gói bàn giao hạn 72 giờ theo D02-06 §6.7 (xem điểm lệch). Định danh hết hạn tối đa 12 tháng (BR-01-020). Rà soát quyền mọi HTTT `ACTIVE` ít nhất mỗi 6 tháng (BR-01-014).

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Tenant lấy từ token, không có tham số tenant ở API. Mọi bảng `ph01_onboarding` có RLS theo `tenant_id`. Client Keycloak ở realm của tenant, khóa OpenBao theo tiền tố `kv/dh/{tenant}/clients/*`. Callback API-01-087 kiểm tenant của token (SEC-80).
- **Kiểm cách ly.** Bước CLIENT và CONSUMER mang tenant của saga. Hồ sơ của tenant khác không tra được (cùng thân phản hồi như "không có"). Mã HTTT duy nhất trong tenant, không chung giữa tenant (BR-01-018).
- **Bí mật.** Chính sách OpenBao đặt `min_wrapping_ttl` nên mọi lần đọc đều bị bọc, PH-01 chỉ nhận mã bọc. Liên kết là mã ngẫu nhiên 256 bit, chỉ lưu `link_hash`. Mở bàn giao cần đăng nhập lại hai yếu tố và đúng người nhận (ERR-01-035, ERR-01-025). Sau lần mở, bản sao bị hủy (D02-06 §6.7, FR-01-022). Log che theo mẫu, ArchUnit cấm log đối tượng `Secret`.
- **Nhóm dữ liệu D02-06 §6.7.** Hồ sơ, đầu mối: CN1 (che một phần trong log, RLS theo tổ chức). Tài liệu đính kèm: CN1 (quét mã độc, SSE-C). Ý kiến thẩm định: nội bộ nền tảng. Gói bàn giao: bí mật (BM).
- **Căn cứ xử lý.** Đầu mối là dữ liệu cá nhân của cán bộ, căn cứ là thực hiện nhiệm vụ, ghi sổ xử lý PH-09.
- **Kiểm toán.** Người quyết định, tóm tắt trần phạm vi, từng bước saga ghi vào bảng riêng của PH-01 (giữ vĩnh viễn) và chuyển sang PH-13 (WORM). EVT-01-03, EVT-01-15 tới PH-13.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L02 @FR-01-018 @FR-01-020 @BR-01-003
Tính năng: Kết nạp HTTT thành viên

  Kịch bản: Đường chính, từ hồ sơ tới ACTIVE
    Biết đơn vị Sở Y tế thuộc tenant T68 có đầu mối kỹ thuật hoạt động
    Khi đầu mối lập hồ sơ HTTT `his-t68` rồi nộp bằng API-01-023
    Và TA phê duyệt bằng API-01-032 sau khi các bước thẩm định đóng
    Thì HTTT sang APPROVED, trần phạm vi bằng đúng phạm vi duyệt và EVT-01-03 được phát
    Và saga tạo client `T68-his-t68-sbx` ở PH-12, consumer ở PH-03, định danh SANDBOX_READY trong 5 phút
    Và đầu mối kỹ thuật mở liên kết một lần, đăng nhập hai yếu tố, nhận bí mật
    Và sau kiểm thử SANDBOX đạt, TA khác người nộp kích hoạt PRODUCTION, HTTT sang ACTIVE với scope dữ liệu rỗng

  @BR-01-017
  Kịch bản: Bốn mắt, người đã thẩm định không được phê duyệt
    Biết người dùng U1 đã ghi kết luận thẩm định pháp lý cho hồ sơ `his-t68`
    Khi U1 gọi API-01-032 phê duyệt cùng hồ sơ
    Thì hệ thống trả 403 ERR-01-017 và hồ sơ vẫn SUBMITTED

  @BR-01-005 @BR-01-006
  Kịch bản: Liên kết bàn giao chỉ mở được một lần và đúng người
    Biết bàn giao ở trạng thái PENDING cho đầu mối kỹ thuật A
    Khi người dùng B đăng nhập hợp lệ nhưng không phải A mở liên kết
    Thì hệ thống trả 403 ERR-01-025, tăng số lần sai và phát EVT-01-10
    Khi A mở liên kết lần đầu rồi mở lần hai
    Thì lần đầu nhận bí mật, lần hai nhận 410 ERR-01-024 và không còn bản sao đọc lại được

  @FR-01-020 @BR-01-007
  Kịch bản: Hỏng giữa chừng, CONSUMER lỗi thì bù trừ CLIENT
    Biết PH-03 từ chối tạo consumer sau khi PH-12 đã tạo client SANDBOX
    Khi saga chạy bù trừ theo thứ tự ngược
    Thì client được vô hiệu ở PH-12 và phiên bản bí mật bị hủy ở OpenBao
    Và HTTT vẫn APPROVED với provisionStage PROVISIONING, saga lịch thử lại 1, 2, 4 phút
    Và khi PH-03 phục hồi, lần thử lại dùng cùng `sagaId` nên không có client thứ hai

  @FR-01-020
  Kịch bản: Client trùng làm saga dừng ngay
    Biết PH-12 đã có client mang mã của HTTT `his-t68`
    Khi bước CLIENT chạy
    Thì hệ thống ghi ERR-01-022, đặt PROVISION_FAILED và cảnh báo TA
    Và saga không tự thử lại cho tới khi TA xử lý rồi gọi API-01-035

  @BR-01-018 @SEC-80
  Kịch bản: Cách ly tenant, mã HTTT và client không chéo tenant
    Biết tenant T68 có HTTT `his-t68` ACTIVE và tenant T91 chưa có HTTT nào
    Khi đầu mối của T91 gọi `GET /systems/his-t68`
    Thì hệ thống trả 404, không phân biệt với HTTT không tồn tại
    Khi đầu mối của T91 lập hồ sơ cùng mã `his-t68`
    Thì hồ sơ được tạo độc lập ở T91 và client của nó nằm ở realm của T91, token của T68 không gọi được API của T91

  @BR-01-023 @FR-01-032
  Kịch bản: Thao tác khẩn có hiệu lực dưới 60 giây
    Biết HTTT `his-t68` ACTIVE và Cán bộ ATTT nghi lộ bí mật
    Khi Cán bộ ATTT gọi API-01-054 tạm ngừng khẩn
    Thì client bị chặn ở APISIX trong 60 giây, tiếp đó vô hiệu ở PH-12 và thu hồi token
    Và TA xác nhận bằng API-01-055 trong 24 giờ, quá hạn thì cảnh báo mức cao nhưng không tự hoàn tác
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| PH-01 → PH-12 | `ph12/openapi-iam.yaml` API-12-058, 060, 062, 064, 065, 066 | Pact (can-i-deploy), Spectral, oasdiff | PH-12 |
| PH-01 → PH-03 (trong tiến trình) | Giao diện Java `ConsumerGatewayApi` của `gateway.api`; REST dự phòng `ph03/openapi-gateway.yaml` API-03-013, 015, 017 | Spring Modulith test, ArchUnit | PH-03 |
| PH-12, PH-03 → PH-01 | `ph01/openapi-onboarding.yaml` API-01-087 (callback) | Pact | PH-01 |
| PH-01 → PH-18 | Thư, việc, tham số `onboarding.*` (`ph18/openapi-ops.yaml`) | Pact | PH-18 |
| PH-02, PH-10, PH-05, PH-04, PH-15 → PH-01 | `ph01/openapi-onboarding.yaml` API-01-063, 064; `ph01/asyncapi-onboarding.yaml` EVT-01-03, 04, 11 | Apicurio BACKWARD, Pact | PH-01 |
| PH-13 ↔ PH-01 | API-13-060 đề xuất tạm ngừng, API-01-089, EVT-01-03, EVT-01-15 | Pact, Apicurio | PH-13, PH-01 |
| Người dùng console → PH-01 | `ph01/openapi-onboarding.yaml` API-01-004…061 | Spectral, oasdiff | PH-01 |

Kiểm thử miền: TC-01-052 (saga thành công), TC-01-053 (PH-12, OpenBao ngừng, client trùng, thử lại), TC-01-054 (callback bất đồng bộ), TC-01-132 (khởi động lại giữa saga), TC-01-137 (trang bàn giao không làm rò bí mật) trong [D05-02-PH01](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH01-test-case.md). Giả lập PH-12, PH-03, OpenBao bằng WireMock, hạ tầng thật bằng Testcontainers.

## 8. Nguồn và trang liên quan

- [D02-06 §6.7](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md), [D03-01 §7.3](../../datahub-docs/03-thiet-ke/D03-01-sad.md)
- [FRS PH-01](../../datahub-docs/02-yeu-cau/frs/D02-03-PH01-frs-ket-nap-httt.md) FR-01-012…024; [SDD PH-01](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH01-sdd-ket-nap-httt.md) §2.3, §4.6, §4.7
- [SDD PH-10](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH10-sdd-su-kien.md) `PartySyncConsumer`; [SDD PH-12](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH12-sdd-dinh-danh-phan-quyen.md) `RealmProvisioner`
- Trang bc: [PH-01](../01-mien/bc/PH01-ket-nap-httt.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md)
- Luồng liên quan: [L01 Khởi tạo tenant](L01-khoi-tao-tenant.md) (tạo trước realm và hai TA), [L03 Công bố và đăng ký API](L03-cong-bo-va-dang-ky-api.md) (đăng ký sử dụng sau khi HTTT `ACTIVE`)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. D02-06 §6.7 vẽ ý kiến thẩm định "bốn mắt" ở bước 6.7.2 và SAD §7.3 nói trạng thái saga lưu ở Flowable nếu có bước người duyệt. FRS PH-01 mục 15 (Q01-14, chốt 27/11/2026) quyết định MVP không dùng quy trình `DUYET_KET_NAP_HTTT` của PH-11 (API-11-049, EVT-11-05, 06), PH-01 tự điều phối duyệt bằng máy trạng thái (ADR-058); tích hợp PH-11 là Đợt 2.
2. D02-06 §6.7 chặng 6.7-g, h ghi liên kết bàn giao hạn 72 giờ; BR-01-006 và FRS FR-01-022 ghi 24 giờ (tham số); SDD PH-01 §4.7 dùng mã bọc OpenBao sống tối đa 72 giờ làm trần.
3. FRS FR-01-018 ghi EVT-01-03 (APPROVED) là tín hiệu khởi động saga; SDD PH-01 §4.6 khởi động saga trực tiếp qua `SagaRepository` trong giao dịch phê duyệt và coi EVT-01-03 chỉ là thông báo cho bên nhận.
