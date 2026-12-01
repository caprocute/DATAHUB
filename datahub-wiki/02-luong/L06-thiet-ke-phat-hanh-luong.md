---
trang: luong/L06
ten: Thiết kế và phát hành luồng tích hợp
phan_he: PH-04, PH-05, PH-18, PH-13, PH-10, PH-02, PH-09, PH-12
nguon: D03-01 SAD §7.4.2, D03-02-PH04 §5.3 §5.4 §5.5 §8.4 §9, D02-03-PH04 FR-04-042…045, BR-04-003…022, D03-02-PH05 AdapterReferenceApi
cap_nhat: 2026-12-01
---

# L06 · Thiết kế và phát hành luồng tích hợp

> Trang điều hướng. Nguồn sự thật: [SAD §7.4.2](../../datahub-docs/03-thiet-ke/D03-01-sad.md), [FRS PH-04](../../datahub-docs/02-yeu-cau/frs/D02-03-PH04-frs-tich-hop.md), [SDD PH-04](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH04-sdd-tich-hop.md). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Kỹ sư tích hợp (ROLE-INTEGRATION_ENGINEER, IE) cần một luồng Camel mới hoặc phiên bản mới: chuyển đổi định dạng giữa hai HTTT, tích hợp hệ cũ, phát sự kiện. Luồng hiện thực nguyên tắc NT-06: giao diện không có kênh ra lệnh trực tiếp tới runtime, mọi thay đổi đi qua duyệt bốn mắt và kho Git cấu hình.

**Kết quả mong đợi.** Phiên bản luồng `APPROVED`, ghi vào Git có chữ ký, Argo CD đưa vào pod `dh-runtime`, `FlowLoader` nạp không khởi động lại pod, triển khai `SYNCED` khi chính runtime báo đúng phiên bản và băm nội dung qua nhịp tim. Release PROD p95 ≤ 3 phút (NFR-04-009).

**Tác nhân.** IE (thiết kế, chạy thử, gửi duyệt; `PERM-04-create`, `PERM-04-submit`). Người duyệt tích hợp (ROLE-INTEGRATION_APPROVER, IA; `PERM-04-publish`, `PERM-04-promote`). TA, TO.

**Bounded context.** Chủ luồng: [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md) (`dh-integration` control plane, `dh-runtime` data plane). [PH-05 Bộ điều hợp](../01-mien/bc/PH05-bo-dieu-hop.md) (kết nối, catalog Kamelet, tham chiếu `{{conn:…}}`). [PH-18 Vận hành](../01-mien/bc/PH18-van-hanh.md) (tham số `04.*`, khoảng đóng băng, DLQ). [PH-13 Giám sát](../01-mien/bc/PH13-giam-sat-kiem-toan.md) (kiểm toán, chỉ số). [PH-10](../01-mien/bc/PH10-su-kien.md) (topic mà luồng được publish hoặc subscribe). [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md) (tự đăng ký API sinh từ luồng REST). [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md) (phân loại, che ở runtime). PH-11 không tham gia luồng này, xem mục 8.

**NFR then chốt.** Lịch sử mọi lần phát hành nằm trong Git có chữ ký, quay lui bằng commit. Control plane ngừng không làm dừng luồng đang chạy. Gián đoạn HTTP khi thay phiên bản ≤ 200 ms.

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  actor IE as Kỹ sư tích hợp
  actor IA as Người duyệt tích hợp
  participant UI as dh-console trình thiết kế
  participant INT as dh-integration PH-04
  participant P5 as PH-05 kết nối
  participant PG as pg-core outbox
  participant GIT as Kho dh-flows-t68
  participant ARGO as Argo CD
  participant RT as dh-runtime FlowLoader
  IE->>UI: Thiết kế, API-04-011 tạo luồng, API-04-022 lưu nháp
  UI->>INT: API-04-030 kiểm tra hợp lệ, API-04-040 chạy thử sandbox
  INT->>P5: API-05-031 xác minh tham chiếu kết nối
  IE->>INT: API-04-050 gửi duyệt
  INT->>PG: PENDING_REVIEW, outbox EVT-04-03
  IA->>INT: API-04-052 duyệt, FourEyesGuard
  INT->>PG: APPROVED, outbox EVT-04-04
  IA->>INT: API-04-104 phát hành, Idempotency-Key
  INT->>PG: deployment PENDING, outbox EVT-04-06
  INT->>GIT: Ghi YAML, ký từng tệp, commit có chữ ký
  ARGO->>GIT: Đồng bộ nhánh môi trường
  ARGO->>RT: Áp ConfigMap luồng và ApisixRoute
  RT->>RT: Kiểm chữ ký, nạp song song, thay nhóm route cũ
  RT-)INT: Nhịp tim EVT-04-12 có version và contentHash
  INT->>PG: Triển khai SYNCED, outbox EVT-04-07
```

Sau bước duyệt `dh-integration` chỉ ghi Git. Việc đưa luồng vào pod do Argo CD và `FlowLoader` làm, và `dh-integration` biết kết quả qua nhịp tim của runtime, nên `SYNCED` không bao giờ nói dối.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| 1 Thiết kế | PH-04 | API-04-011 `POST /flows`, API-04-022 lưu nháp, API-04-027 nhập YAML | Phiên bản `DRAFT`, `flow.dh.yaml`, sơ đồ, ánh xạ JQ | BR-04-016 tối đa một phiên bản mở; BR-04-003 không bí mật, chỉ `{{conn:…}}`, `{{vault:…}}`; BR-04-006 quay vòng YAML không mất dữ liệu | ERR-04-016 đã có bản nháp; ERR-04-010 phát hiện bí mật |
| 2 Kiểm tra hợp lệ | PH-04, PH-05 | API-04-030 `:validate`, API-04-031 `validation:check`; `AdapterReferenceApi` (API-05-031) | Luật VR mức `SUBMIT` rồi `PUBLISH`; catalog đúng phiên bản runtime | BR-04-002 đủ chín chặng đối ngoại; BR-04-014 chỉ thành phần được phép; BR-04-020 catalog đúng phiên bản; BR-04-009 topic đã đăng ký ở PH-10 | ERR-04-012 thiếu chặng; ERR-04-011 thành phần cấm; ERR-04-013 kết nối không có hoặc chưa cấp; ERR-04-009 còn lỗi |
| 3 Chạy thử | PH-04 | API-04-040 `test-runs`, API-04-101 ca kiểm thử; sandbox: `MOCK`, `SANDBOX_LIVE` (đích `TEST`) | Lần chạy `PASSED` gắn đúng `definition_hash` | BR-04-004 cần một lần chạy không mô phỏng trên đúng băm và mọi ca đạt; BR-04-013 thân bản tin chỉ ở nhật ký chạy thử | ERR-04-019 sandbox bận; ERR-04-020 quá giờ; ERR-04-021 bản tin mẫu quá cỡ |
| 4 Gửi duyệt | PH-04 | API-04-050 `:submit`, EVT-04-03 | `PENDING_REVIEW`, `submitted_hash`, ghi chú | BR-04-016 phiên bản đã gửi là bất biến; BR-04-007 bản tin mẫu, bố cục, ghi chú không vào YAML triển khai | ERR-04-014 chưa chạy thử đạt; ERR-04-005 sai trạng thái; API-04-051 rút lại |
| 5 Duyệt bốn mắt | PH-04 | API-04-052 `:review` (`APPROVE` hoặc `REQUEST_CHANGES`), EVT-04-04, EVT-04-05 | Checklist, so sánh phiên bản, băm bằng `submitted_hash` | BR-04-005 người duyệt khác người tạo, người đóng góp, người gửi (`FourEyesGuard`, chốt ở máy chủ) | ERR-04-015 tự duyệt |
| 6 Phát hành | PH-04, PH-18 | API-04-104 `POST /flows/{flowCode}/deployments`, API-04-056 `:promote`, EVT-04-06 | `deployment PENDING`, hồ sơ runtime (`ProfileResolver`) | BR-04-012 chỉ `APPROVED`; BR-04-019 `SYNCED` và khỏe ở môi trường trước; BR-04-022 không lên PROD trong khoảng đóng băng (từ PH-18) | ERR-04-005, ERR-04-009, ERR-04-023, ERR-04-029, ERR-04-041 (423) |
| 7 Ghi Git | PH-04, Git | `GitConfigRepository.write` sau commit CSDL, ký Ed25519 `transit/dh-integration-git`, trailer `Dh-Deployment` | Thư mục `flows/{flow}/`, `route.camel.yaml`, `*.jq`, `flow.dh.yaml`; PROD: nhánh `release/{flow}-v{n}` rồi yêu cầu gộp, CI kho chạy lại VR `PUBLISH` và ca kiểm thử | BR-04-018 Git là nguồn sự thật | ERR-04-022 ghi Git lỗi sau 3 lần |
| 8 Áp vào cụm | Argo CD | ApplicationSet `dh-flows` mỗi tenant mỗi môi trường | `ConfigMap flow-{flow}` nhãn `dh.gov.vn/tenant`, `ApisixRoute` cho điểm vào HTTP | Argo CD không khởi động lại pod | Deployment `SYNCING` khi Argo CD báo `Progressing` |
| 9 Nạp | PH-04 runtime | `FlowLoader` kiểm chữ ký, nạp song song dưới `routeGroup` tạm, thay nhóm cũ (graceful 30 giây) | Phiên bản mới của route | ADR-063 cô lập lỗi theo luồng | Lỗi nạp: giữ bản cũ, `loadError` trong nhịp tim, deployment `FAILED` |
| 10 Xác nhận | PH-04 | EVT-04-12 nhịp tim 30 giây, `Reconciler`, EVT-04-07 `deployment.status-changed` | `version`, `contentHash` mỗi bản sao | `SYNCED` khi đủ bản sao báo đúng băm | `OUT_OF_SYNC` quá `04.runtime.sync-timeout-seconds`; `FAILED` quá `04.deploy.timeout-minutes` |
| 11 Vận hành sau phát hành | PH-04, PH-13, PH-18 | API-04-061 lệnh tạm dừng, tiếp tục, dừng khẩn; API-04-055 `:rollback`; DLQ `{tenant}.ops.dlq.v1` | Trạng thái mong muốn, lệnh khẩn qua topic điều khiển | BR-04-018 lệnh khẩn đối soát vào Git trong 5 phút; BR-04-008 DLQ về PH-18 | ERR-04-024 runtime chưa xác nhận; ERR-04-040 quay lui về phiên bản dùng thành phần nay bị cấm |

## 4. Nhất quán, bù trừ và thời gian

**Mô hình.** Không có saga theo nghĩa bù trừ phân tán. Trạng thái nằm ở một nơi (`ph04`), ghi cùng outbox trong một giao dịch, phần ngoài giao dịch (ghi Git) chạy sau commit có thử lại. Hệ quả: lỗi Git chỉ chuyển triển khai sang `FAILED`, không để phiên bản ở trạng thái mơ hồ. Mọi chuyển trạng thái dùng bảng tường minh và `UPDATE` có điều kiện trạng thái cũ nên hai yêu cầu đồng thời không cùng thắng.

**Lũy đẳng.** `Idempotency-Key` ở API-04-104. `Dh-Idempotency` và trailer commit giúp thử lại ghi Git không nhân đôi. Sự kiện qua outbox với Debezium.

**Thời gian.** Ghi Git thử 3 lần (2 giây, 8 giây, 30 giây). Từ `PENDING` sang `SYNCING` khi Argo CD báo `Progressing`. `SYNCED` khi đủ bản sao báo.

**Bù trừ theo điểm hỏng.**

| Điểm hỏng | Hệ quả | Cách xử lý |
|---|---|---|
| Ghi Git lỗi sau 3 lần | Deployment `FAILED` (ERR-04-022), phiên bản vẫn `APPROVED` | IA phát hành lại bằng API-04-104, không phải duyệt lại |
| CI nhánh `env/prod` thấy lỗi | Yêu cầu gộp không tự gộp | Sửa rồi tạo phiên bản mới, quay lại bước 1 |
| Phiên bản mới lỗi khi nạp (chữ ký, YAML) | `FlowLoader` giữ nhóm cũ, `loadError` trong nhịp tim | Deployment `FAILED`, luồng đang chạy không bị đụng. Quay lui bằng API-04-055 hoặc phát hành bản sửa |
| Thiếu bản sao báo (một số pod lỗi) | `OUT_OF_SYNC` | Đủ bản sao về sau thì về `SYNCED`; nhịp tim lệch Git thì `SYNCED` quay lại `OUT_OF_SYNC` |
| `dh-integration` ngừng | Luồng đang chạy vẫn chạy | Không thao tác được tới khi phục hồi; đối soát định kỳ khi bật lại |
| Lệnh khẩn chưa đủ xác nhận | Lệnh `PARTIAL` sau 30 giây | "Gửi lại lệnh" (API-04-108), `Reconciler` đối soát vào Git trong 5 phút |
| Quay lui bị chặn | ERR-04-040 | Chọn phiên bản khác hoặc phát hành bản sửa |
| Phiên bản khác lên PROD `SYNCED` | Phiên bản trước thành `SUPERSEDED` | Quay lui đưa phiên bản đó về `APPROVED` |

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Control plane lấy tenant từ token, mọi bảng `ph04` có RLS theo `tenant_id`. Kho Git riêng mỗi tenant `dh-flows-{tenant}` (tạo ở bước S10 của [L01](L01-khoi-tao-tenant.md)); mỗi tenant một Application mỗi môi trường. `TenantGuard` ở runtime đặt tenant một lần ở chặng `receive` từ nguồn tin cậy và bất biến (BR-04-010); lint VR-14 cấm `setHeader` tên `dh-tenant`.
- **Cách ly.** Mã route duy nhất trong namespace runtime, đường dẫn HTTP duy nhất trong tenant (BR-04-011). Tenant lớn có thể có namespace riêng `dh-rt-{tenant}` (ngưỡng 50 luồng). Luồng chỉ dùng kết nối cấp cho không gian làm việc (ERR-04-013) và topic đã cấp quyền (BR-04-009).
- **Toàn vẹn.** Chữ ký từng tệp bằng khóa `transit` không xuất được; `FlowLoader` kiểm chữ ký bằng khóa công khai trong ConfigMap `dh-runtime-trust` trước khi nạp. Không có kênh nạp định nghĩa vào runtime ngoài kho cấu hình, trừ sandbox chạy thử (BR-04-012).
- **Bí mật và dữ liệu.** Không bí mật trong luồng (BR-04-003, `SecretScanner`); log, vết, chỉ số, nhật ký chạy thử không chứa trường Hạn chế, Nhạy cảm (BR-04-013). Truy cập CSDL trực tiếp chỉ qua tài khoản đọc riêng theo luồng khai báo ở PH-05 (BR-04-015).
- **Nhóm dữ liệu.** Định nghĩa luồng và cấu hình là nội bộ nền tảng. Nhật ký chạy thử có thể chứa bản tin mẫu nên chỉ giữ ở nhật ký chạy thử.
- **Kiểm toán.** Mọi thay đổi trạng thái có lý do (tạm dừng, gỡ, quay lui) và ghi kiểm toán tới PH-13 (BR-04-017). Commit Git có tác giả `dh-integration[bot]` và `Dh-Published-By`.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L06 @FR-04-042 @BR-04-004 @BR-04-005 @BR-04-012
Tính năng: Thiết kế và phát hành luồng tích hợp

  Kịch bản: Đường chính, từ nháp tới SYNCED trên PROD
    Biết IE u.ie01 đã thiết kế luồng `ho-tich-khai-sinh` đủ chín chặng và chạy thử PASSED trên đúng băm
    Khi u.ie01 gửi duyệt rồi người duyệt u.ia01 khác người tạo duyệt APPROVE
    Và u.ia01 phát hành lên TEST, STAGING rồi PROD theo thứ tự
    Thì commit có chữ ký được ghi vào kho dh-flows-t68, Argo CD áp ConfigMap
    Và FlowLoader nạp bản mới song song, nhịp tim báo version và contentHash mới
    Và deployment PROD chuyển SYNCED trong 3 phút

  @BR-04-005
  Kịch bản: Bốn mắt, người đóng góp tự duyệt bị chặn
    Biết u.ie02 đã gộp xung đột vào phiên bản đang PENDING_REVIEW
    Khi u.ie02 gọi API-04-052 APPROVE
    Thì máy chủ trả ERR-04-015 và phiên bản vẫn PENDING_REVIEW

  @BR-04-004
  Kịch bản: Gửi duyệt khi chưa chạy thử đạt trên đúng băm
    Biết luồng đã chạy thử PASSED rồi IE sửa một bước ánh xạ nên băm định nghĩa đổi
    Khi IE gửi duyệt
    Thì hệ thống trả ERR-04-014 cho tới khi có lần chạy PASSED không mô phỏng trên băm mới

  @BR-04-019 @BR-04-022
  Kịch bản: Chặn nâng môi trường sai thứ tự và trong khoảng đóng băng
    Biết phiên bản chưa SYNCED và khỏe ở STAGING và PROD đang trong khoảng đóng băng của PH-18
    Khi IA phát hành thẳng lên PROD
    Thì hệ thống từ chối với ERR-04-023, và sau khi STAGING ổn định vẫn từ chối ERR-04-041 (423) cho tới hết khoảng đóng băng
    Và quay lui và tạm dừng khẩn vẫn được phép trong khoảng đóng băng

  @FR-04-042 @ERR-04-022
  Kịch bản: Hỏng giữa chừng, ghi Git lỗi rồi phát hành lại
    Biết phiên bản APPROVED và kho Git không nhận push 3 lần liên tiếp
    Khi ReleaseService thử lại hết 3 lần
    Thì deployment chuyển FAILED với ERR-04-022, phiên bản vẫn APPROVED và luồng đang chạy không bị đổi
    Và khi Git phục hồi IA phát hành lại bằng API-04-104 mà không phải duyệt lại và chỉ có một commit

  @FR-04-075 @BR-04-012
  Kịch bản: Hỏng giữa chừng, phiên bản mới không nạp được thì giữ bản cũ
    Biết PROD đang chạy phiên bản 7 và phiên bản 8 có chữ ký tệp bị sai
    Khi FlowLoader nhận ConfigMap phiên bản 8
    Thì nhóm route của phiên bản 7 tiếp tục nhận lưu lượng không gián đoạn, nhịp tim có loadError
    Và deployment của phiên bản 8 chuyển FAILED, không thể SYNCED
    Và IA quay lui hoặc phát hành bản sửa, lịch sử nằm trong Git

  @BR-04-010 @BR-04-011 @SEC-80
  Kịch bản: Cách ly tenant, luồng và kho cấu hình theo tenant
    Biết T68 và T91 đều có luồng `ho-tich-khai-sinh` với cùng đường dẫn tương đối
    Khi IE của T91 phát hành luồng của mình lên PROD
    Thì commit chỉ ghi vào kho dh-flows-t91, ConfigMap mang nhãn tenant T91 và ApisixRoute dùng tiền tố tenant T91
    Và lượt gọi của HTTT T68 không bao giờ tới luồng T91, TenantGuard từ chối bản tin có tenant lệch
    Và IE của T91 xem luồng của T68 qua API nhận 404

  @BR-04-018
  Kịch bản: Lệnh dừng khẩn được đối soát vào Git
    Biết luồng PROD gây lỗi dây chuyền và TO gửi lệnh dừng khẩn
    Khi chưa đủ bản sao xác nhận sau 30 giây
    Thì lệnh PARTIAL, TO gửi lại bằng API-04-108 và trong 5 phút Reconciler ghi trạng thái PAUSED vào Git
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| dh-console → PH-04 | `ph04/openapi-integration.yaml` API-04-011…113 | Spectral, oasdiff | PH-04 |
| PH-04 → PH-05 | `AdapterReferenceApi` (Java), bản REST `ph05/openapi-adapter.yaml` API-05-031 | Spring Modulith test, Pact cho hồ sơ tách DU | PH-05 |
| PH-04 runtime → PH-04 control | `ph04/openapi-integration-internal.yaml` (đăng ký, nhịp tim), EVT-04-12 | Pact | PH-04 |
| PH-04 → PH-02 | API-02-017 `PUT /internal/flow-apis/{flowCode}` | Pact | PH-02 |
| PH-04 → PH-18 | Tham số `04.*`, khoảng đóng băng, DLQ `{tenant}.ops.dlq.v1` | Pact, Apicurio | PH-18 |
| PH-04 → PH-09 | API-09-228, 229, 231 (che, phân loại ở runtime) | Pact | PH-09 |
| PH-04 → Git, Argo CD | Cấu trúc kho, `flow.dh.yaml` (SDD §5.1, §5.2), chữ ký tệp | Kiểm lược đồ YAML, kiểm thử `FlowLoader` bằng Testcontainers K3s | PH-04 |
| Sự kiện | `ph04/asyncapi-integration.yaml` EVT-04-03, 04, 06, 07 | Apicurio BACKWARD | PH-04 |

Kiểm thử miền: TC-04-082 đến TC-04-087 (gửi duyệt), TC-04-091 (tự duyệt), TC-04-096 đến TC-04-104 (phát hành, thứ tự, lỗi Git, quá hạn đồng bộ, đóng băng, lệch băm, quay lui), TC-04-193 và TC-04-196 (đầu cuối) trong [D05-02-PH04](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH04-test-case.md). Giả lập Git và Argo CD bằng Gitea và Argo CD thật trong K3s, hoặc WireMock cho lớp hẹp.

## 8. Nguồn và trang liên quan

- [SAD §7.4.2](../../datahub-docs/03-thiet-ke/D03-01-sad.md)
- [FRS PH-04](../../datahub-docs/02-yeu-cau/frs/D02-03-PH04-frs-tich-hop.md) FR-04-042, 044, 045, 075; BR-04-002…022
- [SDD PH-04](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH04-sdd-tich-hop.md): §5.3 từ Git tới pod, §5.4 `FlowLoader`, §5.5 phát hành, §8.4 điều kiện gửi duyệt, §9 máy trạng thái
- Trang bc: [PH-04](../01-mien/bc/PH04-tich-hop.md), [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md), [PH-18](../01-mien/bc/PH18-van-hanh.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-10](../01-mien/bc/PH10-su-kien.md)
- Luồng liên quan: [L01](L01-khoi-tao-tenant.md) (kho `dh-flows-{tenant}` và namespace `DEFAULT` tạo lúc khởi tạo), [L04](L04-tra-cuu-dong-bo-qua-cong.md) (luồng là backend của API), [L11](L11-xu-ly-ban-tin-loi.md) (DLQ)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. Ghi chú nhiệm vụ nêu PH-11 duyệt luồng, nhưng FRS và SDD PH-04 giao toàn bộ duyệt bốn mắt cho `ReviewService` của PH-04 (BR-04-005, API-04-052). PH-11 chỉ liên quan ở chiều ngược: luồng tác vụ dịch vụ của PH-11 (EVT-11-17, 18, 19) là một luồng PH-04 chạy ở runtime.
2. SAD §7.4.2 vẽ bước "Kiểm tra hợp lệ mức phát hành" sau bước phát hành; SDD PH-04 §5.5 đặt kiểm tra `PUBLISH` trong `ReleaseService.release` trước khi ghi `deployment PENDING`, và với PROD CI kho chạy lại lần nữa. Hai mô tả khớp nhau về ý.
3. SDD PH-04 §5.6 nói topic điều khiển EVT-04-11 không qua outbox (gửi trực tiếp, lệnh khẩn gửi trước ghi sau), khác nguyên tắc chung "mọi sự kiện qua outbox" ở SAD §7.3.
