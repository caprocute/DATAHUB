# Điểm cần đồng bộ phát hiện khi dựng wiki

Khi viết 20 trang bounded context và 14 trang luồng, người viết đặt cạnh nhau FRS, SDD, CSDL, D03-04, hợp đồng và tài liệu chung, nên thấy các chỗ tài liệu gốc nói khác nhau. Trang này gom các chỗ lệch **ảnh hưởng tới nhiều đội** để đưa vào đợt đồng bộ của `datahub-docs/`. Chỗ lệch chỉ trong một phân hệ nằm ở mục cuối trang bounded context hoặc trang luồng tương ứng. Cột "Cách hiểu tạm" là cách wiki đọc cho tới khi tài liệu gốc được sửa; nó không thay quyết định của chủ đầu tư.

## 1. Quy ước dùng chung

| Chủ đề | Lệch | Cách hiểu tạm |
|---|---|---|
| `If-Match` lệch phiên bản | 412 ở PH-07 (ERR-07-018), PH-10 (ERR-10-007), PH-12, PH-13, PH-15; 409 ở PH-06, PH-08, PH-09, PH-11 (ERR-11-004); PH-14 (ERR-14-004) gộp 409 và 412. D00-04 §4 và D04-01 CC-ERR-04 nói 412 (ERR-00-412) | Dùng 412 theo D00-04; phân hệ trả 409 cần sửa hợp đồng |
| Trùng `Idempotency-Key` khác thân | 422 ở PH-10 (ERR-10-037) và D04-01 CC-TX-06 (ERR-00-422-IDEMPOTENCY); 409 ở PH-06, PH-07, PH-08, PH-09 (ERR-06-015, ERR-07-022, ERR-08-055, ERR-09-081) | Dùng 422 theo D00-04 |
| Tên miền `type` của lỗi | `datahub.example.vn` ở D03-04-PH11 §1 và OpenAPI PH-15; `datahub.gov.vn` ở D00-04 | Dùng `https://datahub.gov.vn/errors/…` |
| DLQ | D00-04, PH-04, PH-18: `{tenant}.ops.dlq.v1`; PH-10 (BR-10-023): `{topicName}.dlq` cho từng topic | Bản tin lỗi nội bộ Datahub về `{tenant}.ops.dlq.v1`; DLQ riêng của subscriber HTTT ở PH-10 cần chốt lại có giữ không ([L07](../02-luong/L07-phat-nhan-su-kien.md), [L11](../02-luong/L11-xu-ly-ban-tin-loi.md)) |
| Chế độ tương thích schema | D05-01: `BACKWARD_TRANSITIVE`; mô tả AsyncAPI: `BACKWARD` | Dùng `BACKWARD_TRANSITIVE` |
| Thư mục hợp đồng | D04-02, D05-01 nói `contracts/` | Hợp đồng ở `datahub-docs/03-thiet-ke/api/phNN/` và gói `datahub/spec/PHnn/` |
| Package Java | SDD PH-07 ghi `apps/data`, `vn.lgsp` | `vn.datahub.{du}.{module}` (Q350), mã mẫu ở `datahub/services/dh-data` |
| Tên bảng thực thể dùng chung | D02-07: DD-09, DD-10, DD-13, DD-14 dùng tên cũ | Theo CSDL phân hệ chủ, chi tiết ở [Ngôn ngữ chung §6](02-ngon-ngu-chung.md#6-điểm-cần-đồng-bộ) |

: Lệch về quy ước dùng chung

## 2. Quan hệ giữa phân hệ

| Chủ đề | Lệch | Cách hiểu tạm |
|---|---|---|
| Duyệt kết nạp và duyệt luồng | Một số tài liệu chung coi PH-11 là bước duyệt; FRS PH-01 (Q01-14) chốt MVP không dùng PH-11, PH-04 duyệt bốn mắt bằng dịch vụ duyệt riêng | MVP không qua PH-11; PH-11 nối vào từ đợt 2 |
| Cấu hình APISIX | SDD PH-01 §4.10 nói qua etcd và gọi trong tiến trình; SDD PH-03 §2.3 và ADR-005 chốt standalone, PH-01 gọi REST API-03-013…015 | Theo ADR-005 và SDD PH-03 |
| Tham số khi khởi tạo tenant | SDD PH-18 nói PH-20 gọi API-18-030 trong saga; bảng bước SDD PH-20 §4.4 không có bước này; thời gian chờ S03 lệch 4 và 10 phút | Theo SDD PH-18, chờ đồng bộ ở SDD PH-20 ([L01](../02-luong/L01-khoi-tao-tenant.md)) |
| Lệnh xuống runtime | SDD PH-04 §5.6: topic lệnh EVT-04-11 không qua outbox, khác SAD §7.3 | Cần ADR ngoại lệ hoặc chuyển sang outbox |
| Đọc chéo CSDL | PH-08 đọc view `ph06_mdm.v_dq_{domain}` (đề xuất ADR 087) trái SAD §7.3 | Chỉ chấp nhận khi ADR 087 được duyệt |
| Phụ thuộc vòng Modulith | SDD PH-06 §3.1 cho phép `privacy::api`, SDD PH-09 §3.1 cho phép `mdm::api` | Cần cắt một chiều bằng sự kiện |
| Bên nghe EVT-01-05 | SDD PH-02 §4.9 nghe; bảng bên nghe ở FRS PH-01 §9.3 không có PH-02 | Bổ sung PH-02 vào FRS PH-01 |
| API-05-014 | FRS PH-04 (FR-04-016) gọi là xác minh tham chiếu; FRS PH-05 định nghĩa là `:disable`; API xác minh là API-05-031 | Theo FRS PH-05 |
| Kiểm toán của quy trình | `{tenant}.obs.audit.recorded.v1` (SDD PH-13 §2.1) và EVT-11-21 `{tenant}.bpm.audit.recorded.v1` cùng mục đích | Thống nhất một đường nạp kiểm toán |
| Topic chưa có mã EVT | `adapter.probe.*` (PH-05), `obs.audit.recorded`, `obs.access.logged` (PH-13), `national.worker.*`, `national.quota.usage` (PH-14) | Cấp mã EVT ở FRS phân hệ |
| Cầu nối Pulsar–Kafka khi di trú | D02-06 §6.8 giao cho công cụ di trú; FRS PH-10 (FR-10-073, 074) giao cho PH-10 | Theo FRS PH-10 ([L13](../02-luong/L13-di-tru-he-cu.md)) |
| Hai cơ chế cắt chuyển | PH-18 (FR-18-068, quay lui 15 phút) và PH-19 (FR-19-066, BR-19-034, quay lui 30 ngày) | Hai cơ chế cho hai loại dữ liệu, cần nêu rõ ở D02-06 |
| Hạn bàn giao định danh | D02-06 §6.7 ghi 72 giờ; BR-01-006, FR-01-022 ghi 24 giờ | 24 giờ theo FRS |

: Lệch về quan hệ giữa phân hệ

Mỗi dòng trên đã được người viết trang tương ứng ghi kèm mục nguồn. Khi sửa ở tài liệu gốc, cập nhật trang wiki liên quan rồi xóa dòng ở đây.
