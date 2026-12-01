---
trang: luong/L08
ten: Đồng bộ và phát hành danh mục dùng chung
phan_he: PH-07, PH-14, PH-10 (cùng PH-08, PH-16, dh-runtime và HTTT là bên nhận EVT-07-*)
nguon: D02-06 §6.4, D03-02-PH07 §4.4.3 §4.5 §4.11 §4.14 §5.6 §5.9, D02-03-PH07 FR-07-016, FR-07-035…039, D02-03-PH14 FR-14-023, D03-04-PH14 §tiếp hợp danh mục, D02-03-PH08 (EVT-07 làm kích hoạt đo), D02-03-PH16 (KPI-11)
cap_nhat: 2026-12-01
---

# L08 · Đồng bộ và phát hành danh mục dùng chung

> Trang điều hướng. Nguồn sự thật: D02-06 §6.4 (DFD mức 2), D03-02-PH07 (SDD), D02-03-PH07 (FRS) và hợp đồng `asyncapi-rdm.yaml`, `openapi-rdm.yaml`. Khi lệch, tài liệu gốc đúng. Điểm lệch đã phát hiện ghi ở cuối mục 4.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Hai đường vào cùng dẫn tới một kết quả là "phiên bản danh mục `PUBLISHED`":

1. Đồng bộ từ nguồn quốc gia: bộ lập lịch `SyncScheduler` của PH-07 (nhịp mỗi phút, ShedLock `rdm-sync-tick`) hoặc cán bộ gọi `API-07-058` chạy ngay.
2. Soạn thủ công hoặc nhập tệp: cán bộ tạo bản nháp (`API-07-012`), sửa bản ghi, trình duyệt, phát hành. Luồng này dùng chung đoạn "duyệt, phát hành, phân phối" của đường 1.

**Kết quả mong đợi.** Một phiên bản mới bất biến (BR-07-006) có khoảng hiệu lực không chồng lấn (BR-07-007), ảnh chụp JSON và CSV có SHA-256 trên kho đối tượng, con trỏ hiệu lực đổi đúng ngày, `EVT-07-05` lên Kafka, mọi bên dùng (HTTT, `dh-runtime`, PH-08, PH-16) thấy phiên bản mới mà không có khoảng danh mục cũ lẫn mới.

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| `ROLE-DATA_STEWARD` (cán bộ quản lý danh mục) | Cấu hình nguồn, chạy đồng bộ, soạn, trình duyệt; `PERM-07-sync` |
| `ROLE-DATA_APPROVER` (người duyệt) | Duyệt hoặc từ chối phiên bản; phát hành có `PERM-07-publish`; bốn mắt (BR-07-011) |
| `ROLE-PLATFORM_ADMIN` | Là chủ ghi duy nhất danh mục `COMMON` (BR-07-009), làm việc trong tenant `PLATFORM` |
| `ROLE-TENANT_ADMIN` | Đăng ký đồng bộ danh mục quốc gia cho tenant của mình (FR-07-038) |
| Tác nhân hệ thống `system:rdm-sync` | Tự áp dụng thay đổi không phá vỡ khi nguồn bật `auto_apply` (BR-07-017) |
| HTTT, `dh-runtime`, PH-08, PH-16 | Bên nhận sự kiện, tra cứu danh mục |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-07 Danh mục](../01-mien/bc/PH07-danh-muc.md) | Chủ luồng: nguồn đồng bộ, khác biệt, duyệt, phát hành, ảnh chụp, outbox |
| [PH-14 Kết nối quốc gia](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Adapter `NDXP_DMDC`: giữ chứng thư, ký, mTLS, hạn mức; chỉ PH-07 được gọi cổng tiếp hợp danh mục (BR-14-036) |
| [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md) | Hạ tầng Kafka, Apicurio, subscription cho HTTT, DLQ |
| [PH-08 Chất lượng dữ liệu](../01-mien/bc/PH08-chat-luong-du-lieu.md) | Bên nhận EVT-07-03, 05, 10, đo lại quy tắc `IN_RDM` |
| [PH-16 Báo cáo chỉ tiêu](../01-mien/bc/PH16-bao-cao-chi-tieu.md) | Bên nhận EVT-07-05, 09 cho KPI-10 và KPI-11 |

**Đợt phát hành.** FR-07-035 đến FR-07-037 thuộc MVP (FRS PH-07 bảng ưu tiên); FR-07-038 (khám phá) và FR-07-039 (đề xuất bổ sung lên quốc gia, mức C) không thuộc đường chính của trang này. Nguồn pháp lý: NĐ 278/2025 (kết nối danh mục quốc gia qua NDXP, chuẩn hóa trước 31/12/2026).

**NFR then chốt.**

| Mã | Yêu cầu | Ý nghĩa với luồng |
|---|---|---|
| NFR-07-007 | Sự kiện lên Kafka ≤ 5 giây sau commit; phiên bản 50.000 bản ghi xong cả ảnh chụp trong 30 giây | Vì vậy EVT-07-05 không chờ ảnh chụp (SDD §4.5.2) |
| NFR-07-010 | Data plane độc lập: `dh-runtime` tra danh mục khi `dh-data` ngừng | Bên dùng đọc ảnh chụp, không gọi REST tới PH-07 |
| NFR-07-012 | Không giữ cả danh mục trong bộ nhớ | Đồng bộ tải từng trang vào tệp tạm JSON Lines |
| KPI-11 | Độ trễ đồng bộ danh mục quốc gia ≤ 24 giờ | PH-16 đo bằng EVT-07-09, EVT-14-12 |

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    participant SCH as SyncScheduler (PH-07)
    participant RUN as SyncRunner (PH-07)
    participant P14 as PH-14 NDXP_DMDC
    participant NDXP as NDXP (IF-04)
    actor DS as Cán bộ, người duyệt
    participant PUB as PublishService (PH-07)
    participant S3 as Kho đối tượng rdm
    participant K as Kafka qua PH-10
    participant BEN as HTTT, dh-runtime, PH-08, PH-16
    SCH->>RUN: nguồn đến hạn, khóa tư vấn theo source_id
    RUN->>P14: API-14-080 structure
    P14->>NDXP: gọi qua mTLS, chữ ký, token
    NDXP-->>P14: cấu trúc, remoteVersion
    P14-->>RUN: cấu trúc, remoteVersion
    alt remoteVersion không đổi hoặc 304
        RUN->>RUN: NO_CHANGE, last_success_at
    else có thay đổi
        loop từng trang
            RUN->>P14: API-14-081 data ifVersionNot
            P14-->>RUN: trang bản ghi CK
        end
        RUN->>RUN: ItemValidator, DiffEngine, sync_change
        alt không phá vỡ, auto_apply, không có bản nháp mở
            RUN->>PUB: publish bởi system:rdm-sync
        else chờ xác nhận
            RUN->>K: EVT-07-09 PENDING_CONFIRMATION
            DS->>RUN: API-07-061 accept hoặc API-07-062 reject
            RUN->>PUB: trình duyệt rồi publish, bốn mắt BR-07-011
        end
        PUB->>PUB: một giao dịch: đóng bản cũ, con trỏ, outbox
        PUB->>K: EVT-07-05 qua outbox và Debezium
        PUB->>S3: ảnh chụp sau commit, SHA-256
    end
    K-->>BEN: EVT-07-05 ce_id, ce_dhtenant
    BEN->>S3: tải snapshotUri, kiểm SHA-256, đổi con trỏ
```

Sơ đồ cho thấy PH-07 chỉ nói chuyện với quốc gia qua PH-14, `EVT-07-05` rời giao dịch phát hành trước khi ảnh chụp xong, và bên dùng tự kiểm tổng kiểm tra rồi mới đổi con trỏ nên không bao giờ đọc ảnh hỏng.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 0. Cấu hình nguồn | PH-07 | `API-07-056` tạo nguồn, `API-07-057` sửa (FR-07-035) | `sync_source` (EN-07-10): `remoteCode`, `schedule_cron`, `field_mapping`, `auto_apply` | BR-07-009 danh mục `NATIONAL` chỉ cập nhật qua đồng bộ | ERR-07-002 nguồn trùng; ERR-07-003 danh mục chỉ đọc |
| 1. Đến hạn, khóa | PH-07 | `SyncScheduler` hoặc `API-07-058` (FR-07-036) | `sync_run` (EN-07-11) `RUNNING` | Mỗi nguồn một lần chạy: khóa tư vấn PostgreSQL | ERR-07-005 (409 kèm `runId` đang chạy) |
| 2. Hỏi cấu trúc | PH-07 → PH-14 | `API-14-080` GET structure | `remoteVersion` hoặc băm SHA-256 sau chuẩn hóa nếu NDXP không có phiên bản | BR-14-036 chỉ PH-07 gọi cổng tiếp hợp, PH-14 không lưu dữ liệu danh mục | ERR-07-028 (502) khi quốc gia lỗi; thử lại 2 lần, lùi 1 giây và 3 giây |
| 3. Ký, gọi NDXP | PH-14 | Gọi `NDXP_DMDC` (ADR-057), `API-14-075` là điểm gọi chung cho dịch vụ khác | Chứng thư ở OpenBao, token OAuth, hạn mức | BR-14-001, 002, 004, 006, 012, 013 | Hết hạn mức: PH-14 trả 429, PH-07 coi là lỗi gọi và `FAILED` |
| 4. Tải dữ liệu | PH-07 → PH-14 | `API-14-081` GET data, `ifVersionNot` (FR-07-036 bước 3) | Trang bản ghi, tệp tạm JSON Lines nén | NFR-07-012; nhóm CK (D02-06 §6.4-a) | 304 thì `NO_CHANGE`; mỗi trang tối đa 3 lần thử, lùi hàm mũ tới 30 giây |
| 5. Kiểm tra, so khác biệt | PH-07 | `ItemValidator`, `DiffEngine.compareExternal` (nội bộ) | `sync_change` theo lô 1.000, `diff_stats`, `has_breaking` | BR-07-002, 003, 013, 014, 025 (danh mục không chứa DLCN) | ERR-07-009 dòng không hợp lệ; ERR-07-036 gợi ý dữ liệu cá nhân |
| 6. Quyết định nhánh | PH-07 | `SyncDecisionPolicy`: `AUTO_APPLY` hoặc `NEED_CONFIRM` | `sync_run` thành `APPLIED` hoặc `PENDING_CONFIRMATION` | BR-07-017, BR-07-012 (ngưỡng `07.rdm.large-change-threshold-percent`) | Có bản nháp mở: chờ xác nhận (BR-07-005, ERR-07-005) |
| 7a. Tự áp dụng | PH-07 | `PublishService.publish` bởi `system:rdm-sync`, bản nháp `origin = SYNC` | `catalog_version` `PUBLISHED`, `effective_from` | BR-07-006, 007, 027 (SYNC được hồi tố nếu có `retroactiveReason`) | ERR-07-017; hồi tố trước `prev.effectiveFrom` thì `FAILED` lý do `RETROACTIVE_CONFLICT` |
| 7b. Chờ người | PH-07 | `API-07-061` accept, `API-07-062` reject (FR-07-037) | Danh sách `sync_change`, `skipInvalid`, `excludeItemCodes` | BR-07-011 bốn mắt: người xác nhận khác người chạy; `PERM-07-sync` | ERR-07-029 lần chạy không còn chờ hoặc phiên bản gốc đã đổi; ERR-07-015 vi phạm bốn mắt; ERR-07-018 sai `If-Match` |
| 8. Phát hành | PH-07 | `API-07-017` submit, `API-07-018` approve, `API-07-020` publish (đường thủ công và nhánh 7b) | `catalog_version`, `version_review`, outbox | BR-07-011, 012, 026; danh mục `require_approval` | ERR-07-016 phát hành thẳng nhưng có thay đổi lớn; ERR-07-004 sai trạng thái |
| 9. Phát sự kiện | PH-07 → PH-10 | `EVT-07-05` `{tenant}.rdm.catalog.published.v1`; `EVT-07-09` `{tenant}.rdm.sync.completed.v1`; `EVT-07-10` `common.rdm.adminunit.reorganized.v1` khi ĐVHC có sắp xếp | CloudEvents nhị phân, khóa `{tenant}:{catalogCode}` | CC-TX-03 outbox cùng giao dịch; `payload` ≤ 256 KB | Kafka ngừng thì dòng nằm lại outbox, Debezium đẩy tiếp |
| 10. Ảnh chụp | PH-07 | Sự kiện nội bộ Modulith `VersionPublishedInternal` → `SnapshotWriter` | `snapshots/{catalogCode}/{versionNo}.json.gz` và `.csv.gz`, `snapshot_uri`, SHA-256 | ADR-053; bucket `dh-{tenant}-rdm` | `SnapshotRetryJob` mỗi 5 phút; 12 lần lỗi thì cảnh báo `RdmSnapshotMissing`; ERR-07-047 khi ảnh chụp đang sinh |
| 11. Tiêu thụ | PH-10, `dh-runtime`, PH-08, PH-16, HTTT | Subscription tới topic `rdm` (`API-10-047`); consumer chống trùng bằng `ce_id` (BR-10-009) | `snapshotUri`, `versionId`, `effectiveFrom` | BR-10-009 ít nhất một lần, idempotent | `dh-runtime` thử lại tải ảnh 404 lùi hàm mũ 2 giây tới 10 phút; hiệu lực tương lai thì nạp trước 10 phút |
| 12. Tự chuyển hiệu lực | PH-07 | `EffectiveScheduler` 00:00:05 giờ Việt Nam | `catalog.current_version_id` | BR-07-008 tra theo `at` chọn đúng phiên bản | Chạy lại khi khởi động nên không lỡ ngày |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Không có saga phân tán xuyên phân hệ. Đây là một quy trình có trạng thái trong PH-07 (máy trạng thái `sync_run`, `catalog_version`), cộng một chặng gọi đồng bộ sang PH-14 (chỉ đọc, nên không cần bù trừ ở quốc gia) và một chặng choreography qua sự kiện tới các bên dùng. Từng bước có giao dịch riêng để lần chạy dài không giữ giao dịch mở.

**Giao dịch phát hành là điểm nguyên tử duy nhất.** `PublishService.publish` làm trong một giao dịch: khóa hàng danh mục, kiểm ngày, kiểm toàn phiên bản, đóng phiên bản trước (`effective_to`), ghi con trỏ, chiếu bảng ĐVHC, ghi `version_review` và outbox. Hoặc đủ hoặc không gì đổi. Ràng buộc `EXCLUDE USING gist` trên khoảng hiệu lực là lưới an toàn thứ hai cho BR-07-007 (lỗi `23P01` ánh xạ ERR-07-017).

**Điểm hỏng và cách bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| PH-14 hoặc NDXP lỗi, ngắt mạch `ndxp` mở (bước 2, 4) | Lần chạy `FAILED`, `error_message` đã che URL nội bộ và token, EVT-07-09 | `remote_version` không đổi (chỉ cập nhật khi `NO_CHANGE` hoặc `APPLIED`), lần chạy kế tiếp tải lại từ đầu; hai lần định kỳ liên tiếp thất bại thì cảnh báo |
| Pod chết khi `RUNNING` | Khóa phiên nhả, lần chạy kẹt | Tác vụ dọn đặt `FAILED` lý do `ABANDONED` khi quá 2 giờ và không ai giữ khóa; tệp tạm trên đĩa pod bị xóa |
| Có lần `PENDING_CONFIRMATION` cũ, nguồn chạy lại | Hai bản nháp `SYNC` cùng chờ | Lần cũ sang `REJECTED` lý do `SUPERSEDED` và hủy bản nháp cũ trong cùng giao dịch |
| Giữa lúc chờ xác nhận, cán bộ đã phát hành bản khác | `current_version_id` lệch `baseVersionId` | `accept` bị từ chối ERR-07-029, không áp dụng chồng; chạy đồng bộ lại để tính khác biệt trên nền mới |
| Giao dịch phát hành thất bại giữa chừng | Không có phiên bản nửa vời | Rollback toàn bộ; không có outbox nên không có EVT-07-05 cho thay đổi bị hủy |
| Ảnh chụp lỗi sau commit (Garage ngừng) | Có EVT-07-05 nhưng `snapshotUri` chưa có đối tượng | Phát hành không bị hủy. Modulith giữ `event_publication` chưa hoàn thành, `SnapshotRetryJob` gửi lại. Trong lúc đó API tra cứu vẫn chạy từ CSDL và đệm, `dh-runtime` giữ phiên bản cũ và thử tải lại |
| Ảnh chụp hỏng (sai SHA-256) | Bên dùng có thể nạp sai | `dh-runtime` từ chối ảnh hỏng, giữ phiên bản đang dùng |
| Phiên bản có hiệu lực tương lai | Tra theo `at` phải đúng thời điểm | Con trỏ chỉ đổi khi tới ngày; `EffectiveScheduler` đổi và phát lại EVT-07-05 |

**Idempotency, thứ tự.**
- Lệnh `:accept`, `:publish` dùng `If-Match` (ERR-07-018 khi lệch, ERR-07-040 khi thiếu). Lệnh nhập lô `API-07-031` dùng `Idempotency-Key` (ERR-07-022).
- Sự kiện: `ce_id` là UUID v7 của dòng outbox, khóa bản tin `{tenant}:{catalogCode}` giữ thứ tự theo danh mục trong một phân vùng. Bên dùng chống trùng bằng `ce_id` vì Debezium giao ít nhất một lần. PH-08 khử trùng ở `inbox_event` (EN-08-28).
- Đệm Valkey khóa theo `version_id`, nên một phiên bản mới không bao giờ đọc nhầm mục đệm của phiên bản cũ (D02-06 §6.4 chặng 6.4-e, f, g).

**Thời gian.** Nhịp lập lịch mỗi phút; sửa nguồn thì tính lại `next_run_at` trong 60 giây (FR-07-035); kết quả xem trước nhập tệp 24 giờ (BR-07-016); outbox dọn sau 3 ngày; EVT lên Kafka ≤ 5 giây.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. Ngưỡng cảnh báo đồng bộ thành công cuối: D02-06 §6.4 ghi 26 giờ, SDD PH-07 §4.11 ghi 24 giờ, KPI-11 ghi ≤ 24 giờ. Triển khai theo SDD và KPI, và đề nghị đồng bộ D02-06.
2. Thời gian chờ và thử lại ở chặng 6.4-a: D02-06 ghi 60 giây, thử 3 lần; SDD §4.11.1 chia 10 giây cho `describe`, 30 giây mỗi trang `fetchItems`. Lấy SDD làm chuẩn cho cấu hình.
3. D02-06 mô tả chặng 6.4-g đệm hai tầng gồm Valkey L2 phân phối; SDD §4.9 cho `dh-runtime` đọc ảnh chụp trực tiếp. Hai đường cùng tồn tại, không mâu thuẫn, nhưng đội `dh-runtime` cần đọc cả hai.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Từ token của người gọi hoặc ngữ cảnh tác vụ nền (`TenantContext.runAs`); `SyncScheduler` duyệt từng tenant hoạt động rồi đặt biến phiên RLS trong giao dịch (SDD PH-07 §6.2, §6.3). Chiều ra PH-14 mang tenant từ token dịch vụ (BR-14-007); không có tham số tenant trong lệnh.
- **COMMON.** Danh mục toàn quốc nằm ở tenant ảo `COMMON`. Với tenant tỉnh, `COMMON` và `NATIONAL` là chỉ đọc (BR-07-009, ERR-07-003); chỉ `PLATFORM` ghi. Tenant tỉnh mở rộng bằng danh mục HYBRID với mã địa phương (BR-07-010); ảnh chụp hợp nhất sinh lại khi gốc đổi (ADR-052).
- **Cách ly.** RLS PostgreSQL trên mọi bảng `ph07_rdm`; đối tượng tenant khác trả như không tồn tại (ERR-07-001, ERR-07-045). Bucket `dh-{tenant}-rdm` riêng từng tenant, runtime chỉ có quyền đọc. Đệm khóa có tiền tố tenant (BR-14-015 ở PH-14). EVT-07-10 đi topic `common.*` nên mọi tenant thấy, và vì thế không chứa dữ liệu riêng của tenant.
- **Nhóm dữ liệu (D02-06 §2.1, §6.4).** Danh mục và ảnh chụp là CK; quyết định xác nhận là NB (bốn mắt, ghi kiểm toán). Danh mục có thuộc tính động gắn Hạn chế (ví dụ danh bạ cán bộ) không đi qua đường đệm công khai mà qua API có xác thực: BR-07-019 chỉ HTTT có quyền khai thác còn hiệu lực mới tra được (ERR-07-030). BR-07-025 cấm danh mục chứa dữ liệu cá nhân, nên đồng bộ chặn thuộc tính gợi ý DLCN (ERR-07-036).
- **Biện pháp SEC.** Chứng thư và bí mật NDXP chỉ ở OpenBao, ký bằng `transit/sign` (BR-14-004, 005); egress chỉ tới đích có trong danh sách (BR-14-006); topic và token theo ADR-006 (Keycloak, OPA). Nhật ký quốc gia chỉ giữ siêu dữ liệu; thông báo lỗi của lần đồng bộ đã che.
- **Kiểm toán.** Ghi `version_review` (hành động `SUBMIT`, `APPROVE`, `REJECT`, `PUBLISH`), kiểm toán xác nhận đồng bộ, và tác nhân `system:rdm-sync` khi tự áp dụng. Ảnh chụp mang SHA-256 trong `catalog_version`.

## 6. Kịch bản chấp nhận

```gherkin
@L08 @FR-07-036 @BR-07-017
Kịch bản: Đồng bộ danh mục không phá vỡ tự áp dụng và phân phối tới bên dùng
  Điều kiện tenant "T68" có nguồn đồng bộ cho danh mục "DM_DAN_TOC" với auto_apply bật
  Và danh mục quốc gia có thêm 3 mã mới, không ngừng dùng mã nào
  Khi bộ lập lịch đến hạn của nguồn
  Thì sync_run chuyển RUNNING rồi APPLIED, không qua PENDING_CONFIRMATION
  Và phiên bản mới có origin "SYNC", được phát hành bởi "system:rdm-sync"
  Và sự kiện EVT-07-05 xuất hiện trên topic "t68.rdm.catalog.published.v1" trong 5 giây
  Và sự kiện EVT-07-09 báo lần đồng bộ kết thúc
  Và dh-runtime tải ảnh chụp, kiểm SHA-256 khớp rồi đổi con trỏ danh mục

@L08 @FR-07-037 @BR-07-012 @BR-07-011
Kịch bản: Thay đổi phá vỡ chờ xác nhận bốn mắt
  Điều kiện lần đồng bộ phát hiện mã "KINH" bị nguồn quốc gia ngừng dùng
  Thì sync_run ở PENDING_CONFIRMATION và không có phiên bản nào được phát hành
  Khi cán bộ "A" là người bấm chạy đồng bộ rồi gọi accept với publishNow
  Thì hệ thống từ chối với ERR-07-015
  Khi người duyệt "B" có PERM-07-publish gọi accept kèm If-Match đúng
  Thì phiên bản được phát hành, mã "KINH" chuyển DEPRECATED kèm replacedBy nếu có (BR-07-003, BR-07-004)
  Và sync_run chuyển APPLIED

@L08 @FR-07-036 @BR-07-009
Kịch bản: Quốc gia không phản hồi giữa chừng, không để lại trạng thái nửa vời
  Điều kiện lần đồng bộ đã tải 4 trên 9 trang, sau đó PH-14 trả lỗi 502 do ngắt mạch mở
  Thì sau khi thử lại hết lượt sync_run chuyển FAILED với error_message đã che URL nội bộ
  Và catalog.current_version_id và sync_source.remote_version không đổi
  Và không có sự kiện EVT-07-05 nào được phát
  Và tệp tạm trên pod bị xóa
  Khi nguồn quốc gia phục hồi và đến hạn lần kế
  Thì lần chạy mới tải lại từ trang đầu và kết thúc APPLIED hoặc PENDING_CONFIRMATION

@L08 @FR-07-016 @NFR-07-007
Kịch bản: Ảnh chụp lỗi sau commit không hủy phát hành, được bù bằng thử lại
  Điều kiện Garage S3 ngừng khi phiên bản "v7" vừa phát hành
  Thì EVT-07-05 vẫn lên Kafka với snapshotUri dự kiến
  Và API-07-042 tra một mã vẫn trả đúng dữ liệu v7 từ CSDL và đệm
  Và dh-runtime giữ phiên bản v6 đang dùng và thử tải lại lùi hàm mũ
  Khi Garage phục hồi
  Thì SnapshotRetryJob sinh ảnh chụp, bên dùng tải được và đổi sang v7

@L08 @BR-07-007 @BR-07-008
Kịch bản: Phiên bản có hiệu lực tương lai không lộ ra sớm
  Điều kiện phiên bản "v8" phát hành với effective_from là ngày mai
  Thì tra theo thời điểm hôm nay vẫn trả v7 và con trỏ hiệu lực vẫn là v7
  Và v7 có effective_to bằng ngày mai, không chồng lấn với v8
  Khi EffectiveScheduler chạy lúc 00:00:05 ngày mai
  Thì con trỏ chuyển sang v8 và tra hôm nay trả v8

@L08 @BR-07-009 @BR-14-029
Kịch bản: Cách ly tenant, tenant tỉnh không ghi được danh mục toàn quốc và không thấy việc của tenant khác
  Điều kiện tenant "T68" có nguồn đồng bộ riêng và bản nháp "DM_NOI_BO" đang IN_REVIEW
  Khi người dùng tenant "T90" gọi GET danh mục "DM_NOI_BO" và sync-runs của T68
  Thì nhận ERR-07-001 hoặc ERR-07-045 như đối tượng không tồn tại
  Khi người dùng tenant "T90" gọi PATCH danh mục "DM_HANH_CHINH" thuộc COMMON
  Thì nhận ERR-07-003
  Và sự kiện của T68 không xuất hiện trên topic "t90.rdm.*"
  Và đệm của T90 không có khóa mang tiền tố "t68"

@L08 @BR-10-009
Kịch bản: Bên nhận nhận trùng EVT-07-05 chỉ xử lý một lần
  Điều kiện Debezium giao lại sự kiện EVT-07-05 với cùng ce_id
  Thì PH-08 ghi nhận một lần ở inbox_event và chỉ tạo một lần đo INCREMENTAL
  Và dh-runtime không nạp lại ảnh chụp đã có cùng versionId
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| PH-07 `NdxpCatalogClient` → PH-14 cổng tiếp hợp | `openapi-national.yaml`: `API-14-079`…`083` (`national.catalog.read`, `national.catalog.propose`) | Pact (cặp nội bộ rủi ro cao) và Spectral, oasdiff | Đội PH-14 giữ hợp đồng, đội PH-07 giữ pact bên dùng |
| PH-14 → NDXP | Đặc tả dịch vụ quốc gia (`API-14-019` nạp đặc tả) | Microcks hoặc WireMock giả lập NDXP | Đội PH-14 |
| PH-07 → Kafka (EVT-07-01…10) | `asyncapi-rdm.yaml`, schema `CatalogPublishedData` | Apicurio BACKWARD, Spectral | Đội PH-07 |
| `dh-runtime` → PH-07 (ảnh chụp, EVT-07-05) | `asyncapi-rdm.yaml` và định dạng `snapshots/index.json` | Pact bản tin, Testcontainers (Kafka, S3) | Đội PH-07 và đội PH-04, PH-14 (data plane) |
| PH-08 → PH-07 (EVT-07-03, 05, 10, tra lô `API-07-043`) | `asyncapi-rdm.yaml`, `openapi-rdm.yaml` | Pact, Apicurio | Đội PH-08 |
| PH-16 → PH-07, PH-14 (EVT-07-05, 09, EVT-14-12) | `asyncapi-rdm.yaml`, `asyncapi-national.yaml` | Apicurio BACKWARD | Đội PH-16 |
| HTTT → PH-10 (subscription) | `openapi-event.yaml` `API-10-047` | Spectral, oasdiff | Đội PH-10 |
| Ranh giới module | `rdm` không đọc bảng PH khác; PH-07 chỉ gọi PH-14 qua `API-14-079…083` | ArchUnit, Spring Modulith test | Đội PH-07 |

Cổng CI: CI-1…9 (D04-02) và RG-1…5 (D05-01). Bộ Gherkin hiện có của PH-07 ở `datahub-docs/05-kiem-thu/test-case/ph07/gherkin/` (ví dụ `ts-07-15.feature`, `ts-07-20.feature`) là điểm bắt đầu; kịch bản liên phân hệ của trang này bổ sung ở lane QA.

## 8. Nguồn và trang liên quan

- [D02-06 §6.4](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 2 đồng bộ danh mục
- [D03-02-PH07 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH07-sdd-danh-muc.md) §4.4.3, §4.5, §4.11, §4.14, §5.6, §5.9
- [D02-03-PH07 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH07-frs-danh-muc.md) FR-07-035…039
- [D03-04-PH07 API](../../datahub-docs/03-thiet-ke/api/D03-04-PH07-api-danh-muc.md), `asyncapi-rdm.yaml`
- [D03-04-PH14 API](../../datahub-docs/03-thiet-ke/api/D03-04-PH14-api-ket-noi-quoc-gia.md) (`API-14-079…083`)
- Trang bc: [PH-07](../01-mien/bc/PH07-danh-muc.md), [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md), [PH-10](../01-mien/bc/PH10-su-kien.md), [PH-08](../01-mien/bc/PH08-chat-luong-du-lieu.md), [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md)
- Luồng liên quan: [L07 Phát nhận sự kiện](L07-phat-nhan-su-kien.md), [L09 Dữ liệu chủ và chất lượng](L09-du-lieu-chu-va-chat-luong.md), [L14 Báo cáo chỉ tiêu](L14-bao-cao-chi-tieu.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
