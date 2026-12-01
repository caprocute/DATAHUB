---
trang: luong/L13
ten: Di trú từ hệ cũ chạy song song (strangler)
phan_he: PH-18 (dh-migrate), PH-01, PH-02, PH-03, PH-07, PH-10 (cùng PH-04, PH-19, PH-14 là đích hoặc bên song song)
nguon: D02-06 §6.8, D03-02-PH18 §4.22 §4.23 §5.13 §5.14 §5.15, D02-03-PH18 nhóm I (FR-18-059…068, ADR-183), FR-01-048, FR-02-061, FR-03-059, FR-07-051, FR-10-072…076, FR-19-065…068, FR-14-055
cap_nhat: 2026-12-01
---

# L13 · Di trú từ hệ cũ chạy song song (strangler)

> Trang điều hướng. Nguồn sự thật: D02-06 §6.8 (DFD mức 2), D03-02-PH18 (SDD, mục 4.22 và 4.23), D02-03-PH18 (FRS, nhóm I, khung di trú ADR-183). Hệ cũ là LGSP cũ gồm Hub (sự kiện, Pulsar), APIM, Bus (Camel XML), Danh mục Aita và PayGov (mã `LGC-*` trong FRS từng phân hệ). Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Tỉnh quyết định chuyển từ LGSP cũ sang Datahub theo từng nhóm dịch vụ: khai báo nguồn hệ cũ chỉ đọc, lập kế hoạch, chạy thử, chạy thật, chạy song song, cắt chuyển.

**Kết quả mong đợi.**
1. Dữ liệu cấu hình và lịch sử của hệ cũ nằm ở phân hệ đích của Datahub, nhập qua **API nhập của chính phân hệ đó**, lũy đẳng, không bản trùng (NFR-18-014), có báo cáo đối chiếu số lượng và tổng kiểm tra cho 100% loại đối tượng (NFR-18-013 đo thông lượng ≥ 300 bản ghi/giây).
2. Thông tin xác thực của hệ cũ **không bao giờ** vào Datahub (BR-18-042, ADR-183); mỗi mục bị bỏ có dấu "cấp lại".
3. Giai đoạn song song: hệ cũ vẫn phục vụ thật, Datahub chạy trên lưu lượng nhân bản, so tỷ lệ khớp; cắt chuyển từng nhóm có bốn mắt và quay lui trong 15 phút (NFR-18-015).

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| `ROLE-TENANT_ADMIN` | Đề nghị chạy thật, đề nghị cắt chuyển, xác nhận mục kiểm tay |
| `ROLE-PLATFORM_ADMIN` | Duyệt chạy thật (người thứ hai), duyệt cắt chuyển khi tenant có một quản trị viên |
| `ROLE-TENANT_OPERATOR` | Theo dõi lần chạy, sửa hoặc đánh dấu bản ghi lỗi, theo dõi tỷ lệ khớp |
| `ROLE-INTEGRATION_ENGINEER`, `ROLE-SERVICE_OWNER` | Rà bản nháp luồng, API, topic được nhập; kích hoạt qua quy trình duyệt của đích |
| Cán bộ đầu mối HTTT | Nhận yêu cầu cấp lại thông tin xác thực, hoàn tất kết nạp lại |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-18 Vận hành](../01-mien/bc/PH18-van-hanh.md) | Chủ luồng: nguồn, kế hoạch, lần chạy (`dh-migrate`, Spring Batch), đối chiếu, nhóm song song, cắt chuyển, quay lui |
| [PH-07 Danh mục](../01-mien/bc/PH07-danh-muc.md) | Đích của danh mục Aita (EAV), `origin = MIGRATION` |
| [PH-01 Kết nạp HTTT](../01-mien/bc/PH01-ket-nap-httt.md) | Đích của HTTT, application: hồ sơ `DRAFT`, không tự `ACTIVE` |
| [PH-02 Danh mục dịch vụ](../01-mien/bc/PH02-danh-muc-dich-vu.md), [PH-03 Cổng API](../01-mien/bc/PH03-cong-api.md) | Đích của API, plan, subscription của APIM; PH-03 đổi trọng số tuyến, nhân bản lưu lượng |
| [PH-10 Sự kiện](../01-mien/bc/PH10-su-kien.md) | Đích của topic, publisher, subscriber; cầu nối Pulsar–Kafka, chuyển hẳn, quay lui |
| [PH-04 Tích hợp](../01-mien/bc/PH04-tich-hop.md), [PH-19 Thanh toán](../01-mien/bc/PH19-thanh-toan.md), [PH-14 Kết nối quốc gia](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Đích luồng Camel XML (nháp), giao dịch PayGov lịch sử, chạy song song kết nối NGSP |

**Đối tượng hệ cũ và mã LGC.**

| Thứ tự | Loại đối tượng hệ cũ | Đích, cách nhập | Mã truy vết hệ cũ |
|---|---|---|---|
| 1 | Danh mục dùng chung Aita (EAV) | PH-07: `API-07-002`, `API-07-033`, `API-07-036`, `API-07-020` (FR-07-051) | LGC-DMDC-001 |
| 2 | HTTT, application, publisher, subscriber | PH-01: `API-01-080`, `API-01-082` (hồ sơ `DRAFT`, bỏ bí mật; FR-01-048) | LGC-HUB-010, LGC-HUB-011 |
| 3 | API, plan, subscription của APIM | PH-02: `API-02-085`, `API-02-086` (FR-02-061); PH-03: `API-03-091`, `API-03-093` (FR-03-059) | LGC-APIM-* (nhóm trong FRS PH-02, PH-03) |
| 4 | Topic, publication, subscription của Hub | PH-10: `API-10-075` nhập kiểm kê Pulsar, `API-10-111` áp dụng (FR-10-072) | LGC-HUB-008, LGC-HUB-009, LGC-HUB-012, LGC-HUB-013 |
| 5 | Luồng Camel XML của Bus | PH-04 ở trạng thái nháp (nhóm G của FRS-04) | LGC-BUS-* (cấu hình), LGC-BUS-037 (xử lý lỗi, thay bằng PH-18) |
| 6 | Danh mục và giao dịch thanh toán lịch sử | PH-19: `API-19-089` `migration-runs` (FR-19-065…068) | LGC-PAY-001 |

**Đợt phát hành.** Khung di trú thuộc PH-18 (D04-03 lane MIG). Cầu nối PH-10 và chế độ định tuyến PH-19 đi theo đợt của từng phân hệ; cắt chuyển sau khi các đích đã `ACTIVE`.

**NFR then chốt.** Chạy lại 3 lần liên tiếp không sinh bản trùng (NFR-18-014); quay lui cắt chuyển ≤ 15 phút (NFR-18-015); không ghi thẳng schema đích (BR-18-040).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    actor TA as ROLE-TENANT_ADMIN
    actor PA as Người duyệt thứ hai
    participant P18 as PH-18 migration
    participant JOB as Job dh-migrate
    participant OLD as LGSP cũ (IF-07)
    participant DST as API nhập của PH-07, 01, 02, 10, 19
    participant GW as PH-03 APISIX
    participant BR as PH-10 cầu nối Pulsar Kafka
    TA->>P18: API-18-157 nguồn, API-18-160 kế hoạch, API-18-163 mark-ready
    TA->>P18: API-18-164 DRY_RUN
    P18->>JOB: Job không ghi, DryRunWriter
    TA->>P18: API-18-164 REAL
    PA->>P18: API-18-167 approve, bốn mắt
    P18->>JOB: Job REAL theo thứ tự phụ thuộc
    loop mỗi khối bản ghi
        JOB->>OLD: đọc chỉ đọc JDBC
        JOB->>JOB: chuyển đổi, loại thông tin xác thực
        JOB->>DST: nhập lô, khóa legacySystem objectType legacyKey, cờ migration
        DST-->>JOB: kết quả từng bản ghi, băm chuẩn tắc
    end
    JOB->>P18: số lượng, tổng kiểm tra, EVT-18-25, EVT-18-26
    P18->>BR: API-10-113 cầu nối, theo dõi EVT-10-16
    GW->>OLD: lưu lượng thật tới hệ cũ
    GW->>P18: API-18-176 mẫu băm phản hồi cũ và Datahub
    P18->>P18: tỷ lệ khớp, SHADOW_OK sau 24 giờ đạt ngưỡng
    TA->>P18: API-18-185 xác nhận mục kiểm tay
    TA->>P18: API-18-175 REQUEST cắt chuyển
    PA->>P18: API-18-175 duyệt
    P18->>GW: đổi trọng số tuyến sang Datahub
    P18->>BR: API-10-078 chuyển hẳn, EVT-10-15
    P18-->>TA: EVT-18-27 CUT_OVER, hạn quay lui 15 phút
```

Sơ đồ cho thấy Datahub không bao giờ ghi thẳng vào schema đích, người dùng luôn nhận phản hồi của hệ cũ cho tới khi cắt chuyển, và thông tin xác thực bị loại ngay trong bước chuyển đổi.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 1. Khai báo nguồn | PH-18 | `API-18-157` POST `/legacy-sources`, `API-18-158` `:test-connection` (FR-18-059) | JDBC chỉ đọc, thông tin kết nối là tham chiếu OpenBao `kv/dh/{tenant}/migration/{nguồn}` | BR-18-040 tài khoản chỉ `SELECT`, `ReadOnlyProbe` kiểm quyền | ERR-18-062 không kết nối được hoặc có quyền ghi; ERR-18-070 thông tin kết nối không phải tham chiếu bí mật |
| 2. Lập kế hoạch | PH-18 | `API-18-160` tạo, `API-18-162` ghi mục, `API-18-163` `:mark-ready` (FR-18-060) | Mục: loại đối tượng, bộ chuyển, phân hệ đích, thứ tự Kahn | BR-18-039 một tenant một tác vụ nặng cùng lúc | ERR-18-063 vòng phụ thuộc hoặc thiếu tiền đề |
| 3. Chạy thử | PH-18 | `API-18-164` loại `DRY_RUN` (FR-18-061) | `DryRunWriter` không ghi, đo số bản ghi chuyển được, bị từ chối | Chạy thử không ghi (D02-06 §6.8) | Lỗi đọc nguồn: ERR-18-117 vào kết quả mục |
| 4. Duyệt chạy thật | PH-18 | `API-18-164` loại `REAL` → `PENDING_APPROVAL`, `API-18-167` approve, `API-18-168` reject (FR-18-062) | Lần chạy `QUEUED` sau duyệt | BR-18-041 cần chạy thử thành công trong `18.migration.dry-run-valid-days` (7 ngày) và bốn mắt | ERR-18-064 chưa có chạy thử gần đây; ERR-18-065 kế hoạch chưa `READY`; ERR-18-051 đang đóng băng; ERR-18-057 có tác vụ nặng khác; ERR-18-005 người duyệt trùng người đề nghị |
| 5. Đọc, chuyển đổi, loại xác thực | PH-18 `dh-migrate` | Spring Batch: `LegacyItemReader`, `ObjectConverter`, `CredentialStripper` | Bản ghi chuẩn trong bộ nhớ Job; `credential_reissue_marker` | BR-18-042 không di trú thông tin xác thực; ADR-183; không ghi tệp trung gian chứa CN ra đĩa không mã hóa | ERR-18-117 không đọc được nguồn |
| 6. Nhập vào đích | PH-07, 01, 02, 03, 10, 04, 19 | API nhập của từng đích với scope `ops:migration-import` (bảng mục 1) | Khóa lũy đẳng `legacySystem:objectType:legacyKey`; cờ `migration = true` | BR-18-040 chỉ qua API nhập; BR-18-043 không phát sự kiện nghiệp vụ hàng loạt; BR-01-033 HTTT vào `DRAFT`; BR-02-036 đăng ký nhập ở `SUSPENDED`; BR-10-032 đối tượng không vào `ACTIVE` trực tiếp; BR-07-027 phiên bản `MIGRATION` được hồi tố; D02-06: giao dịch PayGov lịch sử mang nguồn `MIGRATION`, không phát webhook lại | ERR-18-069 đích không nhận lô thì lần chạy tạm dừng và tự thử lại; lỗi nghiệp vụ của đích vào `migration_error_record` |
| 7. Xử lý lỗi, chạy lại | PH-18 | `API-18-182` PATCH `/migration-runs/{runId}/errors`, `API-18-164` chạy lại chỉ bản ghi lỗi (FR-18-063) | `FIXED_AT_SOURCE` hoặc bỏ qua có lý do | NFR-18-014 chạy lại không bản trùng | Mỗi bản ghi lỗi giữ mã lỗi của đích |
| 8. Đối chiếu | PH-18 | `ReconciliationService`, báo cáo `API-18-171` (FR-18-064, 065) | Đọc, chuyển được, ghi được, từ chối, bỏ qua, tổng kiểm tra RFC 8785 mô-đun 2^64 | BR-18-041 mọi chênh lệch giải trình trước cắt chuyển; D02-06: báo cáo chỉ số lượng và tổng kiểm tra, không giá trị | ERR-18-120 lệch thì mục `MISMATCH` |
| 9. Thông báo cấp lại | PH-18 → PH-01, PH-03, PH-10 | `EVT-18-25` run-completed, `EVT-18-26` credential-reissue-required | Danh sách HTTT cần cấp lại khóa, client | BR-10-034, BR-14-034 khóa cũ không di trú, sau cắt chuyển xác nhận đã thu hồi | Mở lại kết nạp ở PH-01 (xem [L02](L02-ket-nap-httt.md)) |
| 10. Cầu nối sự kiện | PH-10 | `API-10-113` đề nghị cầu nối, `API-10-114` dừng, `API-10-115` chạy lại; `EVT-10-16` bridge.state-changed (FR-10-073, 074) | Bản tin Pulsar thành CloudEvents trên Kafka, Subscription Failover riêng | BR-10-033 cầu nối có hạn dùng, không hai cầu nối ngược chiều cùng cặp topic; chống trùng theo `id` | Cầu nối dừng: PH-18 hiện trạng thái, `BridgeEventListener` cập nhật nhóm |
| 11. Song song, đối soát bóng | PH-03, PH-18 | PH-03 `proxy-mirror` mẫu `tpl-migration-shadow`; `API-18-176` nhận mẫu băm; `ShadowComparator` (FR-18-066, 067); PH-14 `API-14-072`, `API-14-089`; PH-19 `API-19-047` chế độ `SHADOW` | `shadow_comparison_sample` chỉ băm, ghép cặp theo mã yêu cầu trong 5 phút | BR-14-033 song song chỉ cho thao tác đọc, khác biệt chỉ cảnh báo; BR-19-034 `SHADOW` không gọi NCC, `is_shadow` loại khỏi báo cáo, hạn mức, đối soát | ERR-18-121 mẫu lệch; `UNPAIRED` không tính mẫu số |
| 12. Đủ điều kiện cắt chuyển | PH-18 | `API-18-185` xác nhận mục kiểm tay; `CutoverChecklistEvaluator` | 4 mục: DLQ nhóm rỗng, tỷ lệ khớp ≥ `18.migration.parallel.match-threshold-percent` (99,5%) liên tục 24 giờ, không còn dấu cấp lại mở, `MISMATCH` đã giải trình | BR-18-044 bốn mắt, không trong cửa sổ đóng băng | ERR-18-066 tỷ lệ khớp chưa đạt; ERR-18-067 danh sách chưa đạt |
| 13. Cắt chuyển | PH-18, PH-03, PH-10 | `API-18-175` `:transition` (`REQUEST`, duyệt, `PARTIAL_CUTOVER`, `CUT_OVER`); `API-10-078` chuyển hẳn; `EVT-10-15`; `EVT-18-27` (FR-18-068) | Trọng số tuyến PH-03, `cutover_log` chỉ thêm | BR-18-044; một phần theo trọng số hoặc toàn phần | ERR-18-051 đóng băng |
| 14. Quay lui | PH-18, PH-03, PH-10 | `API-18-175` rollback, `API-10-116` quay lui ánh xạ | Trả trọng số về hệ cũ, trả cầu nối | Một người có quyền là đủ, trong `18.migration.rollback-window` (15 phút theo NFR-18-015) | ERR-18-068 quá cửa sổ; `RollbackWatchdog` quá 5 phút chưa xác nhận thì mở sự cố `SEV1` |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Một Job batch có kiểm soát trong PH-18, ghi vào nhiều đích qua API nhập của từng đích; không có giao dịch xuyên đích. Tính nhất quán đến từ: (a) khóa lũy đẳng `legacySystem:objectType:legacyKey`, (b) thứ tự phụ thuộc (danh mục → HTTT → API → topic → luồng → giao dịch), (c) đối chiếu số lượng và tổng kiểm tra tính độc lập hai phía, (d) cắt chuyển theo nhóm có quay lui. Đây là "saga" ở mức quy trình vận hành: bù trừ là chạy lại lũy đẳng và quay lui trọng số, không phải xóa hàng loạt.

**Outbox, idempotency.**
- API nhập của đích nhận `Idempotency-Key` hoặc khóa nghiệp vụ lũy đẳng (BR-18-049); chạy lại cả lần chạy thật 3 lần không tạo bản trùng.
- Cờ `migration = true` làm đích **không** phát sự kiện nghiệp vụ hàng loạt (BR-18-043); PH-18 chỉ phát `EVT-18-25`, `EVT-18-26`, `EVT-18-27` qua outbox cùng giao dịch.
- Cầu nối Pulsar–Kafka chống trùng theo `id` CloudEvents; consumer vẫn idempotent (BR-10-009).

**Điểm hỏng và bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| Pod Job chết giữa chừng | Lần chạy dở | `backoffLimit` bằng 0 và tự không chạy lại để tránh áp hai lần; người vận hành tạo lần chạy mới chỉ với bản ghi chưa xong, lũy đẳng ở đích bảo đảm không trùng |
| Đích không nhận lô (ERR-18-069) | Chuỗi nhập dừng | Lần chạy tạm dừng và tự thử lại sau số phút cấu hình; phần đã ghi được giữ vì lũy đẳng |
| Bản ghi hệ cũ không hợp lệ | Bị đích từ chối | Vào `migration_error_record`; sửa tại nguồn hoặc đánh dấu bỏ qua có lý do; chạy lại chỉ bản ghi lỗi |
| Đối chiếu lệch | Số lượng hoặc tổng kiểm tra khác | Mục `MISMATCH` (ERR-18-120), chặn cắt chuyển cho tới khi giải trình hoặc nhập lại |
| Có thông tin xác thực trong kết quả | Rò bí mật | Kiểm quét kết quả (D02-06 §6.8 điểm 1); `CredentialStripper` loại theo danh sách từng bộ chuyển; nếu quét thấy thì dừng và cô lập lần chạy |
| Datahub trả khác hệ cũ trong giai đoạn song song | Tỷ lệ khớp thấp | Nhóm về `PARALLEL`, không cắt chuyển; lệch đã biết thì đổi bộ quy tắc chuẩn hóa so sánh `API-18-184` (mẫu 7 ngày được tính lại) |
| Sau cắt chuyển phát hiện lỗi | Dịch vụ sai | Quay lui trong 15 phút: trả trọng số tuyến về hệ cũ, trả cầu nối, ghi `cutover_log`, nhóm `ROLLED_BACK` rồi `PARALLEL`; quá cửa sổ thì dùng runbook đổi tuyến bằng GitOps |
| PH-03 không xác nhận quay lui | Lưu lượng chưa về hệ cũ | `RollbackWatchdog` mỗi 10 giây, quá 5 phút mở sự cố `SEV1` |
| Chuyển thanh toán lệch | Tiền lệch giữa hai hệ | PH-19 chế độ `SHADOW` tối thiểu số ngày cấu hình (mặc định 7), đối chiếu `FR-19-068` đạt 0 bản ghi lệch chưa giải thích mới được `DATAHUB`; quay lui `DATAHUB → LEGACY` trong 30 ngày, giao dịch dở xử lý ở hệ đã tạo ra nó (BR-19-034) |

**Thời gian.** Chạy thử có giá trị `18.migration.dry-run-valid-days` (7 ngày); khối `18.migration.batch-size` (500); mẫu bóng tỷ lệ `18.migration.shadow.sample-percent` (giả định 5%); `SHADOW_OK` sau tỷ lệ khớp liên tục 24 giờ; cầu nối có hạn dùng và cảnh báo khi còn ≤ 7 ngày mà nhóm chưa `CUT_OVER`; quay lui ≤ 15 phút.

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. D02-06 §6.8 vẽ cầu nối Pulsar–Kafka (6.8.5) như một tiến trình của `dh-migrate`, trong khi FRS PH-10 (FR-10-073, 074) giao cầu nối cho PH-10 và PH-18 chỉ theo dõi, điều khiển cắt chuyển (FR-18-066). Triển khai theo FRS: PH-10 sở hữu cầu nối.
2. Hai cơ chế cắt chuyển đồng thời: PH-18 điều khiển nhóm dịch vụ bằng trọng số PH-03 và quay lui 15 phút (FR-18-068); PH-19 có chế độ định tuyến riêng theo đối tác và quay lui 30 ngày (FR-19-066, BR-19-034). Cần rõ ràng: thanh toán dùng chế độ của PH-19, các nhóm khác dùng PH-18; không để hai cơ chế cùng điều khiển một đối tác.
3. D02-06 §6.8 ghi "luồng XML" đi tới phân hệ đích DS-01, 02, 03, 06 nhưng không liệt kê PH-04, PH-10 trong khung kho đích; SDD PH-18 §4.22 lại có PH-04, PH-10, PH-19. SDD đầy đủ hơn, theo SDD.
4. FRS PH-18 (bảng thứ tự di trú) ghi PH-03 nhận APIM qua FR-03-059 với tên nhập "gateway cũ", còn SDD PH-18 gộp APIM vào PH-02 và PH-03 cùng bộ chuyển. Hai đội PH-02 và PH-03 cần thống nhất ai nhận bản nháp trước.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Kế hoạch, nguồn, lần chạy thuộc một tenant (từ token `ROLE-TENANT_ADMIN`); Job chạy với `SET LOCAL app.tenant_id`; API nhập của đích nhận tenant từ token dịch vụ, không từ nội dung bản ghi (BR-18-047). Chuyển nhiều tenant (sáp nhập) là luồng riêng do PH-20 điều phối (BR-18-045), không thuộc trang này.
- **Cách ly.** RLS ở `ph18_ops` và ở mọi đích; bucket, khóa OpenBao `kv/dh/{tenant}/migration/{nguồn}` theo tenant; tên topic, subject, subscription của hệ cũ được ánh xạ thêm tiền tố tenant khi vào Datahub (BR-10-001); một nhóm song song chỉ thấy tuyến của tenant mình.
- **Nhóm dữ liệu (D02-06 §6.8).** Bản ghi cũ (6.8-a) là CN1, TC, BM (khóa, mật khẩu, API key của HTTT); bản ghi chuẩn (6.8-b, d) là CN1, TC; quyết định chạy thật là NB; báo cáo đối chiếu (6.8-e) là NB chỉ số lượng và tổng kiểm tra; sự kiện giai đoạn song song theo hợp đồng.
- **Biện pháp SEC.** Tài khoản JDBC chỉ đọc, kết nối TLS nếu nguồn hỗ trợ, trong mạng quản trị; bí mật chỉ là tham chiếu OpenBao (ERR-18-070); dữ liệu chuẩn hóa chỉ trong bộ nhớ Job; API nhập áp RLS và kiểm tra nghiệp vụ của đích; mẫu bóng chỉ lưu băm, không lưu phản hồi; không mang `STATE_SECRET`.
- **Ghi kiểm toán.** Mọi thao tác ghi vận hành, duyệt chạy thật, cắt chuyển, quay lui ghi kiểm toán PH-13 trước khi có hiệu lực (trừ hủy, tạm dừng, quay lui khẩn ghi trễ qua outbox, BR-18-046); `migration_reconciliation` và `cutover_log` chỉ thêm.

## 6. Kịch bản chấp nhận

```gherkin
@L13 @FR-18-062 @BR-18-041
Kịch bản: Chạy thật chỉ sau chạy thử và bốn mắt
  Điều kiện tenant "T68" có kế hoạch "KH-1" READY với 3 loại đối tượng
  Khi quản trị "A" tạo lần chạy REAL khi chưa có DRY_RUN gần đây
  Thì nhận ERR-18-064
  Khi có DRY_RUN SUCCEEDED trong 7 ngày và "A" đề nghị chạy thật
  Thì lần chạy PENDING_APPROVAL
  Khi chính "A" gọi API-18-167 approve
  Thì nhận ERR-18-005
  Khi người duyệt "B" duyệt
  Thì lần chạy QUEUED rồi RUNNING theo thứ tự danh mục, HTTT, API

@L13 @FR-18-059 @BR-18-040
Kịch bản: Nguồn hệ cũ có quyền ghi bị từ chối
  Điều kiện tài khoản JDBC của nguồn "LGSP-CU" có quyền UPDATE trên một bảng
  Khi gọi API-18-158 test-connection
  Thì ReadOnlyProbe trả ERR-18-062 và nguồn không được dùng cho kế hoạch
  Và thông tin kết nối nhập mật khẩu trực tiếp bị ERR-18-070

@L13 @FR-18-062 @BR-18-042 @BR-18-043
Kịch bản: Thông tin xác thực không bao giờ vào Datahub và đích không phát sự kiện hàng loạt
  Điều kiện bảng HTTT hệ cũ có cột mật khẩu và API key
  Khi lần chạy thật nhập HTTT vào PH-01 qua API-01-080
  Thì hồ sơ vào DRAFT, không có trường mật khẩu hay khóa nào ở PH-01, PH-02, PH-03, PH-10 hoặc nhật ký
  Và có credential_reissue_marker và EVT-18-26 cho từng HTTT
  Và PH-01 không phát hàng loạt sự kiện trạng thái HTTT do cờ migration
  Và đăng ký API nhập ở PH-02 ở trạng thái SUSPENDED cho tới khi HTTT có định danh máy mới (BR-02-036)

@L13 @FR-18-063 @NFR-18-014
Kịch bản: Hỏng giữa chừng rồi chạy lại, không bản trùng
  Điều kiện lần chạy thật nhập 100.000 danh mục, PH-07 trả 503 sau khối thứ 120
  Thì lần chạy tạm dừng với ERR-18-069 và tự thử lại sau số phút cấu hình
  Khi pod Job chết trước khi thử lại
  Thì người vận hành tạo lần chạy mới chỉ với bản ghi chưa xong
  Và số bản ghi ở PH-07 đúng 100.000, không bản trùng nhờ khóa legacySystem:objectType:legacyKey
  Khi chạy lại toàn bộ lần chạy thật lần nữa
  Thì số bản ghi đích không đổi

@L13 @FR-18-064 @BR-18-041
Kịch bản: Đối chiếu lệch chặn cắt chuyển
  Điều kiện nguồn có 52.311 bản ghi danh mục, đích ghi 52.310
  Thì ReconciliationService ghi mục MISMATCH (ERR-18-120) và báo cáo API-18-171 chỉ có số lượng, tổng kiểm tra, không giá trị
  Khi quản trị gọi API-18-175 REQUEST cắt chuyển nhóm có danh mục này
  Thì nhận ERR-18-067 vì còn mục đối chiếu chưa giải trình

@L13 @FR-18-067 @BR-14-033
Kịch bản: Song song, hệ cũ vẫn phục vụ thật và tỷ lệ khớp quyết định SHADOW_OK
  Điều kiện nhóm "NHOM-HOTICH" PARALLEL, PH-03 nhân bản 5 phần trăm lưu lượng GET
  Khi HTTT gọi API
  Thì HTTT luôn nhận phản hồi của hệ cũ
  Và PH-18 chỉ nhận băm hai phản hồi theo mã yêu cầu qua API-18-176, mẫu thiếu một nửa tính UNPAIRED
  Khi tỷ lệ khớp đạt 99,5 phần trăm liên tục 24 giờ
  Thì nhóm chuyển SHADOW_OK
  Khi tỷ lệ rơi dưới ngưỡng
  Thì nhóm trở về PARALLEL và API-18-175 trả ERR-18-066

@L13 @FR-18-068 @BR-18-044 @NFR-18-015
Kịch bản: Cắt chuyển bốn mắt và quay lui trong 15 phút
  Điều kiện nhóm SHADOW_OK, DLQ của nhóm rỗng, không còn dấu cấp lại, mọi MISMATCH đã giải trình
  Khi TA đề nghị và TA khác duyệt cắt chuyển ngoài cửa sổ đóng băng
  Thì PH-03 đổi trọng số tuyến sang Datahub, PH-10 chuyển hẳn ánh xạ, nhóm CUT_OVER và EVT-18-27 được phát
  Khi 8 phút sau một người có quyền quay lui
  Thì trọng số về hệ cũ, cầu nối PH-10 được trả, cutover_log ghi thêm dòng, nhóm về PARALLEL
  Khi quay lui sau 20 phút
  Thì nhận ERR-18-068 và phải dùng runbook GitOps

@L13 @BR-19-034
Kịch bản: Thanh toán chuyển chế độ SHADOW rồi DATAHUB có đối chiếu, không phát lại webhook lịch sử
  Điều kiện đối tác "DT-DVC" ở chế độ LEGACY và đã nhập giao dịch lịch sử nguồn MIGRATION
  Thì PH-19 không gửi webhook cho giao dịch lịch sử
  Khi chuyển SHADOW, PH-19 ghi giao dịch is_shadow là đúng, không gọi PayGov
  Và khi FR-19-068 đối chiếu còn bản ghi lệch chưa giải thích
  Thì chuyển sang DATAHUB bị từ chối
  Khi đã 7 ngày SHADOW liên tiếp đạt 0 lệch và không còn phiên đối soát mở
  Thì được chuyển DATAHUB và có thể quay lui trong 30 ngày

@L13 @BR-18-047 @BR-10-001 @BR-18-040
Kịch bản: Cách ly tenant khi di trú nhiều tỉnh cùng hệ cũ
  Điều kiện hai tenant "T68" và "T91" cùng nhập từ một LGSP cũ nhưng nguồn và kế hoạch riêng
  Khi lần chạy của T68 nhập topic hệ cũ "hotich.created"
  Thì topic ở Datahub là "t68.*" và không xuất hiện ở "t91.*"
  Khi người vận hành T91 gọi API-18-164 hoặc xem kết quả lần chạy của T68
  Thì nhận lỗi như không tồn tại
  Và khi T91 đề nghị chạy thật trong lúc T68 đang chạy thật, hai lần chạy không chặn nhau vì tác vụ nặng tính theo tenant (BR-18-039)
  Và API nhập của đích từ chối bản ghi mang tenant khác trong nội dung
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| `dh-migrate` → PH-07, PH-01, PH-02, PH-03, PH-10, PH-19 (API nhập) | `API-07-033`, `API-07-036`, `API-01-080`, `API-01-082`, `API-02-085`, `API-02-086`, `API-03-091`, `API-03-093`, `API-10-075`, `API-10-111`, `API-19-089` (scope `ops:migration-import`, cờ `migration`) | Pact (rủi ro cao), Pact Broker `can-i-deploy`, Spectral, oasdiff | Mỗi đội đích giữ hợp đồng; đội PH-18 giữ pact bên dùng |
| `dh-migrate` → hệ cũ | JDBC chỉ đọc (IF-07), lược đồ Aita, APIM, Hub, PayGov | Testcontainers dựng CSDL hệ cũ mẫu, WireMock cho API hệ cũ | Đội PH-18, lane MIG |
| PH-18 → PH-03 (đổi trọng số, nhân bản) | Mẫu tuyến `tpl-migration-shadow`, cấu hình trọng số | Kiểm thử cấu hình APISIX, Testcontainers | Đội PH-03 |
| PH-18 ↔ PH-10 (cầu nối) | `API-10-113`…`API-10-116`, `EVT-10-15`, `EVT-10-16` | Pact, Apicurio BACKWARD, Testcontainers Pulsar và Kafka | Đội PH-10 |
| PH-18 → Kafka | `asyncapi-ops.yaml`: `EVT-18-25`, `EVT-18-26`, `EVT-18-27` | Apicurio BACKWARD | Đội PH-18 |
| PH-14 ↔ NGSP cũ | `API-14-072`, `API-14-089`, `API-14-074` | Microcks, WireMock giả lập NGSP | Đội PH-14 |
| Ranh giới | `dh-migrate` không ghi thẳng schema đích (BR-18-040) | ArchUnit, kiểm thử quyền DB (role chỉ gọi API), quét kết quả không có trường thông tin xác thực | Đội PH-18, ATTT |

Cổng CI-1…9 (D04-02), RG-1…5 (D05-01). Kiểm thử "tương đương hệ cũ" của từng phân hệ (ví dụ `uat-tuong-duong-aita.feature` của PH-07) là bằng chứng bổ sung trước cắt chuyển.

## 8. Nguồn và trang liên quan

- [D02-06 §6.8](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 2 di trú từ hệ cũ
- [D03-02-PH18 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH18-sdd-van-hanh.md) §4.22, §4.23, §5.13, §5.14, §5.15
- [D02-03-PH18 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH18-frs-van-hanh.md) nhóm I; [D02-03-PH10 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH10-frs-su-kien.md) FR-10-072…076; [D02-03-PH19 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH19-frs-thanh-toan.md) FR-19-065…068
- Trang bc: [PH-18](../01-mien/bc/PH18-van-hanh.md), [PH-01](../01-mien/bc/PH01-ket-nap-httt.md), [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md), [PH-03](../01-mien/bc/PH03-cong-api.md), [PH-07](../01-mien/bc/PH07-danh-muc.md), [PH-10](../01-mien/bc/PH10-su-kien.md)
- Luồng liên quan: [L02 Kết nạp HTTT](L02-ket-nap-httt.md), [L08 Đồng bộ danh mục](L08-dong-bo-danh-muc.md), [L10 Thanh toán, đối soát](L10-thanh-toan-doi-soat.md), [L11 Xử lý bản tin lỗi](L11-xu-ly-ban-tin-loi.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
