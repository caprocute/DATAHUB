# Nguyên tắc hợp đồng

Datahub phát triển theo **hợp đồng trước, mã sau** (D04-01 CC-GEN-02, D04-02 QT-CT-01). Hợp đồng là ranh giới công bố của một bounded context: REST theo OpenAPI 3.1, sự kiện theo AsyncAPI 3.0 và CloudEvents 1.0. Mã máy chủ, mã khách, máy chủ giả và kiểm thử hợp đồng đều sinh hoặc kiểm từ hợp đồng; không ai viết tay một DTO lệch hợp đồng.

## 1. Hợp đồng nằm ở đâu

| Lớp | Đường dẫn | Ai sửa | Ghi chú |
|---|---|---|---|
| Hợp đồng thiết kế (nguồn) | `datahub-docs/03-thiet-ke/api/phNN/openapi-*.yaml`, `asyncapi-*.yaml` | Người viết tập API của phân hệ | 25 tệp OpenAPI, 20 tệp AsyncAPI; thuyết minh ở `D03-04-PHnn-api-*.md` |
| Bản chép trong wiki | [`tai-lieu-goc/03-thiet-ke/api/phNN/`](../tai-lieu-goc/03-thiet-ke/api/ph07/openapi-rdm.yaml) | Sinh bằng `datahub-wiki/tools/sinh_wiki.py`, không sửa tay | Để wiki tự chứa; CI `datahub-wiki` báo đỏ khi lệch nguồn |
| Vá chờ đồng bộ | `datahub/spec/PHnn/va-openapi.yaml` | Người dựng gói đặc tả | Mỗi mục vá có mã quyết định sẵn sàng `SS-nn-nn`, chép về nguồn ở đợt đồng bộ |
| Lát cắt theo tính năng | `datahub/spec/PHnn/lat-cat/F-nn-nnn.openapi.yaml` | Sinh bằng `datahub/tools/cat_lat_openapi.py`, không sửa tay | Tác nhân và người viết mã chỉ đọc lát cắt của tính năng đang làm |
| Danh mục tra cứu | [Danh mục OpenAPI](02-danh-muc-openapi.md), [Danh mục sự kiện](03-danh-muc-su-kien.md) | Sinh bằng `datahub-wiki/tools/sinh_wiki.py` | Để tìm nhanh, không phải nguồn |

: Vị trí hợp đồng theo lớp

## 2. Hợp đồng REST

Quy ước chung (SAD §7.2, D00-04 §4). Spectral kiểm các luật đánh dấu "lint" ngay trên tệp YAML (D05-01, cổng CI-5).

| Chủ đề | Quy ước | Lint |
|---|---|---|
| Đường dẫn | `/api/{nhóm}/v{n}/{tài-nguyên-số-nhiều}`; nhóm theo bảng ở D00-04 §4; nội bộ `/…/internal/v1` | Có |
| Tenant | Lấy từ token, **không** có tham số tên `tenant` trên API nghiệp vụ; API liên tenant ở `/api/platform/` với vai trò riêng | Có |
| Lệnh trạng thái | `POST /{tài-nguyên}/{ma}:{động-từ}` (`:publish`, `:suspend`, `:archive`) tách khỏi sửa thuộc tính | — |
| Idempotency | Lệnh tạo và lệnh hành động nhận `Idempotency-Key`; cùng khóa khác thân trả `ERR-00-422-IDEMPOTENCY` (D04-01 CC-TX-05, CC-TX-06) | Có |
| Đồng thời | Sửa và xóa dùng `If-Match` với ETag `W/"{version}"`; lệch trả 412, thiếu trả 428 (CC-TX-04) | — |
| Lỗi | RFC 9457 `application/problem+json`, `type = https://datahub.gov.vn/errors/ERR-{PH}-{nnn}`, `code` trong thân; lỗi nền ERR-00-401, ERR-00-403, ERR-00-412, ERR-00-428, ERR-00-500 | Có |
| Phân trang | `page`, `size` cho màn quản trị (tối đa 200); con trỏ `cursor`, `limit` cho nhật ký khối lượng lớn | — |
| Truy vết | `traceparent` truyền xuyên suốt | — |
| Mã operation | `x-datahub-id: API-{PH}-{nnn}` trên mọi operation để truy vết về FR | — |

: Quy ước hợp đồng REST

## 3. Hợp đồng sự kiện

| Chủ đề | Quy ước |
|---|---|
| Đường đi | Ghi vào bảng `outbox` của schema phân hệ **trong cùng giao dịch** với thay đổi nghiệp vụ; Debezium đọc WAL đưa lên Kafka. Không gọi `KafkaTemplate.send` trong luồng nghiệp vụ (D04-01 CC-TX-03) |
| Topic | `{tenant}.{miền}.{thực-thể}.{sự-kiện}.v{n}`, chữ thường; sự kiện cấp nền tảng `platform.*`; DLQ `{tenant}.ops.dlq.v1` |
| Phong bì | CloudEvents 1.0 chế độ nhị phân: thuộc tính ở header Kafka `ce_*`, thân là `data`; `ce_dhtenant` mang tenant bị tác động (`PLATFORM` cho sự kiện nền tảng) |
| Khóa bản tin | ID của aggregate (ví dụ `{tenant}:{catalogCode}` ở PH-07) để giữ thứ tự theo aggregate |
| Nội dung | Sự kiện mang **sự thật đã xảy ra** và khóa, không mang bản ghi nhạy cảm; bên nhận cần dữ liệu thì gọi API có kiểm quyền (mẫu "notification + fetch") |
| Bên nhận | Chống trùng bằng `ce_id` (bảng `inbox` hoặc khóa duy nhất), xử lý được khi đến lệch thứ tự giữa các aggregate (CC-TX-07) |
| Schema | Đăng ký ở Apicurio; tên lược định danh `vn.datahub.{...}` không phải tên topic |
| Webhook ra HTTT | HTTPS, chữ ký HMAC-SHA256 trong header, chống phát lại bằng dấu thời gian và mã sự kiện (SAD §7.1) |

: Quy ước hợp đồng sự kiện

## 4. Tiến hóa hợp đồng

Phân loại thay đổi theo D04-02 QT-CT-02, máy tự phân loại bằng oasdiff (REST) và Apicurio (sự kiện).

| Loại | Ví dụ | Cách làm |
|---|---|---|
| Tương thích ngược | Thêm endpoint, thêm trường tùy chọn ở yêu cầu, thêm trường ở phản hồi | PR hợp đồng thường, tăng MINOR |
| Phá vỡ REST | Xóa, đổi tên, đổi kiểu trường; thêm trường bắt buộc ở yêu cầu; đổi ngữ nghĩa | Đường dẫn `/v2` song song `/v1`; `/v1` gắn `Deprecation`, `Sunset` |
| Phá vỡ sự kiện | Xóa trường, đổi kiểu | Topic `.v{n+1}`, phát song song hai topic tối thiểu 6 tháng, nhóm schema mới ở Apicurio |
| Gỡ phiên bản cũ | Hết `Sunset` | Chỉ số dùng ở APISIX, Kafka bằng 0 trong 30 ngày hoặc chủ quản chấp thuận |

: Phân loại thay đổi hợp đồng

**Quy trình PR hợp đồng** (QT-CT-01): PR riêng chỉ đụng hợp đồng, nhãn `contract-change`, duyệt bởi nhóm kiến trúc, nhóm sở hữu và đại diện bên dùng nội bộ khác DU. Sau khi hợp nhất, mã máy chủ và mã khách sinh lại; hợp đồng xuất bản lên cổng nhà phát triển PH-15 và Apicurio (QT-CT-04).

## 5. Hợp đồng và mô hình miền

Hợp đồng là **ngôn ngữ công bố** (published language) của bounded context, không phải mô hình miền. Ba hệ quả:

1. **Không lộ entity.** DTO là `record` sinh từ hợp đồng; entity và aggregate nằm trong `internal`, ánh xạ ở tầng ứng dụng (D04-01 CC-JAVA-04, CC-JAVA-05).
2. **Lệnh REST ứng với lệnh miền.** Một operation ghi gọi đúng một phương thức nghiệp vụ trên một aggregate gốc (ví dụ `POST /catalogs/{catalogCode}/versions/{versionRef}:publish` gọi phương thức phát hành trên aggregate phiên bản danh mục), trong một giao dịch. Operation cần đổi hai aggregate là dấu hiệu thiếu một sự kiện miền hoặc một saga.
3. **Sự kiện công bố khác sự kiện nội bộ.** Sự kiện Spring Modulith giữa module trong cùng DU có thể giàu hơn; chỉ sự kiện có mã `EVT-*` và trong AsyncAPI mới là hợp đồng ra ngoài.

## 6. Điểm cần đồng bộ

| Chỗ lệch | Nguồn A | Nguồn B | Cách hiểu tạm trong wiki |
|---|---|---|---|
| Chế độ tương thích schema sự kiện | D05-01 (mục kiểm thử hợp đồng): `BACKWARD_TRANSITIVE` | AsyncAPI các phân hệ (ví dụ `asyncapi-rdm.yaml`): `BACKWARD` | Dùng `BACKWARD_TRANSITIVE` vì chặt hơn và bao `BACKWARD`; sửa mô tả AsyncAPI ở đợt đồng bộ |
| Thư mục hợp đồng | D05-01, D04-02 nói `contracts/` | Hợp đồng thực tế ở `datahub-docs/03-thiet-ke/api/phNN/` và gói `datahub/spec/PHnn/` | Thư mục `contracts/` của repo là mã cũ (as-built LGSP); hợp đồng Datahub theo bảng mục 1 |
