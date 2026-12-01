---
trang: luong/L01
ten: Khởi tạo tenant tỉnh mới
phan_he: PH-20, PH-12, PH-13, PH-18, PH-10, PH-03, PH-04, PH-07, PH-06, PH-16, PH-19
nguon: D03-02-PH20 §4.4 §8.4, D02-03-PH20 FR-20-007…013 và bảng mười bảy bước, D03-01 SAD §7.3, D03-02-PH10 §TenantBootstrapper, D03-02-PH18 TenantDefaultSeeder, D03-02-PH12 RealmProvisioner
cap_nhat: 2026-12-01
---

# L01 · Khởi tạo tenant tỉnh mới

> Trang điều hướng. Nguồn sự thật: [FRS PH-20](../../datahub-docs/02-yeu-cau/frs/D02-03-PH20-frs-quan-tri-tenant.md), [SDD PH-20](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH20-sdd-quan-tri-tenant.md) và hợp đồng ở `datahub-docs/03-thiet-ke/api/ph20/`. Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Quản trị nền tảng (ROLE-PLATFORM_ADMIN, viết tắt PA) khai báo một tỉnh mới (mã dạng `T68`) rồi bấm "Khởi tạo". Tenant đặc biệt `PLATFORM`, `COMMON` và tỉnh thí điểm đầu tiên không đi qua luồng này mà do bản nạp nền `p_seed_platform` tạo (SDD PH-20 mục chuyển đổi dữ liệu).

**Kết quả mong đợi.** Tenant `ACTIVE`, mọi phân hệ lõi sẵn sàng phục vụ tỉnh, quản trị tỉnh nhận thư bàn giao và bắt đầu kết nạp HTTT ([L02](L02-ket-nap-httt.md)). Mục tiêu thời gian: không quá 1 giờ ở chế độ `SHARED` (NFR-20-001), thực tế thường 20 đến 40 phút (FR-20-008).

**Tác nhân.** PA khai báo, chạy, thử lại, bù trừ, kích hoạt (`PERM-20-provision`). ROLE-PLATFORM_OPERATOR theo dõi saga. Hệ thống chạy các bước dưới tài khoản nền trong `TenantContext` của `PLATFORM`. Phân hệ tham gia báo tiến độ bằng scope `tenant:provision-report`.

**Bounded context tham gia.** Chủ saga là [PH-20 Quản trị tenant](../01-mien/bc/PH20-quan-tri-tenant.md). Bên thực hiện: [PH-12 Định danh](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) (realm, client, vai trò, quản trị tỉnh đầu tiên), [PH-13 Giám sát](../01-mien/bc/PH13-giam-sat-kiem-toan.md) (chuỗi kiểm toán, tổ chức Grafana), [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md) (hạn mức, ACL, topic hệ thống), [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) (host, tiền tố, hạn mức ở APISIX), [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md) (không gian `DEFAULT`, kho luồng), [PH-07 Danh mục](../01-mien/bc/PH07-danh-muc.md) (gói danh mục nền), [PH-06 Dữ liệu chủ](../01-mien/bc/PH06-du-lieu-chu.md), [PH-16 Báo cáo chỉ tiêu](../01-mien/bc/PH16-bao-cao-chi-tieu.md), [PH-18 Vận hành](../01-mien/bc/PH18-van-hanh.md) (tham số mặc định, thư), [PH-19 Thanh toán](../01-mien/bc/PH19-thanh-toan.md) và các phân hệ bật theo mẫu.

**NFR then chốt.** Mỗi bước lũy đẳng và có bù trừ (BR-20-005); mỗi tenant tối đa một lần chạy chưa kết thúc (BR-20-006); tenant chỉ `ACTIVE` khi kiểm tra khói đạt (BR-20-004); cách ly tenant bằng RLS `FORCE` (SEC-81).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
  actor PA as Quản trị nền tảng
  participant T as PH-20 saga
  participant G as Git dh-tenant-config
  participant IAM as PH-12
  participant BAO as OpenBao và Ceph
  participant K as Kafka platform.tenant
  participant OBS as PH-13
  participant GW as PH-03
  participant INT as PH-04 và PH-10
  participant RDM as PH-07
  PA->>T: API-20-002 khai báo, API-20-013 chạy saga
  T->>T: S01 ghi tenant PROVISIONING, hạn mức, mẫu
  T->>G: S02 commit tenants/T68 có chữ ký
  T->>IAM: S03 API-12-080 tạo realm dh-t68
  IAM-->>T: 202 rồi EVT-12-13 realm.changed
  T->>BAO: S04 đường dẫn bí mật và KEK, S05 bucket
  T->>K: EVT-20-01 tenant.created qua outbox
  K-->>INT: PH-10 S06, PH-03 S09, PH-04 S10, PH-06 S12
  INT-->>T: API-20-166 báo tiến độ từng bước
  T->>OBS: S08 API-13-072 chuỗi kiểm toán
  T->>RDM: S11 API-07-073 gói danh mục nền
  T->>T: S13 gieo tổ chức, S14 KPI
  T->>K: S15 EVT-20-07 module-enabled từng phân hệ
  T->>T: S16 kiểm tra khói API-20-022
  T->>K: S17 EVT-20-03 activated
  T-->>PA: Thư bàn giao qua PH-18, tenant ACTIVE
```

Saga là bộ điều phối tự xây trên PostgreSQL của PH-20 (ADR 200): bốn bước đồng bộ đầu chạy tuần tự, sự kiện `platform.tenant.created.v1` được phát một lần sau `S05` để bốn phân hệ làm song song rồi báo về bằng API-20-166, các bước còn lại chạy tiếp cho tới kiểm tra khói và kích hoạt.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện | Dữ liệu chính | Bất biến | Lỗi và xử lý |
|---|---|---|---|---|---|
| Khai báo | PH-20 | API-20-002 `POST /api/platform/v1/tenants`, `Idempotency-Key`, `reason`, `ticketRef` | Mã `T68`, ĐVHC, mẫu khởi tạo, đầu mối, hợp đồng | BR-20-001 mã và realm bất biến, không cấp lại; BR-20-002 một ĐVHC tỉnh một tenant; BR-20-009 lý do và phiếu | ERR-20-003, ERR-20-004 mã sai mẫu hoặc trùng; ERR-20-011 ĐVHC đã có tenant |
| Rà soát | PH-20 | API-20-005, API-20-006 `:check-readiness` | Kết quả từng mục `BLOCKER` hoặc cảnh báo | BR-20-042 mẫu có phiên bản | ERR-20-017 còn `BLOCKER` thì không chạy |
| Chạy | PH-20 | API-20-013 `POST …/provisioning-runs` (`INITIAL`) | `runId`, sổ 17 bước, `templateVersion` | BR-20-006 một lần chạy dang dở; BR-20-005 khóa `{runId}:{stepCode}` | ERR-20-006 sai trạng thái; ERR-20-016 đang có lần chạy |
| S01 | PH-20 | nội bộ | `tenant`, `tenant_module`, hạn mức từ mẫu | Giữ dòng `tenant` khi bù (mã không tái cấp) | Hết 30 giây thì thử lại |
| S02 | PH-20, Git | `GitOpsConfigWriter` | `tenants/T68/` gồm `tenant.yaml`, `settings.yaml`, `quota.yaml`, `modules.yaml`, `release.yaml` | BR-20-010 Git là trạng thái mong muốn | ERR-20-024 ghi Git lỗi; ERR-20-109 Argo CD lỗi |
| S03 | PH-12 | API-12-080 `POST /realms` (`iam:realm-provision`), trả 202, chờ EVT-12-13 hoặc API-12-081 | Realm `dh-t68`, client `dh-console`, `dh-portal`, vai trò chuẩn, quản trị tỉnh đầu tiên | Realm bất biến; TA thứ hai do PA tạo trước S17 | ERR-20-062 PH-12 không khả dụng; ERR-20-107 bọc mã gốc ERR-12-xxx |
| S04, S05 | PH-20, OpenBao, Ceph | OpenBao API, S3 API | `kv/dh/t68/...`, KEK `dh-t68-pii`, bucket `dh-t68-files`, `-exports`, `-backup`, `-audit` | SEC-88 khóa theo tenant; không ghi bí mật vào Git | Bước FAILED sau thử lại |
| Điểm rẽ | PH-20 | EVT-20-01 `platform.tenant.created.v1` qua outbox | `tenantCode`, `runId`, `eventId` cố định theo lần chạy | BR-20-039 không chứa dữ liệu cá nhân | Bên nhận khử trùng theo `ce_id` |
| S06 | PH-10 | Tiêu thụ EVT-20-01, báo API-20-166 | Hạn mức, principal nội bộ, ACL tiền tố `t68.`, topic hệ thống, nhóm Apicurio | Topic có tiền tố tenant | ERR-20-106 quá 15 phút không báo |
| S07 | PH-20 | Manifest CloudNativePG | Chỉ chế độ `DEDICATED_DB` | Ngược lại `SKIPPED` | Xóa cụm khi bù |
| S08 | PH-13 | API-13-072 `…/observability:provision` (`obs:tenant-provision`) | Chuỗi kiểm toán băm của tenant, tổ chức Grafana, luật cảnh báo | Ghi sổ bước S1 đến S6, gọi lại tiếp tục | Thử lại 3 lần, ERR-20-107 |
| S09 | PH-03 | EVT-20-01, EVT-20-05 và đọc API-20-164 (`tenant:registry-read`) | Host, tiền tố, hạn mức hợp đồng ở APISIX | BR-20-013 hạn mức hiệu lực | PH-03 xác nhận bằng EVT-03-11 |
| S10 | PH-04 | EVT-20-01, báo API-20-166 | `DEFAULT`, kho `dh-flows-t68`, ApplicationSet | Kho luồng riêng theo tenant | ERR-20-106 |
| S11 | PH-07 | API-07-073 `POST /tenants/{tenantId}:seed` | Danh mục nền, danh mục `COMMON` bắt buộc | Nạp từng danh mục một giao dịch, gọi lại tiếp tục | Thử lại 3 lần, bù: PH-07 xóa danh mục nền |
| S12 | PH-06 | EVT-20-01, báo API-20-166 | Gói dữ liệu chủ nền | Chỉ khi mẫu bật PH-06, ngược lại `SKIPPED` | Không có bù trừ |
| S13 | PH-20 | `OrganizationService.seed` | UBND tỉnh, các sở theo mẫu từ ĐVHC `COMMON` | BR-20-027 mã tổ chức duy nhất | Bù: đánh `DISSOLVED`, không xóa cứng |
| S14 | PH-16 | FR-16-008 | Bộ chỉ tiêu mẫu | Chỉ khi PH-16 bật | Không bù |
| S15 | PH-20 và các PH | EVT-20-07 `platform.tenant.module-enabled.v1` từng phân hệ không lõi | `detail.modules[]` | BR-20-017 phụ thuộc đã bật, phân hệ lõi `ENABLED` ngay | Bù: EVT-20-08 `module-disabled` |
| S16 | PH-20, PH-12, PH-03, PH-10 | API-20-022 `smoke-tests` | Bốn ca: đăng nhập quản trị, `GET /api/tenant/v1/context`, sự kiện mẫu `t68.platform.smoke.v1`, rò rỉ chéo với `T99` | BR-20-004, BR-20-038 | ERR-20-117 ca lỗi; ERR-20-111 rò rỉ, mở sự cố mức 1 |
| S17 | PH-20, PH-18, PH-16 | EVT-20-03 `platform.tenant.activated.v1`, API-16-030 | `ACTIVE`, `activatedAt`, thư `ph20-handover` | Cần ít nhất hai TA hoạt động | ERR-20-020 khói chưa đạt; ERR-20-021 thiếu TA |

Chi tiết từng bước nằm ở bảng "Hợp đồng của 17 bước saga" trong SDD PH-20 §4.4. Trang này không lặp lại cột cách gọi lũy đẳng và thời gian chờ.

## 4. Nhất quán, bù trừ và thời gian

**Mô hình.** Saga điều phối (orchestration) do PH-20 giữ, không dùng Temporal, Camunda hay Flowable cho dãy 17 bước đã biết trước. Lần chạy và sổ bước ở `provisioning_run`, `provisioning_step`. Bước bất đồng bộ (S06, S09, S10, S12, S15) theo kiểu choreography một chiều: PH-20 phát sự kiện rồi chờ báo bằng API-20-166, chưa báo sau 15 phút thì ERR-20-106.

**Lũy đẳng.** Mỗi lệnh gọi mang `Idempotency-Key = {runId}:{stepCode}`, bù trừ mang hậu tố `:compensate`. Worker chết giữa chừng thì `StepWatchdog` đưa bước `RUNNING` quá hạn về `PENDING` và chạy lại cùng khóa. Khóa ShedLock `provision:{tenantCode}` ngăn hai worker cùng chạy.

**Outbox.** EVT-20-01, EVT-20-03, EVT-20-07 ghi cùng giao dịch với đổi trạng thái bước rồi Debezium phát lên Kafka (SAD §7.3). Bên nhận dùng inbox khử trùng theo `ce_id`.

**Thử lại và thời hạn.** Tự thử lại tối đa `20.provision.step-retry-max` lần với giãn cách 10, 30, 90 giây, chỉ cho lỗi tạm (429, 502, 503, 504). Tổng thời gian tối đa `20.provision.timeout-minutes` (60 phút) rồi ERR-20-108. Mỗi đích gọi có bộ ngắt mạch riêng nên PH-12 hỏng không làm cạn luồng gọi PH-13 (SDD §8.4).

**Bù trừ.**

| Điểm hỏng | Hệ quả | Cách xử lý |
|---|---|---|
| S03 hết thử lại | Bước, lần chạy và tenant `FAILED`, phát EVT-20-02 `provisioning-failed` | PH-18 mở việc, PH-13 cảnh báo. PA thử lại bằng API-20-017 (từ bước lỗi đầu tiên, bước đã xong không làm lại) hoặc API-20-018 (một bước) |
| Không khắc phục được | Tài nguyên đã tạo còn lại | PA gọi API-20-020 `:compensate` hoặc API-20-021 `:cancel` kèm gõ lại mã tenant. Bù theo thứ tự ngược. Bước bất đồng bộ bù bằng EVT-20-04 `status-changed` với `DECOMMISSIONED`, phân hệ nghe và gỡ |
| Bucket có dữ liệu | Không xóa được | Để lại, đánh `MANUAL_CLEANUP`, hiện ở màn theo dõi saga |
| KEK đã dùng | Không hủy được | Chỉ chặn xóa, không mất dữ liệu mã hóa |
| Đã từng `ACTIVE` | Không hủy bằng luồng này | ERR-20-019, dùng vòng đời tenant (FR-20-038…042) |
| Hủy xong | Tenant `DECOMMISSIONED` | Mã không tái dùng (BR-20-001) |

PH-20 không giữ giao dịch phân tán. Khi hạn chế, ranh giới nhất quán là từng bước cục bộ cộng sổ bước.

## 5. Ranh giới tenant và an toàn thông tin

- **Nguồn tenant.** Nhóm `/api/platform/v1` dùng `tenantCode` ở đường dẫn làm tenant bị tác động, chỉ chấp nhận token thuộc tenant `PLATFORM` (ngược lại 403). Mọi bước còn lại lấy tenant từ lần chạy, không từ thân yêu cầu. Từ lúc APISIX phục vụ tenant, `X-DH-Tenant` do gateway đặt (SEC-80).
- **Cách ly.** Đối tượng của tenant khác trả `404` ERR-20-002, không `403`. Ca `CROSS_TENANT_LEAK` của S16 dùng token tenant mới đọc tài nguyên cài sẵn của `T99` và kỳ vọng `404` (SEC-87). Ở môi trường `PROD`, thiếu `T99` `ACTIVE` coi là lỗi ERR-20-117. Kiểm thử rò rỉ chỉ chạy trên T90 đến T99 (BR-20-038).
- **Dữ liệu và bí mật.** Sổ bước chỉ giữ tham chiếu đầu ra, không giữ bí mật (SDD §4.4). Bí mật ở OpenBao, Git không chứa bí mật. Khóa ACL Kafka theo tiền tố tenant (SEC-82). KEK theo tenant phục vụ xóa mật mã về sau (SEC-88).
- **Kiểm toán.** Người chạy, `runId`, phiên bản mẫu, mỗi bước bắt đầu và kết thúc ghi vào chuỗi `PLATFORM`, và vào chuỗi của tenant khi S08 xong (BR-20-009, SEC-85). Tài khoản máy `smoke-{runId}` hạn 30 phút, xóa sau ca.
- **Nhóm dữ liệu D02-06.** Luồng chủ yếu mang dữ liệu nội bộ nền tảng. Đầu mối quản trị tỉnh là dữ liệu cá nhân CN1, che một phần trong log.

## 6. Kịch bản chấp nhận

```gherkin
# language: vi
@L01 @FR-20-008 @FR-20-013 @BR-20-004
Tính năng: Khởi tạo tenant tỉnh mới

  Kịch bản: Đường chính, khởi tạo T93 tới ACTIVE
    Biết PA đã đăng nhập ở tenant PLATFORM
    Và mẫu khởi tạo `tinh-chuan` đã phát hành, ĐVHC của T93 chưa có tenant
    Khi PA khai báo T93 bằng API-20-002 rồi chạy saga bằng API-20-013
    Thì lần chạy trả 202 với 17 bước, EVT-20-01 phát đúng một lần sau S05
    Và PH-10, PH-03, PH-04 báo bước bằng API-20-166, S08 và S11 đồng bộ xong
    Và S16 đạt cả bốn ca, EVT-20-03 được phát, tenant ở trạng thái ACTIVE
    Và đầu mối TENANT_ADMIN nhận thư bàn giao

  @FR-20-007 @BR-20-002
  Kịch bản: Từ chối khai báo khi ĐVHC đã có tenant
    Biết ĐVHC Lâm Viên đã gắn tenant T68 đang dùng
    Khi PA khai báo tenant T96 với cùng ĐVHC
    Thì hệ thống trả 409 ERR-20-011 và không tạo dòng tenant nào

  @FR-20-013 @BR-20-004
  Kịch bản: Không kích hoạt khi chưa đủ hai quản trị tỉnh
    Biết saga của T93 đã qua S16 và realm chỉ có một ROLE-TENANT_ADMIN hoạt động
    Khi bước S17 chạy
    Thì hệ thống trả ERR-20-021 và tenant còn PROVISIONING
    Và sau khi PA tạo thêm quản trị tỉnh thứ hai thử lại thì tenant sang ACTIVE

  @FR-20-008 @FR-20-011 @BR-20-005
  Kịch bản: Hỏng giữa chừng, thử lại rồi bù trừ
    Biết saga của T93 đã xong S01 đến S02 và PH-12 trả 503 liên tục ở S03
    Khi hết `20.provision.step-retry-max` lần thử
    Thì bước S03, lần chạy và tenant chuyển FAILED, EVT-20-02 được phát
    Và PA gọi API-20-017 sau khi PH-12 phục hồi thì chỉ S03 trở đi chạy lại, S01 S02 không làm lại
    Khi PA quyết định hủy bằng API-20-021 kèm gõ lại mã T93
    Thì các bước đã xong bù theo thứ tự ngược, commit Git được revert, realm còn PROVISIONING bị xóa
    Và tenant sang DECOMMISSIONED, mã T93 không cấp lại được

  @FR-20-008 @BR-20-005
  Kịch bản: Worker chết giữa bước và chạy lại không tạo trùng
    Biết worker đang chạy S05 thì tiến trình bị dừng sau khi tạo bucket nhưng trước khi ghi kết quả
    Khi StepWatchdog đưa bước về PENDING và worker khác chạy lại cùng `{runId}:S05_BUCKETS`
    Thì bucket dùng tên xác định, không tạo bản sao, bước SUCCEEDED
    Và EVT-20-01 không phát hai lần

  @FR-20-012 @BR-20-038 @SEC-87
  Kịch bản: Cách ly tenant, ca rò rỉ chéo chặn kích hoạt
    Biết token của tenant mới T93 và tài nguyên cài sẵn của T99 ở môi trường kiểm thử
    Khi S16 chạy ca CROSS_TENANT_LEAK và API trả 200 thay vì 404
    Thì hệ thống ghi ERR-20-111, mở sự cố mức 1 ở PH-13 và chặn kích hoạt
    Và trong trường hợp đạt, TA của T93 đọc tổ chức chỉ có ở T99 nhận 404 ERR-20-002

  @FR-20-009 @BR-20-006
  Kịch bản: Hai lần chạy đồng thời cho một tenant
    Biết T93 đang có lần chạy RUNNING
    Khi PA gọi lại API-20-013 với khóa Idempotency-Key khác
    Thì hệ thống trả 409 ERR-20-016 và không tạo lần chạy thứ hai
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng | Công cụ | Ai giữ |
|---|---|---|---|
| PH-20 → PH-12 | `ph12/openapi-iam.yaml` API-12-080, API-12-081; `ph12/asyncapi-iam.yaml` EVT-12-13 | Pact, Spectral, oasdiff | PH-12 (nhà cung cấp), PH-20 |
| PH-20 → PH-13 | `ph13/openapi-giam-sat-kiem-toan.yaml` API-13-072, API-13-073 | Pact, oasdiff | PH-13 |
| PH-20 → PH-07 | `ph07/openapi-rdm.yaml` API-07-073 | Pact, oasdiff | PH-07 |
| PH-20 → PH-16 | `ph16` API-16-030 (KPI-12) | Pact | PH-16 |
| PH-20 → PH-18 | `ph18/openapi-ops.yaml` API-18-030 (mặc định tham số), thư `ph20-handover` | Pact | PH-18 |
| PH-10, PH-03, PH-04, PH-06 → PH-20 | `ph20/openapi-internal.yaml` API-20-166 (scope `tenant:provision-report`); `ph20/asyncapi-ph20.yaml` EVT-20-01, 03, 04, 07 | Apicurio BACKWARD, Pact | PH-20 |
| Phân hệ được bật → PH-20 | `ph20/asyncapi-ph20.yaml` EVT-20-07, EVT-20-08 | Apicurio BACKWARD | PH-20 |
| Người dùng console → PH-20 | `ph20/openapi-platform.yaml` API-20-002, 013, 017, 020, 021, 022, 023 | Spectral, oasdiff | PH-20 |

Kiểm thử miền: TC-20-022 (17 bước), TC-20-025 (báo tiến độ), TC-20-030 (bù trừ), TC-20-033 và TC-20-034 (khói, kích hoạt) trong [D05-02-PH20](../../datahub-docs/05-kiem-thu/test-case/D05-02-PH20-test-case.md). Giả lập PH-12 và Git bằng WireMock, hạ tầng thật bằng Testcontainers.

## 8. Nguồn và trang liên quan

- [FRS PH-20](../../datahub-docs/02-yeu-cau/frs/D02-03-PH20-frs-quan-tri-tenant.md): FR-20-001…014, mục 4.4 mười bảy bước
- [SDD PH-20](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH20-sdd-quan-tri-tenant.md): §4.4 bảng 17 bước, §4.5 kiểm tra khói, §8.4 thời gian chờ
- [SAD §7.3](../../datahub-docs/03-thiet-ke/D03-01-sad.md): outbox và saga
- [SDD PH-10](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH10-sdd-su-kien.md) `TenantBootstrapper`; [SDD PH-18](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH18-sdd-van-hanh.md) `TenantDefaultSeeder`; [SDD PH-12](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH12-sdd-dinh-danh-phan-quyen.md) `RealmProvisioner`
- Trang bc: [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md), [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-10](../01-mien/bc/PH10-su-kien.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-18](../01-mien/bc/PH18-van-hanh.md)
- Luồng kế tiếp: [L02 Kết nạp HTTT](L02-ket-nap-httt.md). Bản đồ ngữ cảnh: [02-ban-do-ngu-canh](../01-mien/02-ban-do-ngu-canh.md)

**Điểm lệch giữa tài liệu gốc cần biết.**

1. FRS PH-20 §4.4 và SDD PH-20 §4.4 không có bước riêng cho tham số mặc định của PH-18, nhưng SDD PH-18 nói PH-20 gọi API-18-030 đồng bộ trong saga và coi EVT-20-01 là đường dự phòng. Trong bảng 17 bước, PH-18 chỉ xuất hiện ở S17 (thư) và trong danh sách bên nhận EVT-20-01.
2. FRS PH-20 ghi PH-20 chờ S03 tối đa 4 phút, SDD PH-20 bảng 17 bước ghi chờ tối đa 10 phút cho `S03_REALM`; SDD §8.4 nhắc "15 giây nhận 202, rồi chờ tối đa 4 phút".
