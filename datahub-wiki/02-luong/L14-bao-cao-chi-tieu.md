---
trang: luong/L14
ten: Báo cáo chỉ tiêu chuyển đổi số và nộp lên hệ quốc gia
phan_he: PH-16 (cùng PH-01, PH-02, PH-04, PH-05, PH-07, PH-08, PH-10, PH-13, PH-14, PH-19, PH-20 là nguồn số liệu, PH-18 nhận việc duyệt)
nguon: D03-02-PH16 §4.3 §4.7 §4.8 §4.9 §4.12 §4.14 §5.1 §5.2 §5.3 §5.4 §5.5 §5.6 §5.7, D02-03-PH16 (FR-16-009…030, 044, 048, 051, 053, BR-16-001…035), D02-06 §4.4 (DFD mức 1 PH-16), D03-04-PH16
cap_nhat: 2026-12-01
---

# L14 · Báo cáo chỉ tiêu chuyển đổi số và nộp lên hệ quốc gia

> Trang điều hướng. Nguồn sự thật: D03-02-PH16 (SDD, mục 5.1 đến 5.7), D02-03-PH16 (FRS), D03-04-PH16 (API). D02-06 chỉ có DFD mức 1 cho PH-16 (mục 4.4, luồng "chỉ tiêu tổng hợp · NB" vào `ph16` ở DS-04), nên trình tự dưới đây tổng hợp từ SDD. Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi

**Kích hoạt.** Hết tháng, quý hoặc năm, UBND tỉnh và các sở cần biết kết nối và chia sẻ dữ liệu của tỉnh đang ở đâu so với mục tiêu: PH-16 thu số liệu từ nhiều phân hệ, tính chỉ tiêu KPI-01…18 và các chỉ tiêu mẫu `COMMON`, lập báo cáo, duyệt bốn mắt, công bố bất biến và nộp lên hệ quốc gia qua PH-14. Song song, PH-16 giữ sổ kiến trúc: thành phần HTTT, API, luồng, topic tự đăng ký từ sự kiện, đánh giá tuân thủ và nộp lên hệ quốc gia.

**Kết quả mong đợi.**
1. Mọi giá trị `AUTO` truy được về quan sát có `sourceRef`; mọi số tay truy được về bản nhập `ACCEPTED` có bằng chứng (BR-16-001).
2. Thiếu nguồn vẫn ra phần còn lại, gắn `PARTIAL` hoặc `NO_DATA`, không nội suy, không điền 0 (BR-16-007).
3. Báo cáo `PUBLISHED` là PDF ký số kèm `contentHash` SHA-256, lưu WORM tối thiểu 10 năm, không sửa, chỉ đính chính bằng phiên bản mới (BR-16-009, BR-16-010).
4. Gói quốc gia chỉ đi qua PH-14, nộp đúng một lần, có biên nhận, nhật ký nộp chỉ thêm (BR-16-021, BR-16-022).

**Tác nhân.**

| Vai | Việc trong luồng |
|---|---|
| `ROLE-TENANT_OPERATOR` (TO) | Chạy tổng hợp, lập bản nháp, viết thuyết minh, gửi duyệt |
| `ROLE-TENANT_ADMIN` (TA) | Duyệt, công bố, chốt và mở lại kỳ, lập và gửi gói quốc gia |
| `ROLE-DATA_STEWARD` (DS), `ROLE-SECURITY_OFFICER` (SO) | Nhập và xác nhận số tay (KPI-10, KPI-08, KPI-09), xác nhận đánh giá tuân thủ |
| Người xem (VW) | Chỉ thấy báo cáo đã công bố và bảng điều khiển |
| Phân hệ nguồn | PH-01, 02, 04, 05, 07, 08, 10, 13, 14, 19, 20 phát sự kiện hoặc cung cấp API chỉ số |

**Bounded context tham gia.**

| Trang bc | Vai |
|---|---|
| [PH-16 Báo cáo chỉ tiêu](../01-mien/bc/PH16-bao-cao-chi-tieu.md) | Chủ luồng: nguồn, quan sát, kỳ, tổng hợp, báo cáo, sổ kiến trúc, gói quốc gia |
| [PH-01](../01-mien/bc/PH01-ket-nap-httt.md), [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md), [PH-04](../01-mien/bc/PH04-tich-hop.md), [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md), [PH-10](../01-mien/bc/PH10-su-kien.md) | Nguồn sự kiện của chỉ tiêu và của sổ kiến trúc (thành phần tự đăng ký) |
| [PH-07](../01-mien/bc/PH07-danh-muc.md), [PH-08](../01-mien/bc/PH08-chat-luong-du-lieu.md) | Nguồn chỉ tiêu danh mục và chất lượng dữ liệu |
| [PH-19](../01-mien/bc/PH19-thanh-toan.md), [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) | Nguồn chỉ tiêu thanh toán (KPI-13, 14) và khởi tạo tenant (KPI-12) |
| [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | Nguồn chỉ số vận hành (KPI-03, 04, 15, 16) qua `API-13-067`, nhận kiểm toán và cảnh báo nguồn `STALE` |
| [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Nhận lệnh giao gói qua outbox, gửi hệ quốc gia, trả biên nhận về `API-16-124` |
| [PH-18](../01-mien/bc/PH18-van-hanh.md) | Nhận `EVT-16-07`, `EVT-16-09`, `EVT-16-14` thành việc trong "Việc của tôi" |

**Nguồn số liệu của chỉ tiêu chính.**

| Chỉ tiêu (mã) | KPI | Nguồn, mã sự kiện hoặc API | Cách đo |
|---|---|---|---|
| `httt-ket-noi-ty-le` | KPI-01 | PH-01 `EVT-01-03`, mẫu số nhập tay lần đầu | AUTO |
| `san-sang-data-plane`, `tre-gateway-p95`, `mttd`, `mttr-muc-1` | KPI-03, 04, 15, 16 | PH-13 `API-13-067` kéo theo lịch | AUTO |
| `thoi-gian-ket-nap-httt` | KPI-05 | PH-01, PH-03 | AUTO |
| `thoi-gian-xay-luong` | KPI-06 | PH-04 `EVT-04-01` đến `EVT-04-07` | AUTO |
| `danh-muc-quan-ly-tap-trung` | KPI-10 | PH-07 `EVT-07-05` | AUTO |
| `tre-dong-bo-danh-muc-qg` | KPI-11 | PH-07 `EVT-07-09`, PH-14 `EVT-14-12` | AUTO |
| `thoi-gian-khoi-tao-tenant` | KPI-12 | PH-20 | AUTO |
| `doi-soat-tu-dong-khop`, `thoi-gian-phat-hien-lech` | KPI-13, 14 | PH-19 đối soát | AUTO |
| `bi-mat-ngoai-kho` | KPI-09 | PH-12 và OpenBao quét, SO xác nhận | MIXED |
| `ho-so-cap-do-phe-duyet`, `ket-noi-diem-diem-con-lai`, `so-giao-dien-quan-tri`, `diem-hai-long-sus` | KPI-08, 02, 17, 18 | Số tay kèm bằng chứng | MANUAL |
| `api-cong-bo`, `api-dat-sla-ty-le` | (chỉ tiêu mẫu) | PH-02 `EVT-02-05`, `EVT-02-13` | AUTO |
| `diem-chat-luong-du-lieu` | (chỉ tiêu mẫu) | PH-08 `EVT-08-14` (`t68.dq.kpi.published.v1`), đọc bù `API-08-122` | AUTO |
| `giao-dich-thanh-toan-truc-tuyen` | (chỉ tiêu mẫu) | PH-19 `EVT-19-07`, loại `isTest = true` | AUTO |

**Đợt phát hành.** PH-16 thuộc nhóm báo cáo và quản trị sau các phân hệ nguồn; gói quốc gia bật theo cờ `16.national.enabled`, mặc định tắt cho tới khi khung chỉ số quốc gia ban hành (ERR-16-046).

**NFR then chốt.** Giá trị mới hiển thị ≤ 10 phút sau khi nhận quan sát (NFR-16-002); không mất tin khi PH-16 dừng (NFR-16-012); bản công bố bất biến (NFR-16-013).

## 2. Sơ đồ trình tự

```mermaid
sequenceDiagram
    autonumber
    participant SRC as PH nguồn
    participant K as Kafka
    participant P16 as PH-16 ingest và engine
    actor TO as Cán bộ lập
    actor TA as Quản trị duyệt
    participant SIG as OpenBao ký số
    participant WORM as Kho WORM
    participant P14 as PH-14
    participant NAT as Hệ quốc gia
    participant P18 as PH-18
    SRC->>K: sự kiện chỉ số, ví dụ EVT-08-14 hoặc EVT-19-07
    K->>P16: giao bản tin
    P16->>P16: inbox khử trùng, kiểm hợp đồng nguồn, ghi quan sát
    P16->>SRC: API-16-029 kéo bù khi lỡ sự kiện
    TO->>P16: API-16-050 chạy tổng hợp kỳ
    P16->>P16: CEL theo phiên bản ACTIVE, fail-soft, trạng thái GREEN AMBER RED
    P16->>K: EVT-16-05 và EVT-16-06 qua outbox
    TA->>P16: API-16-057 chốt kỳ
    TO->>P16: API-16-065 lập bản nháp, API-16-068 giải trình
    TO->>P16: API-16-071 gửi duyệt
    P16->>P18: EVT-16-07 thành việc duyệt
    TA->>P16: API-16-072 duyệt, người thứ hai
    TA->>P16: API-16-074 công bố
    P16->>SIG: ký PDF PAdES
    P16->>WORM: ghi PDF ký và JSON, giữ 10 năm
    P16->>K: EVT-16-08 cùng giao dịch
    TA->>P16: API-16-118 lập gói, API-16-121 gửi
    P16->>P14: lệnh giao gói qua outbox kèm contentHash, EVT-16-12
    P14->>NAT: gửi theo kênh quốc gia
    NAT-->>P14: biên nhận hoặc từ chối
    P14->>P16: API-16-124 biên nhận
```

Sơ đồ cho thấy PH-16 không tự sinh số liệu thô, không gọi thẳng hệ quốc gia, và chỉ báo cáo đã duyệt bởi người thứ hai mới được ký, lưu WORM và nộp.

## 3. Các bước

| Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR) |
|---|---|---|---|---|---|
| 1. Khai báo nguồn | PH-16 | `API-16-022` POST `/sources`, `API-16-025` `:test`, hợp đồng chỉ số (FR-16-009) | Nguồn loại sự kiện Kafka, kéo API, API đẩy hoặc nhập tay; danh sách `metricCode` cho phép | BR-16-012 | ERR-16-015 cấu hình sai; ERR-16-016 thử nguồn lỗi |
| 2. Soạn chỉ tiêu | PH-16 | `API-16-002`, `API-16-008` `:validate`, `API-16-009` `:dry-run`, `API-16-011` `:submit`, `API-16-012` `:approve` (FR-16-002…005) | Công thức CEL, mục tiêu, ngưỡng ba mức, phiên bản | BR-16-002 một phiên bản `ACTIVE`; BR-16-003 người duyệt khác người soạn | ERR-16-008 CEL sai; ERR-16-009 biến chưa có nguồn; ERR-16-010 ngưỡng không đơn điệu; ERR-16-011 chưa thử tính |
| 3. Tiếp nhận quan sát | PH-16 | Tiêu thụ `EVT-01-03`, `EVT-02-05`, `EVT-02-13`, `EVT-04-07`, `EVT-07-05`, `EVT-07-09`, `EVT-08-14`, `EVT-14-12`, `EVT-19-07`; hoặc `API-16-030` POST `/ingest/observations` (FR-16-010, 012) | Quan sát: `metricCode`, giá trị tổng hợp, chiều, `periodEnd`, `idempotencyRef` | BR-16-012 idempotent theo (`sourceCode`, `idempotencyRef`); BR-16-028 không định danh cá nhân; BR-16-019 loại `isTest` và `T90…T99` | ERR-16-101 sai lược đồ hoặc lệch tenant; ERR-16-102 ngoài hợp đồng; ERR-16-103 cùng khóa khác giá trị; ERR-16-105 bản tin sai lược đồ |
| 4. Kéo bù, theo dõi độ tươi | PH-16 | `API-16-029` `:pull`, `FreshnessWatcher` mỗi 10 phút (FR-16-011, 013) | Đọc bù qua `API-13-067`, `API-08-122`, `API-02-079`, `API-02-097` | Nguồn quá `16.source.stale-hours` (mặc định 26) thì `STALE` | ERR-16-106 kéo lỗi; ERR-16-107 `STALE`; ERR-16-108 `FAILED`, cảnh báo PH-13 trong 15 phút |
| 5. Số tay | PH-16 | `API-16-032`, `API-16-035` bằng chứng, `API-16-039` `:submit`, `API-16-040` `:accept`, `API-16-041` `:reject` (FR-16-014, 015) | Giá trị, kỳ, tệp hoặc số văn bản làm bằng chứng | BR-16-005 người xác nhận khác người nhập và thuộc `confirmerRoles`; BR-16-006; BR-16-035 chỉ tiêu `MIXED` | ERR-16-018 thiếu bằng chứng; ERR-16-019 ngoài miền; ERR-16-021 đã có số `ACCEPTED`; ERR-16-059 sai vai; ERR-16-005 tự duyệt |
| 6. Tạo kỳ | PH-16 | `API-16-047` POST `/periods` hoặc `PeriodGenerator` (FR-16-017) | Mã kỳ `M-2026-10`, `Q-2026-Q3`, `Y-2026`; múi giờ `Asia/Ho_Chi_Minh` | BR-16-013 | ERR-16-024 mã sai, trùng hoặc ở tương lai |
| 7. Tổng hợp | PH-16 | `API-16-050` POST `/periods/{periodCode}/runs` hoặc lịch; `EVT-16-05`, `EVT-16-06` (FR-16-018…022) | Giá trị chỉ tiêu, dòng truy nguồn, điểm nhóm, delta, `completeness` | BR-16-007 fail-soft; BR-16-014 chọn nguồn theo `priority`; BR-16-015, 016 trạng thái và điểm; BR-16-017 `EVT-16-06` chỉ khi đổi trạng thái; BR-16-030 lần `FAILED` không ghi đè | ERR-16-109 công thức lỗi, giá trị trống; ERR-16-110 quá thời gian, giữ kết quả cũ; ERR-16-111 thiếu nguồn; ERR-16-112 số tay chờ xác nhận; ERR-16-023 đang có lần chạy |
| 8. Số trễ, tính lại | PH-16 | `RecomputeDebouncer`, run `LATE_DATA`; `API-16-055` `:recompute` (FR-16-023) | Cửa sổ gom `16.late-data.debounce-minutes` (5) | BR-16-011 kỳ `CLOSED` không tính lại | ERR-16-104 quan sát thuộc kỳ đã chốt chỉ lưu làm số trễ; ERR-16-022 kỳ đã chốt |
| 9. Chốt kỳ | PH-16 | `API-16-057` `:close`, `API-16-058` `:reopen`, `EVT-16-14` (FR-16-024) | Kỳ `CLOSED` | BR-16-011 mở lại cần TA và lý do ≥ 50 ký tự; BR-16-033 đổi ngưỡng không đổi kỳ đã chốt | ERR-16-025 chưa đủ điều kiện; ERR-16-026 còn báo cáo đang duyệt; ERR-16-007 lý do ngắn |
| 10. Lập báo cáo | PH-16 | `API-16-065` POST `/reports`, `API-16-067`, `API-16-068` giải trình, `API-16-069` `:refresh` (FR-16-026, 027) | Bản nháp từ kỳ đã tính; giải trình mọi chỉ tiêu `OFF_TRACK` và `mandatory` `PARTIAL` | BR-16-029; BR-16-008 `mandatory` `NO_DATA` thì không gửi duyệt | ERR-16-028 kỳ chưa có kết quả hoặc chưa chốt; ERR-16-029 thiếu số bắt buộc; ERR-16-030 thiếu giải trình; ERR-16-061 thiếu số ký hiệu hoặc nơi nhận |
| 11. Gửi duyệt, duyệt | PH-16, PH-18 | `API-16-071` `:submit`, `API-16-072` `:approve`, `API-16-073` `:request-changes`; `EVT-16-07`, `EVT-16-09` | Trạng thái `IN_REVIEW`, `APPROVED` | BR-16-004 người duyệt khác người lập và người gửi | ERR-16-005 vi phạm bốn mắt; ERR-16-006 sai trạng thái |
| 12. Công bố | PH-16 | `API-16-074` `:publish`, `EVT-16-08` (FR-16-029) | Ảnh chụp JSON chuẩn hóa, PDF theo thể thức NĐ 30/2020 ký PAdES, hai SHA-256, đối tượng WORM | BR-16-009, BR-16-010, BR-16-027; chuyển `PUBLISHED` chỉ khi đã có đối tượng WORM khớp băm | ERR-16-031 ký số không sẵn sàng thì giữ `APPROVED`; ERR-16-113 dựng PDF lỗi; ERR-16-114 lưu WORM lỗi |
| 13. Đính chính, rút | PH-16 | `API-16-075` `:correct`, `API-16-076` `:withdraw` (FR-16-030) | Phiên bản mới, bản cũ `SUPERSEDED` | BR-16-009 | ERR-16-032 sửa trực tiếp báo cáo đã công bố |
| 14. Sổ kiến trúc | PH-16 | Tiêu thụ `EVT-02-05`, `EVT-04-01`, `EVT-04-09`, `EVT-05-08`, `EVT-10-01`, `EVT-10-04`, `EVT-10-06`, `EVT-14-01`; `API-16-101` `/ingest/arch-components`; `EVT-16-10` (FR-16-044) | Thành phần `AUTO`, phiên bản, phụ thuộc | BR-16-023 trường nguồn chỉ cập nhật từ nguồn; BR-16-025 không xóa, chỉ `RETIRED` | ERR-16-119 thiếu trường hoặc cha chưa có; ERR-16-041 phụ thuộc vòng; ERR-16-042 chuyển vòng đời sai |
| 15. Tuân thủ, đối chiếu | PH-16 | `API-16-105`, `API-16-107`, `API-16-108` `:confirm`, `API-16-110` miễn trừ, `API-16-111` đối chiếu (FR-16-047, 048); `EVT-16-11` | Đánh giá theo bộ tiêu chí, mục `MISSING`, `ORPHAN`, `MISMATCH` | BR-16-024 chỉ đổi mức khi `CONFIRMED` bởi người khác; miễn trừ có hạn | ERR-16-043 thiếu kết quả tiêu chí; ERR-16-044 miễn trừ quá hạn; ERR-16-120 sổ lệch nguồn |
| 16. Lập và gửi gói quốc gia | PH-16 → PH-14 | `API-16-118` lập, `API-16-121` `:send`, `EVT-16-12` (FR-16-051, 052) | Gói `KPI_REPORT` hoặc `ARCH_REGISTRY` theo mẫu `ACTIVE`, `contentHash` | BR-16-021 chỉ từ báo cáo `PUBLISHED` hoặc sổ hiện hành, idempotent theo (mã, phiên bản, băm) | ERR-16-046 gửi quốc gia tắt; ERR-16-047, 048 mẫu hoặc lược đồ; ERR-16-049 trùng lần nộp; ERR-16-052 chưa công bố |
| 17. Biên nhận, gửi lại, đối soát | PH-14 → PH-16 | `API-16-124` POST `/internal/national/receipts`, `API-16-122` `:retry`, `API-16-125` đối soát (FR-16-053, 054) | Trạng thái `SENT`, `ACKNOWLEDGED`, `REJECTED`, nhật ký nộp chỉ thêm | BR-16-022 | ERR-16-117 hệ quốc gia từ chối; ERR-16-118 lỗi kênh thì tự gửi lại; ERR-16-050 gửi lại không cho phép; ERR-16-124 băm biên nhận không khớp |

## 4. Nhất quán, bù trừ và thời gian

**Kiểu phối hợp.** Hai chuỗi tách biệt. (a) Thu thập và tính toán là **choreography**: phân hệ nguồn phát sự kiện, PH-16 tiêu thụ một chiều, không gọi ngược để ghi. (b) Lập, duyệt, công bố, nộp là **workflow trạng thái do PH-16 điều phối** (`ReportWorkflow`, `PublishTransaction`, `SubmissionService`), mỗi bước một giao dịch cục bộ. Không có giao dịch xuyên phân hệ; tính nhất quán đến từ khóa lũy đẳng và máy trạng thái ghi `UPDATE … WHERE state = …`.

**Outbox, inbox, idempotency.**
- Inbox khử trùng theo `eventId` và quan sát ghi cùng giao dịch (SDD §5.1), offset chỉ commit sau khi giao dịch xong nên dừng PH-16 không mất tin (NFR-16-012). Bản tin hỏng vào bảng quan sát bị loại, `API-16-045` xử lý lại, không chặn phân vùng.
- Quan sát lũy đẳng theo (`sourceCode`, `idempotencyRef`); cùng khóa khác giá trị là xung đột ERR-16-103, không ghi đè (BR-16-012). API đẩy và các lệnh ghi nhận `Idempotency-Key`, dùng lại với nội dung khác trong 24 giờ trả ERR-16-058.
- Phát `EVT-16-05`, `EVT-16-06`, `EVT-16-08`, `EVT-16-12` qua outbox cùng giao dịch ghi trạng thái (CC-TX-03); PH-14 nhận lệnh giao gói cũng qua outbox của PH-16.
- Gói quốc gia chặn trùng bằng ràng buộc duy nhất (mã, phiên bản, `contentHash`): bấm gửi hai lần không nộp hai lần (ERR-16-049).

**Điểm hỏng và bù trừ.**

| Điểm hỏng | Hậu quả | Xử lý, bù trừ |
|---|---|---|
| Một nguồn không gửi số (`STALE`, `FAILED`) | Thiếu đầu vào của vài chỉ tiêu | Fail-soft: chỉ tiêu `PARTIAL` hoặc `NO_DATA` kèm cờ `MISSING_SOURCE` (ERR-16-111), phần còn lại vẫn ra; `FreshnessWatcher` báo PH-13 trong 15 phút; kéo bù `API-16-029`; không điền số kỳ trước |
| Lần tổng hợp quá thời gian hoặc lỗi | Không có kết quả mới | Lần `FAILED` hoặc ERR-16-110 giữ nguyên kết quả hiện hành (`is_current` chỉ đặt ở bước ghi cuối), người vận hành chạy lại |
| Công thức CEL lỗi khi tính | Một chỉ tiêu không có số | Giá trị trống kèm `FORMULA_ERROR` (ERR-16-109), các chỉ tiêu khác không bị chặn |
| Số liệu đến muộn khi kỳ đã `COMPUTED` | Số báo cáo nháp cũ | `RecomputeDebouncer` gom 5 phút thành một lần tính, `EVT-16-05` `LATE_DATA`, bản nháp được `:refresh`; kỳ `CLOSED` chỉ lưu số trễ (ERR-16-104) |
| Mở lại kỳ đã chốt rồi chốt lại làm đổi số | Báo cáo đã công bố sai lệch | Báo cáo đó bị gắn cờ cần đính chính (BR-16-011), sửa bằng `:correct`, bản cũ `SUPERSEDED` |
| Dịch vụ ký số gián đoạn | Không công bố được | Giao dịch không giữ khóa CSDL trong lúc ký; báo cáo vẫn `APPROVED`, ERR-16-031 trả 503, thử `:publish` lại; không có bản "nửa công bố" |
| Ký xong nhưng lưu WORM lỗi | PDF chưa có bản lưu bất biến | ERR-16-114: báo cáo chưa `PUBLISHED`, thử lại; chỉ chuyển `PUBLISHED` khi đối tượng WORM có băm khớp |
| PH-14 hoặc kênh quốc gia lỗi | Gói chưa tới | Gói `FAILED` (ERR-16-118), `RetryScheduler` tự gửi lại tới `16.national.retry-max` lần, sau đó chờ TA `:retry`; các luồng khác của PH-14 không bị ảnh hưởng |
| Hệ quốc gia từ chối gói | Nộp không thành | `REJECTED` là kết luận cuối (ERR-16-117): sửa nguồn rồi lập gói mới, nhật ký nộp giữ nguyên |
| Băm bản lưu hoặc biên nhận không khớp | Nghi sửa đổi | ERR-16-124 báo SO, không nhận biên nhận |
| Mất sự kiện kiến trúc | Sổ thiếu thành phần | Đối chiếu hằng tuần (Chủ nhật 03:00) ghi mục `MISSING`, `ORPHAN`, `MISMATCH` (ERR-16-120), xử lý từng mục bằng `API-16-113` |

**Thời gian.** Hiển thị giá trị mới ≤ 10 phút từ lúc nhận quan sát; cảnh báo nguồn `STALE` ≤ 15 phút; ký số tối đa 20 giây; lần gửi lại gói giãn cách 5, 15, 45 phút (xem điểm lệch); lưu quan sát `16.observation.retention-months`, báo cáo công bố ≥ 10 năm (BR-16-010, BR-16-031).

**Điểm lệch giữa tài liệu gốc cần theo dõi.**
1. D02-06 chỉ có DFD mức 1 cho PH-16 (mục 4.4), không có DFD mức 2 như §6.4 đến §6.8. Trang này dựng trình tự từ D03-02-PH16 §5.1 đến §5.7. Đề nghị chủ D02-06 bổ sung DFD mức 2 nếu cần kiểm soát dòng dữ liệu.
2. D03-02-PH16 §5.5 (hình) ghi gửi lại 5, 15, 45 phút, còn §4.14 ghi 5, 15, 45, 120, 360 phút tới `16.national.retry-max`. Theo văn bản §4.14, hình rút gọn.
3. Thang trọng số nhóm: BR-16-016 và ERR-16-012 nói tổng 100, CSDL 0.1 lưu 0…1; SDD (phụ lục đề nghị) ghi đã thống nhất thang 0…100 ở CSDL 0.2. Cũng vậy `reopen_reason` ≥ 20 ký tự ở CSDL 0.1 so với BR-16-011 ≥ 50, đã hấp thụ là ≥ 50.
4. Ngưỡng và mục tiêu của chỉ tiêu mẫu là giả định đến khi khung chỉ số quốc gia ban hành (CMP-LAW-11 dự thảo); mẫu gói quốc gia vì vậy là cấu hình có phiên bản ngoài mã.

## 5. Ranh giới tenant và an toàn thông tin

- **Tenant lấy từ đâu.** Người dùng: từ token qua BFF, `TenantContext` rồi `SET LOCAL app.tenant_id`. Bản tin Kafka: từ tiền tố topic (`t68.kpi.…` và topic nguồn), đối chiếu với `tenantId` trong bản tin, lệch thì loại với ERR-16-101. Máy gọi `API-16-030` hoặc `API-16-101`: từ token `client_credentials` có scope `kpi.ingest` hoặc `arch.register`.
- **Cách ly.** Mọi bảng `ph16_kpi` có `tenant_id` và RLS (ADR-003); ràng buộc `ck_outbox_event_prefix` và `ck_inbox_event_prefix` bảo đảm tiền tố khớp tenant; khóa Valkey `{tenant}:kpi:*`, ShedLock theo tenant, đối tượng `kpi-evidence/{tenant}/…` và `kpi-exports/{tenant}/…`; tác vụ nền lặp qua từng tenant `ACTIVE`.
- **Tenant dùng chung và thử.** Chỉ tiêu mẫu, mẫu gói, bộ tiêu chí ở `COMMON`, đọc chung và sao chép khi kế thừa (`API-16-018`); giao dịch thử (`isTest = true`) và tenant `T90…T99` không vào chỉ tiêu của tenant thật (BR-16-019).
- **Vượt tenant duy nhất.** So sánh liên tenant ẩn danh qua vai `ph16_compare` chỉ đọc khung nhìn tổng hợp, cần tối thiểu `16.compare.min-tenants` tenant dùng cùng phiên bản mẫu, tenant khác hiện mã giả với PU (BR-16-020, ERR-16-038).
- **Nhóm dữ liệu (D02-06 §4.4).** Chỉ tiêu tổng hợp là NB, lưu ở `ph16` trong DS-04; quan sát chỉ chứa số tổng hợp, `dimensions` không chứa CCCD, họ tên, số điện thoại (BR-16-028); dữ liệu lưu trong nước.
- **Biện pháp SEC.** Scope máy `kpi.ingest`, `arch.register`, `kpi.read` (SEC-21, 24, 26); bốn mắt kiểm ở máy chủ và ràng buộc CSDL (SEC-28, ADR-046); công thức CEL không I/O, giới hạn 50 ms và 10.000 bước (SEC-43); bản công bố bất biến bằng trigger và Object Lock, kiểm băm hằng đêm (SEC-39, ADR-031); khóa ký ở OpenBao, PH-16 không giữ thông tin xác thực quốc gia (SEC-14); kiểm toán qua outbox sang PH-13, không ghi được thì từ chối thao tác ghi (BR-16-032, SEC-37).

## 6. Kịch bản chấp nhận

```gherkin
@L14 @FR-16-010 @BR-16-012
Kịch bản: Quan sát lũy đẳng, trùng khóa không làm đổi số
  Điều kiện nguồn "ph08-dq" đăng ký chỉ số "diem-chat-luong-du-lieu" cho tenant "T68"
  Khi Kafka giao hai lần cùng bản tin EVT-08-14 với cùng eventId
  Thì inbox đếm DUPLICATE và chỉ có một quan sát ở kỳ "M-2026-10"
  Khi nguồn gửi cùng idempotencyRef nhưng giá trị khác
  Thì nhận ERR-16-103 và giá trị cũ không bị ghi đè

@L14 @FR-16-018 @BR-16-007 @BR-16-030
Kịch bản: Hỏng giữa chừng, thiếu một nguồn vẫn ra phần còn lại
  Điều kiện nguồn PH-19 ở trạng thái STALE vì quá 26 giờ không có số
  Khi cán bộ lập gọi API-16-050 chạy tổng hợp kỳ "M-2026-10"
  Thì chỉ tiêu "doi-soat-tu-dong-khop" là PARTIAL hoặc NO_DATA kèm cờ MISSING_SOURCE theo ERR-16-111
  Và các chỉ tiêu khác vẫn có giá trị, không điền số kỳ trước hay số 0
  Và độ đầy đủ của lần chạy là PARTIAL và EVT-16-05 được phát
  Khi lần tổng hợp kế tiếp bị FAILED
  Thì kết quả hiện hành của lần trước được giữ nguyên

@FR-16-023 @BR-16-011
Kịch bản: Số liệu trễ gom một lần tính, kỳ đã chốt không tính lại
  Điều kiện kỳ "M-2026-10" COMPUTED chưa chốt
  Khi có hai quan sát trễ trong vòng 5 phút
  Thì chỉ có một lần tổng hợp LATE_DATA và bản nháp báo cáo hiện số đã tính lại
  Khi kỳ đã CLOSED và có thêm quan sát trễ
  Thì nhận ERR-16-104, quan sát chỉ được lưu làm số trễ và không tính

@L14 @FR-16-015 @BR-16-005 @BR-16-006
Kịch bản: Số tay cần bằng chứng và người xác nhận khác người nhập
  Điều kiện chỉ tiêu "diem-hai-long-sus" cách đo MANUAL, vai xác nhận là quản trị tenant
  Khi cán bộ dữ liệu nhập 78 điểm và gửi xác nhận khi chưa có bằng chứng
  Thì nhận ERR-16-018
  Khi đã đính kèm bằng chứng và chính người nhập bấm xác nhận
  Thì nhận ERR-16-005
  Khi quản trị tenant xác nhận
  Thì số tay ACCEPTED, EVT-16-04 được phát và kỳ được yêu cầu tính lại

@L14 @FR-16-028 @BR-16-004 @BR-16-029
Kịch bản: Báo cáo chính thức phải có giải trình và duyệt bốn mắt
  Điều kiện báo cáo "bc-thang-2026-10" có một chỉ tiêu OFF_TRACK chưa giải trình
  Khi cán bộ lập gọi API-16-071 gửi duyệt
  Thì nhận ERR-16-030
  Khi đã giải trình và gửi duyệt, EVT-16-07 tạo việc cho người duyệt
  Và chính cán bộ lập gọi API-16-072 duyệt
  Thì nhận ERR-16-005
  Khi quản trị khác duyệt và một quản trị thứ ba công bố
  Thì báo cáo PUBLISHED kèm contentHash và EVT-16-08 được phát

@L14 @FR-16-029 @BR-16-009 @BR-16-010
Kịch bản: Ký số lỗi giữa chừng, báo cáo vẫn Đã duyệt và công bố lại được
  Điều kiện báo cáo APPROVED và dịch vụ ký số OpenBao không sẵn sàng
  Khi quản trị gọi API-16-074 công bố
  Thì nhận ERR-16-031 (503) và báo cáo vẫn APPROVED, không có bản công bố một nửa
  Khi dịch vụ ký phục hồi và quản trị công bố lại
  Thì PDF được ký, ghi WORM giữ 10 năm, trạng thái PUBLISHED chỉ sau khi băm bản lưu khớp
  Và sửa trực tiếp báo cáo này bị ERR-16-032, phải đính chính bằng API-16-075

@L14 @FR-16-051 @FR-16-053 @BR-16-021 @BR-16-022
Kịch bản: Nộp gói quốc gia qua PH-14, lỗi kênh thì tự gửi lại, không nộp trùng
  Điều kiện báo cáo PUBLISHED và cờ 16.national.enabled bật, mẫu gói KPI_REPORT ACTIVE
  Khi quản trị lập gói và gọi API-16-121 gửi
  Thì gói SENDING, PH-14 nhận lệnh qua outbox kèm contentHash
  Khi kênh quốc gia lỗi
  Thì gói FAILED (ERR-16-118) và được gửi lại sau 5 phút rồi 15 phút
  Khi biên nhận về qua API-16-124
  Thì gói ACKNOWLEDGED và nhật ký nộp chỉ thêm đủ các bước
  Khi quản trị gửi lại cùng nội dung
  Thì nhận ERR-16-049 vì đã nộp, mã biên nhận được nêu

@L14 @FR-16-044 @BR-16-023 @BR-16-025
Kịch bản: Thành phần kiến trúc tự đăng ký, thiếu trường thì vào mục lệch
  Điều kiện PH-02 phát EVT-02-05 công bố một API của tenant "T68"
  Thì AutoRegistrar tạo thành phần AUTO, phụ thuộc không vòng, và EVT-16-10 được phát
  Khi một sự kiện thiếu trường bắt buộc
  Thì ghi mục lệch ERR-16-119, không tạo thành phần
  Khi người dùng sửa tay trường do PH-02 quản lý
  Thì nhận ERR-16-040
  Và khi ngừng thành phần còn thành phần ACTIVE phụ thuộc thì nhận ERR-16-042

@L14 @BR-16-019 @BR-16-020 @FR-16-041
Kịch bản: Cách ly tenant, tenant kiểm thử và so sánh ẩn danh
  Điều kiện tenant "T68" thật và tenant kiểm thử "T91" cùng phát EVT-19-07
  Thì chỉ tiêu "giao-dich-thanh-toan-truc-tuyen" của T68 không chứa giao dịch của T91 và không chứa giao dịch isTest
  Khi bản tin trên topic "t68.payment.…" mang tenantId của tenant khác
  Thì bản tin bị loại với ERR-16-101 và không có quan sát nào được ghi
  Khi quản trị T68 gọi báo cáo hoặc lô quan sát của T91
  Thì nhận ERR-16-001 như không tồn tại
  Khi quản trị nền tảng so sánh liên tenant mà chỉ có 2 tenant cùng phiên bản mẫu
  Thì nhận ERR-16-038 và tenant khác chỉ hiện bằng mã giả với người xem PU
```

## 7. Kiểm thử hợp đồng của luồng

| Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ |
|---|---|---|---|
| PH-16 ← PH-01, 02, 04, 05, 07, 08, 10, 14, 19 (sự kiện) | `EVT-01-03`, `EVT-02-05`, `EVT-02-13`, `EVT-04-01`, `EVT-04-07`, `EVT-07-05`, `EVT-07-09`, `EVT-08-14`, `EVT-10-01`, `EVT-14-12`, `EVT-19-07` (AsyncAPI của từng phân hệ) | Apicurio BACKWARD, consumer test của PH-16, Testcontainers Kafka | Đội phân hệ phát giữ lược đồ, đội PH-16 giữ bộ test bên dùng |
| PH-16 → PH-13, PH-08, PH-02, PH-05 (kéo bù) | `API-13-067`, `API-08-122`, `API-02-079`, `API-02-097`, `API-05-092` (scope `dq.read`, `catalog:metrics-read`) | Pact, Pact Broker `can-i-deploy`, WireMock | Đội PH-16 giữ pact bên dùng, mỗi đội nguồn kiểm xác minh |
| Máy khác → PH-16 (API đẩy) | `API-16-030`, `API-16-101` (scope `kpi.ingest`, `arch.register`), OpenAPI `/api/kpi/v1` | Spectral, oasdiff, Pact | Đội PH-16 |
| PH-16 → PH-14 và PH-14 → PH-16 | Lệnh giao gói, `EVT-16-12`, `API-16-124` biên nhận | Pact, Microcks giả lập kênh quốc gia, Testcontainers | PH-14 và PH-16 cùng giữ |
| PH-16 → PH-18, PH-10 | `EVT-16-03`, `EVT-16-04`, `EVT-16-05`, `EVT-16-07`, `EVT-16-09`, `EVT-16-14` | Apicurio BACKWARD, Pact | Đội PH-16 phát, PH-18 và PH-10 dùng |
| PH-16 → OpenBao và kho WORM | Ký PAdES, ghi retain-until 10 năm, kiểm băm | Testcontainers MinIO Object Lock, giả lập OpenBao | Đội PH-16 |
| Ranh giới | Mọi bảng có RLS, không có quan sát chứa định danh cá nhân, `COMMON` chỉ đọc ở tenant | ArchUnit, Spring Modulith tests, kiểm thử RLS, quét `dimensions` | Đội PH-16, ATTT |

Cổng CI-1…9 (D04-02), RG-1…5 (D05-01).

## 8. Nguồn và trang liên quan

- [D02-06 mục 4.4](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) DFD mức 1 báo cáo chỉ tiêu
- [D03-02-PH16 SDD](../../datahub-docs/03-thiet-ke/sdd/D03-02-PH16-sdd-bao-cao-chi-tieu.md) mục 4.3, 4.7 đến 4.9, 4.12, 4.14, 5.1 đến 5.7
- [D02-03-PH16 FRS](../../datahub-docs/02-yeu-cau/frs/D02-03-PH16-frs-bao-cao-chi-tieu.md); [D03-04-PH16 API](../../datahub-docs/03-thiet-ke/api/D03-04-PH16-api-bao-cao-chi-tieu.md)
- Trang bc: [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md), [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md), [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md), [PH-18](../01-mien/bc/PH18-van-hanh.md)
- Luồng liên quan: [L08 Đồng bộ danh mục](L08-dong-bo-danh-muc.md), [L09 Dữ liệu chủ và chất lượng](L09-du-lieu-chu-va-chat-luong.md), [L10 Thanh toán, đối soát](L10-thanh-toan-doi-soat.md), [L01 Khởi tạo tenant](L01-khoi-tao-tenant.md)
- [Bản đồ ngữ cảnh](../01-mien/02-ban-do-ngu-canh.md), [Nguyên tắc hợp đồng](../03-hop-dong/01-nguyen-tac.md), [Chiến lược kiểm thử](../04-kiem-thu-mien/01-chien-luoc.md)
