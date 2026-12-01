# Ngôn ngữ chung toàn hệ

Trang này gom các thuật ngữ **đi qua ranh giới phân hệ**: một từ mà hai đội trở lên cùng dùng, nên phải hiểu giống nhau. Thuật ngữ chỉ có nghĩa trong một phân hệ nằm ở mục 2 của trang bounded context tương ứng. Định nghĩa chính thức ở [D00-01 Thuật ngữ và quy ước](../../datahub-docs/00-chung/D00-01-thuat-ngu-quy-uoc.md) và [D02-07 Từ điển dữ liệu](../../datahub-docs/02-yeu-cau/D02-07-tu-dien-du-lieu.md); khi lệch, hai tài liệu đó đúng.

## 1. Nguyên tắc đặt tên

1. **Một khái niệm, một chủ.** Mỗi thực thể dùng chung có đúng một phân hệ sở hữu (cột "Chủ" dưới đây). Phân hệ khác chỉ giữ khóa tham chiếu hoặc bản sao chỉ đọc cập nhật qua sự kiện, không ghi vào bảng của chủ (SAD §7.3, D04-01 CC-JPA-06).
2. **Tiếng Việt cho người, tiếng Anh cho máy.** Giao diện, tài liệu, câu thông báo lỗi dùng tiếng Việt; tên lớp, bảng, trường JSON, topic dùng tiếng Anh theo cột "Tên trong mã". Không phiên âm, không viết tắt riêng.
3. **Cùng từ, khác ngữ cảnh thì nói rõ ngữ cảnh.** Ví dụ "danh mục" ở PH-02 là danh mục dịch vụ API (`category`, `api`), ở PH-07 là danh mục dùng chung (`catalog`), ở PH-15 là danh mục hiển thị cho nhà phát triển (`catalog_api`). Trong trao đổi luôn nói đủ "danh mục dịch vụ" hay "danh mục dùng chung".

## 2. Thực thể dùng chung (shared kernel)

Mười bốn thực thể sau được định nghĩa một lần ở D02-07 và dùng trong nhiều phân hệ. Chúng là phần "nhân dùng chung" của bản đồ ngữ cảnh: đổi cấu trúc của chúng là thay đổi phá vỡ đối với mọi phân hệ dùng.

| Mã | Thuật ngữ | Tên trong mã | Chủ | Cách phân hệ khác dùng |
|---|---|---|---|---|
| DD-01 | Tenant | `ph20_tenant.tenant` | [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) | Cột `tenant_id` ở mọi bảng nghiệp vụ, RLS; nghe `platform.tenant.*` |
| DD-02 | Tổ chức | `ph20_tenant.organization` | PH-20 | Khóa tham chiếu cơ quan, đơn vị trong tỉnh |
| DD-03 | HTTT thành viên | `ph01_onboarding.member_system` | [PH-01](../01-mien/bc/PH01-ket-nap-httt.md) | Bản sao trạng thái qua `{tenant}.connect.system.state-changed.v1` |
| DD-04 | Đầu mối liên hệ | `ph01_onboarding.contact` | PH-01 | Gửi thông báo qua PH-18 |
| DD-05 | Định danh ứng dụng | `ph01_onboarding.app_credential` | PH-01 | PH-03 tạo consumer, PH-12 tạo client; chỉ lưu tham chiếu, không lưu bí mật |
| DD-06 | Tài khoản người dùng | `ph12_iam.user_account` | [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) | Chủ thể trong token; `created_by`, `updated_by` |
| DD-07 | Đơn vị hành chính | `ph07_rdm.admin_unit` | [PH-07](../01-mien/bc/PH07-danh-muc.md) | Tra qua API PH-07; `tenant_id = 'COMMON'` |
| DD-08 | Mức phân loại dữ liệu | `ph09_privacy.data_class` | [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md) | Gắn cho trường, topic, tệp; quyết định lưu, log, hiển thị |
| DD-09 | Phân loại trường dữ liệu | `ph09_privacy.field_classification` | PH-09 | MVP khai báo trong mã, đợt 2 quản lý ở PH-09 |
| DD-10 | Bản ghi kiểm toán | `ph13_audit.audit_record` | [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | Mọi phân hệ phát sự kiện kiểm toán qua outbox; chỉ thêm, WORM |
| DD-11 | Sự kiện outbox | `ph{nn}_*.outbox` | Mỗi phân hệ | Cấu trúc thống nhất, Debezium đọc; PH-02 tên bảng `outbox_event` |
| DD-12 | Tệp | `ph{nn}_*.file_object` | Mỗi phân hệ | Siêu dữ liệu ở CSDL, nội dung ở kho đối tượng |
| DD-13 | Thông báo | `ph18_ops.notification` | [PH-18](../01-mien/bc/PH18-van-hanh.md) | Phân hệ yêu cầu gửi, PH-18 gửi thư, SMS, trong ứng dụng |
| DD-14 | Tham số cấu hình | `ph18_ops.config_param` | PH-18 | Khóa `{PH}.{nhóm}.{tên}`, bộ đệm tối đa 60 giây (ADR-180) |

: Mười bốn thực thể dùng chung và phân hệ chủ

## 3. Thuật ngữ đi qua nhiều phân hệ

| Thuật ngữ | Tên trong mã | Chủ | Nghĩa | Không nhầm với |
|---|---|---|---|---|
| Tenant tỉnh | `tenant_id`, `ce_dhtenant` | PH-20 | Một tỉnh dùng Datahub, chủ quản dữ liệu của mình. Lấy từ token, không truyền tham số | `COMMON` (tenant toàn quốc, dữ liệu dùng chung), `PLATFORM` (sự kiện cấp nền tảng) |
| Mô-đun được bật | `tenant_module` | PH-20 | Phân hệ được bật cho một tenant; phân hệ nghe `platform.tenant.module-enabled.v1` (EVT-20-07) để chuẩn bị dữ liệu nền | Cờ tính năng `feature_flag` của PH-18 |
| Dịch vụ API | `api`, `api_version` | [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md) | API do HTTT cung cấp, đăng ký và công bố qua Datahub | Route của cổng (PH-03), luồng tích hợp (PH-04) |
| Gói sử dụng | `plan` | PH-02 | Điều kiện dùng một API: hạn mức, phạm vi operation | Hạn mức của tenant (`tenant_quota`, PH-20) |
| Đăng ký sử dụng | `subscription` (PH-02) | PH-02 | HTTT bên dùng xin dùng một gói; được duyệt thì PH-03 cấp quyền gọi | Subscriber của sự kiện (PH-10) |
| Route, consumer | `route`, `consumer` | [PH-03](../01-mien/bc/PH03-cong-api.md) | Cấu hình thực thi trên APISIX sinh từ API đã công bố và định danh ứng dụng | Luồng Camel (`flow`, PH-04) |
| Luồng tích hợp | `flow`, `flow_version`, `deployment` | [PH-04](../01-mien/bc/PH04-tich-hop.md) | Luồng Camel thiết kế bằng trình thiết kế, có phiên bản, duyệt, phát hành lên `dh-runtime` | Quy trình liên thông BPMN (PH-11) |
| Kết nối, bộ điều hợp | `connection`, `adapter`, `kamelet` | [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md) | Kết nối đăng ký sẵn tới nguồn (CSDL, SOAP, SFTP…) và Kamelet được duyệt mà luồng dùng | Kết nối quốc gia (PH-14) |
| Dự án sự kiện, topic | `event_project`, `topic`, `publisher`, `subscriber` | [PH-10](../01-mien/bc/PH10-su-kien.md) | Quản trị sự kiện giữa HTTT: ai phát, ai nhận, schema nào | Sự kiện miền nội bộ Datahub (outbox của từng phân hệ) |
| Danh mục dùng chung | `catalog`, `catalog_version`, `catalog_item` | PH-07 | Bảng mã có phiên bản, thuộc tính động, có thể đồng bộ từ nguồn quốc gia | Danh mục dịch vụ (PH-02) |
| Bản ghi vàng | `golden_record` | [PH-06](../01-mien/bc/PH06-du-lieu-chu.md) | Bản ghi hợp nhất của công dân, tổ chức, địa chỉ sau đối sánh | Bản ghi nguồn `source_record_head` |
| Quy tắc chất lượng | `dq_rule`, `dq_rule_set` | [PH-08](../01-mien/bc/PH08-chat-luong-du-lieu.md) | Quy tắc đo chất lượng một tài sản dữ liệu, cho điểm | Kiểm tra hợp lệ đầu vào của API |
| Mục đích khai thác | `purpose`, `purpose_grant` | PH-09 | Căn cứ pháp lý cho phép một bên dùng một nhóm dữ liệu cá nhân | Quyền chức năng `PERM-*` (PH-12) |
| Quy trình, việc | `process_model`, `task_index` | [PH-11](../01-mien/bc/PH11-quy-trinh.md) | Quy trình BPMN có bước người duyệt và hạn xử lý | Saga kỹ thuật trong một phân hệ |
| Vai trò, quyền | `ROLE-*`, `PERM-{PH}-{động-từ}` | PH-12 | Vai trò gán cho người dùng; quyền chức năng kiểm ở API (D02-08) | Phạm vi dữ liệu (tenant, mục đích) |
| Bản tin lỗi | `dlq_message` | PH-18 | Bản tin không xử lý được, nằm ở `{tenant}.ops.dlq.v1`, mã hóa, giữ tối đa 7 ngày | Lỗi trả cho bên gọi theo RFC 9457 |
| Giao dịch thanh toán | `payment_transaction` | [PH-19](../01-mien/bc/PH19-thanh-toan.md) | Một lần thanh toán qua kênh (PayGov), có trạng thái và đối soát | Giao dịch CSDL |
| Chỉ tiêu | `kpi_indicator`, `kpi_indicator_value` | [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md) | Chỉ tiêu chuyển đổi số tính từ sự kiện và số liệu nhập tay | Chỉ số vận hành (metrics) của PH-13 |
| Kết nối quốc gia | `national_platform`, `national_service` | [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | Dịch vụ của NDXP và CSDL quốc gia, đóng gói lại cho tỉnh | Bộ điều hợp chung (PH-05) |

: Thuật ngữ đi qua nhiều phân hệ

## 4. Kiểu dữ liệu chuẩn

Mọi phân hệ dùng các kiểu chuẩn của D00-01 §5 (`T-ID`, `T-CODE`, `T-TS`, `T-MONEY`…) và bộ cột bắt buộc `id`, `tenant_id`, `created_*`, `updated_*`, `version` (D00-01 §5.1). Trong mô hình miền, các kiểu này là **value object**: một mã `T-CODE` được chuẩn hóa chữ hoa và kiểm mẫu một lần ở hàm dựng của value object, không rải kiểm tra khắp dịch vụ.

## 5. Mã truy vết dùng trong wiki

| Họ | Nghĩa | Tài liệu gốc |
|---|---|---|
| `FR-{PH}-nnn`, `BR-{PH}-nnn`, `NFR-{PH}-nnn` | Yêu cầu chức năng, quy tắc nghiệp vụ (bất biến), phi chức năng | FRS phân hệ |
| `EN-{PH}-nn` | Thực thể dữ liệu | FRS, CSDL phân hệ |
| `API-{PH}-nnn`, `EVT-{PH}-nn`, `ERR-{PH}-nnn` | Operation REST, sự kiện, mã lỗi | D03-04 và tệp OpenAPI, AsyncAPI |
| `UI-{PH}-nn` | Màn hình | D03-06 |
| `TS-{PH}-nn`, `TC-{PH}-nnn` | Nhóm kịch bản, test case | D05-02 |
| `PERM-*`, `ROLE-*` | Quyền, vai trò | D02-08 |
| `ADR-nnn`, `SEC-nn` | Quyết định kiến trúc, biện pháp ATTT | D00-02, D03-07 |
| `TK-{LANE}-{PH}-nnn` | Task phát triển | D04-03 |

: Họ mã truy vết dùng trong wiki

## 6. Điểm cần đồng bộ

Đối chiếu bảng DD của D02-07 với mục 3 (Đặc tả bảng) của CSDL phân hệ chủ cho thấy bốn tên bảng đã đổi khi thiết kế chi tiết mà D02-07 chưa theo. Người viết mã dùng **tên trong CSDL phân hệ** (DDL là nguồn cho dữ liệu, theo thứ tự ưu tiên của K-GOI-DAC-TA §4); D02-07 cần sửa ở đợt đồng bộ.

| Mã | D02-07 ghi | CSDL phân hệ chủ có |
|---|---|---|
| DD-09 | `ph09_privacy.field_classification` | `element_classification` (D03-03-PH09 §3) |
| DD-10 | `ph13_audit.audit_record` | `audit_event`, `audit_chain` (D03-03-PH13 §3.1) |
| DD-13 | `ph18_ops.notification` | `notification_message`, `notification_delivery`, `notification_template` (D03-03-PH18 §3) |
| DD-14 | `ph18_ops.config_param` | `param_namespace`, `param_definition`, `param_value`, `param_value_version` (D03-03-PH18 §3) |

: Tên bảng của thực thể dùng chung lệch giữa D02-07 và CSDL phân hệ
