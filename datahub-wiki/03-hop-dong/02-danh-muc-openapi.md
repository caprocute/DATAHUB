# Danh mục hợp đồng OpenAPI

> Trang **sinh tự động** bằng `datahub-wiki/tools/sinh_wiki.py` từ hợp đồng trong `datahub-docs/03-thiet-ke/api/`. Không sửa tay; sửa hợp đồng gốc rồi chạy lại script.

Toàn hệ có **2516 operation** trong 25 tệp OpenAPI của 20 phân hệ. Bảng tổng ở mục 1; danh sách operation từng phân hệ ở mục 2, mở bằng nút tam giác. Nguyên tắc chung của hợp đồng ở [Nguyên tắc hợp đồng](01-nguyen-tac.md).

## 1. Tổng hợp theo phân hệ

| PH | Tệp | Đường gốc | GET | POST | PUT | PATCH | DELETE | Cộng |
|---|---|---|---|---|---|---|---|---|
| [PH-01](../01-mien/bc/PH01-ket-nap-httt.md) | [openapi-onboarding.yaml](../../datahub-docs/03-thiet-ke/api/ph01/openapi-onboarding.yaml) | `/api/onboarding/v1` | 33 | 47 | 4 | 2 | 3 | 89 |
| [PH-02](../01-mien/bc/PH02-danh-muc-dich-vu.md) | [openapi-catalog.yaml](../../datahub-docs/03-thiet-ke/api/ph02/openapi-catalog.yaml) | `/api/catalog/v1` | 41 | 41 | 7 | 5 | 4 | 98 |
| [PH-03](../01-mien/bc/PH03-cong-api.md) | [openapi-gateway.yaml](../../datahub-docs/03-thiet-ke/api/ph03/openapi-gateway.yaml) | `/api/gateway/v1` | 47 | 35 | 12 | 0 | 4 | 98 |
| [PH-04](../01-mien/bc/PH04-tich-hop.md) | [openapi-integration-internal.yaml](../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration-internal.yaml) | `/internal/v1` | 1 | 1 | 0 | 0 | 0 | 2 |
| [PH-04](../01-mien/bc/PH04-tich-hop.md) | [openapi-integration.yaml](../../datahub-docs/03-thiet-ke/api/ph04/openapi-integration.yaml) | `/api/integration/v1` | 32 | 28 | 5 | 3 | 2 | 70 |
| [PH-05](../01-mien/bc/PH05-bo-dieu-hop.md) | [openapi-adapter.yaml](../../datahub-docs/03-thiet-ke/api/ph05/openapi-adapter.yaml) | `/api/adapter/v1` | 37 | 45 | 6 | 2 | 2 | 92 |
| [PH-06](../01-mien/bc/PH06-du-lieu-chu.md) | [openapi-mdm.yaml](../../datahub-docs/03-thiet-ke/api/ph06/openapi-mdm.yaml) | `/api/mdm/v1` | 38 | 80 | 6 | 2 | 0 | 126 |
| [PH-07](../01-mien/bc/PH07-danh-muc.md) | [openapi-rdm.yaml](../../datahub-docs/03-thiet-ke/api/ph07/openapi-rdm.yaml) | `/api/rdm/v1` | 31 | 30 | 2 | 7 | 7 | 77 |
| [PH-08](../01-mien/bc/PH08-chat-luong-du-lieu.md) | [openapi-dq.yaml](../../datahub-docs/03-thiet-ke/api/ph08/openapi-dq.yaml) | `/api/dq/v1` | 50 | 70 | 6 | 4 | 2 | 132 |
| [PH-09](../01-mien/bc/PH09-quyen-rieng-tu.md) | [openapi-privacy.yaml](../../datahub-docs/03-thiet-ke/api/ph09/openapi-privacy.yaml) | `/api/privacy/v1` | 95 | 127 | 15 | 7 | 1 | 245 |
| [PH-10](../01-mien/bc/PH10-su-kien.md) | [openapi-event.yaml](../../datahub-docs/03-thiet-ke/api/ph10/openapi-event.yaml) | `/api/event/v1` | 44 | 66 | 2 | 9 | 0 | 121 |
| [PH-11](../01-mien/bc/PH11-quy-trinh.md) | [openapi-bpm.yaml](../../datahub-docs/03-thiet-ke/api/ph11/openapi-bpm.yaml) | `/api/bpm/v1` | 53 | 71 | 12 | 1 | 0 | 137 |
| [PH-12](../01-mien/bc/PH12-dinh-danh-phan-quyen.md) | [openapi-iam.yaml](../../datahub-docs/03-thiet-ke/api/ph12/openapi-iam.yaml) | `/api/iam/v1` | 39 | 60 | 7 | 5 | 2 | 113 |
| [PH-13](../01-mien/bc/PH13-giam-sat-kiem-toan.md) | [openapi-giam-sat-kiem-toan.yaml](../../datahub-docs/03-thiet-ke/api/ph13/openapi-giam-sat-kiem-toan.yaml) | `/` | 53 | 29 | 0 | 7 | 1 | 90 |
| [PH-14](../01-mien/bc/PH14-ket-noi-quoc-gia.md) | [openapi-national.yaml](../../datahub-docs/03-thiet-ke/api/ph14/openapi-national.yaml) | `/` | 35 | 50 | 4 | 4 | 1 | 94 |
| [PH-15](../01-mien/bc/PH15-cong-nha-phat-trien.md) | [openapi-portal.yaml](../../datahub-docs/03-thiet-ke/api/ph15/openapi-portal.yaml) | `/api/portal/v1` | 75 | 51 | 9 | 1 | 6 | 142 |
| [PH-16](../01-mien/bc/PH16-bao-cao-chi-tieu.md) | [openapi-kpi.yaml](../../datahub-docs/03-thiet-ke/api/ph16/openapi-kpi.yaml) | `/api/kpi/v1` | 54 | 64 | 3 | 9 | 0 | 130 |
| [PH-17](../01-mien/bc/PH17-tro-ly-ai.md) | [openapi-assist.yaml](../../datahub-docs/03-thiet-ke/api/ph17/openapi-assist.yaml) | `/api/assist/v1` | 83 | 86 | 11 | 8 | 6 | 194 |
| [PH-18](../01-mien/bc/PH18-van-hanh.md) | [openapi-ops.yaml](../../datahub-docs/03-thiet-ke/api/ph18/openapi-ops.yaml) | `/` | 77 | 94 | 8 | 7 | 2 | 188 |
| [PH-19](../01-mien/bc/PH19-thanh-toan.md) | [openapi-payment-admin.yaml](../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-admin.yaml) | `/api/payment/v1` | 40 | 39 | 2 | 6 | 5 | 92 |
| [PH-19](../01-mien/bc/PH19-thanh-toan.md) | [openapi-payment-callback.yaml](../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-callback.yaml) | `/api/payment-callback/v1` | 2 | 3 | 0 | 0 | 0 | 5 |
| [PH-19](../01-mien/bc/PH19-thanh-toan.md) | [openapi-payment-partner.yaml](../../datahub-docs/03-thiet-ke/api/ph19/openapi-payment-partner.yaml) | `/api/payment-partner/v1` | 6 | 4 | 0 | 0 | 0 | 10 |
| [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) | [openapi-internal.yaml](../../datahub-docs/03-thiet-ke/api/ph20/openapi-internal.yaml) | `/` | 6 | 4 | 0 | 0 | 0 | 10 |
| [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) | [openapi-platform.yaml](../../datahub-docs/03-thiet-ke/api/ph20/openapi-platform.yaml) | `/` | 47 | 75 | 5 | 7 | 0 | 134 |
| [PH-20](../01-mien/bc/PH20-quan-tri-tenant.md) | [openapi-tenant.yaml](../../datahub-docs/03-thiet-ke/api/ph20/openapi-tenant.yaml) | `/` | 14 | 8 | 4 | 1 | 0 | 27 |

: Số operation theo phân hệ, tệp và phương thức HTTP

## 2. Operation theo phân hệ

### PH-01 · Kết nạp HTTT

<details><summary>openapi-onboarding.yaml · 89 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-01-001 | GET | `/systems` | Danh sách, tìm kiếm, lọc HTTT thành viên |
| API-01-002 | GET | `/systems/{systemCode}` | Chi tiết HTTT thành viên |
| API-01-003 | GET | `/systems/{systemCode}/history` | Lịch sử trạng thái và thay đổi của HTTT |
| API-01-004 | POST | `/systems` | Tạo hồ sơ kết nạp nháp |
| API-01-005 | PATCH | `/systems/{systemCode}` | Sửa hồ sơ nháp (tự lưu) |
| API-01-006 | GET | `/systems/{systemCode}/attachments` | Danh sách tài liệu đính kèm |
| API-01-007 | POST | `/systems/{systemCode}/attachments` | Tải tài liệu đính kèm |
| API-01-008 | GET | `/systems/{systemCode}/attachments/{attachmentId}/content` | Tải nội dung tài liệu |
| API-01-009 | DELETE | `/systems/{systemCode}/attachments/{attachmentId}` | Xóa tài liệu đính kèm |
| API-01-010 | PUT | `/systems/{systemCode}/technical-profile` | Khai hồ sơ năng lực kỹ thuật |
| API-01-011 | GET | `/systems/{systemCode}/technical-profile` | Xem hồ sơ năng lực kỹ thuật và nhóm đề xuất |
| API-01-012 | PUT | `/systems/{systemCode}/data-demands` | Khai danh sách nhu cầu khai thác |
| API-01-013 | GET | `/systems/{systemCode}/data-demands` | Xem nhu cầu khai thác và trần phạm vi |
| API-01-014 | GET | `/systems/{systemCode}/contacts` | Danh sách đầu mối của HTTT |
| API-01-015 | POST | `/systems/{systemCode}/contacts` | Thêm hoặc thay thế đầu mối |
| API-01-016 | PATCH | `/systems/{systemCode}/contacts/{contactId}` | Sửa đầu mối |
| API-01-017 | DELETE | `/systems/{systemCode}/contacts/{contactId}` | Bỏ đầu mối |
| API-01-018 | DELETE | `/systems/{systemCode}` | Xóa hồ sơ nháp chưa từng nộp |
| API-01-019 | POST | `/systems/{systemCode}:withdraw` | Rút hồ sơ đã nộp về nháp |
| API-01-020 | GET | `/templates` | Danh sách mẫu văn bản và hướng dẫn kết nạp |
| API-01-021 | GET | `/templates/{templateCode}/content` | Tải nội dung mẫu văn bản |
| API-01-022 | POST | `/systems/{systemCode}:validate` | Kiểm tra hợp lệ hồ sơ trước khi nộp |
| API-01-023 | POST | `/systems/{systemCode}:submit` | Nộp hồ sơ kết nạp |
| API-01-024 | POST | `/systems/{systemCode}/reviews/technical` | Ghi kết luận thẩm định kỹ thuật |
| API-01-025 | POST | `/systems/{systemCode}/reviews/{reviewKind}` | Ghi kết luận thẩm định pháp lý hoặc ATTT |
| API-01-026 | POST | `/systems/{systemCode}/reviews/quota-impact` | Đánh giá tác động tới hạn mức dữ liệu quốc gia |
| API-01-027 | GET | `/review-queue` | Hàng đợi thẩm định |
| API-01-028 | POST | `/systems/{systemCode}/reviews:assign` | Phân công người thẩm định |
| API-01-029 | POST | `/systems/{systemCode}/reviews:consult` | Gửi tham vấn, tạm dừng đồng hồ hạn |
| API-01-030 | POST | `/systems/{systemCode}/reviews:resume` | Kết thúc tham vấn, chạy lại đồng hồ hạn |
| API-01-031 | POST | `/systems/{systemCode}:return` | Trả bổ sung hồ sơ |
| API-01-032 | POST | `/systems/{systemCode}:approve` | Phê duyệt kết nạp |
| API-01-033 | POST | `/systems/{systemCode}:reject` | Từ chối kết nạp |
| API-01-034 | GET | `/systems/{systemCode}/progress` | Theo dõi tiến độ hồ sơ |
| API-01-035 | POST | `/systems/{systemCode}/credentials:provision` | Thử lại cấp định danh SANDBOX |
| API-01-036 | GET | `/systems/{systemCode}/provisioning` | Tiến độ saga cấp định danh |
| API-01-037 | PUT | `/credentials/{credentialId}/public-key` | Đăng ký khóa công khai (JWKS) hoặc nộp CSR |
| API-01-038 | POST | `/credentials/{credentialId}:sign-csr` | Ký chứng thư cho CSR đã nộp |
| API-01-039 | POST | `/credentials/{credentialId}/handovers` | Tạo liên kết bàn giao một lần |
| API-01-040 | POST | `/handovers:open` | Mở liên kết bàn giao, nhận bí mật một lần |
| API-01-041 | POST | `/handovers/{handoverId}:reissue` | Tạo lại liên kết bàn giao |
| API-01-042 | POST | `/systems/{systemCode}/sandbox-tests` | Làm mới kết quả kiểm thử SANDBOX |
| API-01-043 | GET | `/systems/{systemCode}/sandbox-tests` | Kết quả kiểm thử SANDBOX |
| API-01-044 | POST | `/systems/{systemCode}:activate` | Kích hoạt môi trường thật (PRODUCTION) |
| API-01-045 | POST | `/credentials/{credentialId}:rotate` | Bắt đầu xoay vòng thông tin xác thực |
| API-01-046 | POST | `/credentials/{credentialId}:finish-rotation` | Kết thúc thời gian chuyển tiếp xoay vòng |
| API-01-047 | POST | `/credentials/{credentialId}:revoke` | Thu hồi định danh ứng dụng |
| API-01-048 | GET | `/credentials:expiring` | Định danh sắp hết hạn |
| API-01-049 | GET | `/systems/{systemCode}/credentials` | Danh sách định danh của HTTT |
| API-01-050 | GET | `/credentials/{credentialId}` | Chi tiết một định danh (không bí mật) |
| API-01-051 | POST | `/systems/{systemCode}:suspend` | Tạm ngừng HTTT |
| API-01-052 | POST | `/systems/{systemCode}:resume` | Khôi phục HTTT |
| API-01-053 | POST | `/systems/{systemCode}:terminate` | Đề nghị chấm dứt tư cách thành viên |
| API-01-054 | POST | `/systems/{systemCode}:emergency-action` | Tạm ngừng hoặc thu hồi khẩn của Cán bộ ATTT |
| API-01-055 | POST | `/emergency-actions/{actionId}:confirm` | Xác nhận thao tác khẩn |
| API-01-056 | GET | `/systems/{systemCode}/impact` | Phân tích tác động phụ thuộc |
| API-01-057 | POST | `/systems/{systemCode}/change-requests` | Đề nghị thay đổi hồ sơ HTTT đã kết nạp |
| API-01-058 | GET | `/systems/{systemCode}/change-requests` | Danh sách đề nghị thay đổi |
| API-01-059 | POST | `/change-requests/{changeRequestId}:decide` | Duyệt hoặc từ chối đề nghị thay đổi, chấm dứt |
| API-01-060 | POST | `/systems/{systemCode}/scope-expansions` | Đề nghị mở rộng trần phạm vi khai thác |
| API-01-061 | POST | `/credentials/{credentialId}:enable` | Bật lại định danh tự vô hiệu |
| API-01-062 | POST | `/internal/reconciliations` | Chạy đối chiếu và phát ảnh chụp trạng thái |
| API-01-063 | GET | `/internal/systems` | Bản sao đọc danh sách HTTT cho phân hệ khác |
| API-01-064 | GET | `/internal/systems/{systemCode}` | Bản sao đọc một HTTT cho phân hệ khác |
| API-01-065 | POST | `/access-reviews` | Mở kỳ rà soát quyền |
| API-01-066 | GET | `/access-reviews` | Danh sách kỳ rà soát |
| API-01-067 | GET | `/access-reviews/{cycleCode}` | Chi tiết kỳ rà soát |
| API-01-068 | GET | `/access-reviews/{cycleCode}/items` | Mục rà soát và mức sử dụng |
| API-01-069 | POST | `/access-reviews/{cycleCode}:send-confirmations` | Gửi phiếu xác nhận cho đơn vị chủ quản |
| API-01-070 | GET | `/access-review-confirmations/{token}` | Xem phiếu xác nhận của đơn vị |
| API-01-071 | POST | `/access-review-confirmations/{token}:respond` | Đơn vị trả lời phiếu xác nhận |
| API-01-072 | POST | `/access-reviews/{cycleCode}/items:decide` | Quyết định thu hẹp hoặc thu hồi phạm vi |
| API-01-073 | POST | `/scope-ceilings:mark-legal-expired` | Đánh dấu văn bản pháp lý hết hiệu lực |
| API-01-074 | GET | `/access-reviews/{cycleCode}/report` | Báo cáo rà soát quyền |
| API-01-075 | POST | `/access-reviews/{cycleCode}/report:export` | Xuất báo cáo rà soát quyền |
| API-01-076 | GET | `/directory/contacts` | Tra cứu danh bạ đầu mối |
| API-01-077 | GET | `/directory/organizations/{orgId}/contacts` | Đầu mối của một tổ chức |
| API-01-078 | GET | `/directory/gaps` | Tổ chức thiếu đầu mối và đầu mối cần xác nhận |
| API-01-079 | POST | `/directory/contacts:export` | Xuất danh bạ đầu mối |
| API-01-080 | POST | `/legacy-imports` | Tải tệp nhập HTTT từ hệ cũ |
| API-01-081 | GET | `/legacy-imports/{jobId}` | Kết quả xem trước và nhập hệ cũ |
| API-01-082 | POST | `/legacy-imports/{jobId}:confirm` | Xác nhận tạo hồ sơ nháp từ tệp nhập |
| API-01-083 | GET | `/settings` | Tham số `onboarding.*` của tenant |
| API-01-084 | PUT | `/settings/{key}` | Sửa một tham số của tenant |
| API-01-085 | POST | `/systems:export` | Xuất danh sách HTTT thành viên |
| API-01-086 | GET | `/statistics` | Thống kê kết nạp và thời gian xử lý |
| API-01-087 | POST | `/internal/provisioning-callbacks` | Nhận kết quả bất đồng bộ của bước saga |
| API-01-088 | GET | `/jobs/{jobId}` | Tra tác vụ nền xuất tệp hoặc báo cáo |
| API-01-089 | POST | `/internal/suspension-proposals` | Nhận đề xuất tạm ngừng HTTT từ PH-13, tạo việc khẩn cho SO |

</details>

### PH-02 · Danh mục dịch vụ

<details><summary>openapi-catalog.yaml · 98 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-02-001 | GET | `/apis` | Danh sách API trong danh mục |
| API-02-002 | GET | `/apis/{apiCode}` | Chi tiết một API |
| API-02-003 | GET | `/search/apis` | Tìm kiếm toàn văn danh mục |
| API-02-004 | GET | `/catalog/apis` | Danh mục cho HTTT khai thác và cổng nhà phát triển |
| API-02-005 | GET | `/catalog/apis/{apiCode}` | Một API trong danh mục cho HTTT khai thác |
| API-02-006 | GET | `/apis/{apiCode}/versions/{versionNo}/usage-guide` | Đường dẫn sử dụng và mẫu gọi API |
| API-02-007 | GET | `/apis/{apiCode}/versions/{versionNo}/spec` | Tải đặc tả OpenAPI đã công bố |
| API-02-008 | PUT | `/apis/{apiCode}/classification` | Đặt phân loại, thẻ và mức phân loại dữ liệu của API |
| API-02-009 | GET | `/categories` | Cây phân loại và thẻ |
| API-02-010 | POST | `/categories` | Thêm nhóm phân loại |
| API-02-011 | PATCH | `/categories/{categoryCode}` | Sửa, đổi tên, di chuyển nhóm phân loại |
| API-02-012 | DELETE | `/categories/{categoryCode}` | Xóa nhóm, chuyển API sang nhóm đích |
| API-02-013 | GET | `/event-services` | Dịch vụ sự kiện (topic PH-10) trong danh mục |
| API-02-014 | POST | `/apis` | Đăng ký API mới (kèm phiên bản đầu `DRAFT`) |
| API-02-015 | POST | `/spec-uploads` | Nạp đặc tả OpenAPI từ tệp, nội dung dán hoặc URL |
| API-02-016 | POST | `/apis/{apiCode}/versions/{versionNo}/spec:resync` | Đồng bộ lại đặc tả từ URL nguồn |
| API-02-017 | PUT | `/internal/flow-apis/{flowCode}` | PH-04 tự đăng ký hoặc cập nhật API từ luồng REST |
| API-02-018 | PATCH | `/apis/{apiCode}` | Sửa thông tin API, context-path và thay đặc tả khi còn bản nháp |
| API-02-019 | GET | `/spec-templates/openapi` | Tải mẫu đặc tả OpenAPI theo quy ước nền tảng |
| API-02-020 | GET | `/apis/{apiCode}/versions/{versionNo}/lint-results` | Kết quả kiểm tra đặc tả của phiên bản |
| API-02-021 | POST | `/apis/{apiCode}/versions/{versionNo}/lint-runs` | Chạy lại kiểm tra đặc tả (có lưu kết quả) |
| API-02-022 | POST | `/spec-lint` | Kiểm tra đặc tả không lưu (xem trước khi gõ) |
| API-02-023 | GET | `/apis/{apiCode}/versions/{versionNo}/duplicates` | Phát hiện API trùng chức năng |
| API-02-024 | GET | `/lint-rules` | Bộ luật kiểm tra hiệu lực của tenant |
| API-02-025 | PUT | `/lint-rules` | Điều chỉnh mức hoặc bật tắt luật quy ước của tenant |
| API-02-026 | GET | `/apis/{apiCode}/versions/{versionNo}/backends` | Danh sách backend của phiên bản |
| API-02-027 | POST | `/apis/{apiCode}/versions/{versionNo}/backends` | Khai báo backend |
| API-02-028 | PATCH | `/apis/{apiCode}/versions/{versionNo}/backends/{backendCode}` | Cấu hình cân bằng tải, thời gian chờ, thử lại, kiểm tra sức khỏe |
| API-02-029 | DELETE | `/apis/{apiCode}/versions/{versionNo}/backends/{backendCode}` | Xóa backend |
| API-02-030 | GET | `/context-paths:check` | Kiểm tra context-path có trùng hoặc xung đột |
| API-02-031 | GET | `/apis/{apiCode}/versions/{versionNo}/backends/health` | Sức khỏe backend |
| API-02-032 | POST | `/apis/{apiCode}/versions/{versionNo}/flow-skeleton` | Sinh khung route cho PH-04 từ đặc tả |
| API-02-033 | GET | `/apis/{apiCode}/versions/{versionNo}/plans` | Danh sách gói của phiên bản |
| API-02-034 | POST | `/apis/{apiCode}/versions/{versionNo}/plans` | Tạo gói sử dụng |
| API-02-035 | PATCH | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}` | Sửa thông tin và điều kiện truy cập của gói |
| API-02-036 | PUT | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}/access-policy` | Kiểu xác thực, hạn mức và đường dẫn cho phép của gói |
| API-02-037 | POST | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}:submit` | Gửi duyệt công bố gói |
| API-02-038 | POST | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}:submit-deprecate` | Đề nghị ngừng khuyến nghị gói |
| API-02-039 | POST | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}:submit-close` | Đề nghị đóng gói |
| API-02-040 | POST | `/apis/{apiCode}/versions/{versionNo}/plans:copy-from` | Sao chép gói từ phiên bản trước sang phiên bản này |
| API-02-041 | DELETE | `/apis/{apiCode}/versions/{versionNo}/plans/{planCode}` | Hủy gói nháp (xóa mềm) |
| API-02-042 | POST | `/apis/{apiCode}/versions/{versionNo}:submit` | Gửi duyệt công bố phiên bản |
| API-02-043 | POST | `/apis/{apiCode}/versions/{versionNo}:withdraw` | Rút lại yêu cầu duyệt |
| API-02-044 | GET | `/review-requests` | Danh sách yêu cầu duyệt (Việc của tôi) |
| API-02-045 | POST | `/review-requests/{reviewRequestId}:approve` | Duyệt yêu cầu (công bố, gói, ngừng dùng, đăng ký) |
| API-02-046 | POST | `/review-requests/{reviewRequestId}:reject` | Từ chối yêu cầu duyệt |
| API-02-047 | POST | `/apis/{apiCode}/versions/{versionNo}:publish` | Công bố phiên bản ra gateway và danh mục |
| API-02-048 | POST | `/apis/{apiCode}/versions/{versionNo}:suspend` | Tạm ngừng phiên bản |
| API-02-049 | POST | `/apis/{apiCode}/versions/{versionNo}:resume` | Tiếp tục phiên bản |
| API-02-050 | POST | `/apis/{apiCode}/versions/{versionNo}:propose-deprecate` | Đề nghị ngừng khuyến nghị có lộ trình |
| API-02-051 | POST | `/apis/{apiCode}/versions/{versionNo}:propose-retire` | Đề nghị ngừng hẳn hoặc hủy bản nháp |
| API-02-052 | DELETE | `/apis/{apiCode}` | Xóa API (xóa mềm) |
| API-02-053 | PUT | `/apis/{apiCode}/visibility` | Đặt mức hiển thị, công bố hoặc gỡ khỏi cổng nhà phát triển |
| API-02-054 | POST | `/apis/{apiCode}/versions` | Tạo phiên bản mới |
| API-02-055 | GET | `/apis/{apiCode}/version-diff` | So sánh hai phiên bản và phân loại thay đổi phá vỡ |
| API-02-056 | GET | `/apis/{apiCode}/versions/{versionNo}/impact` | Phân tích tác động tới bên khai thác |
| API-02-057 | PUT | `/apis/{apiCode}/owner` | Chuyển chủ quản API |
| API-02-058 | POST | `/subscriptions` | Gửi đăng ký sử dụng API cho HTTT |
| API-02-059 | GET | `/subscriptions` | Danh sách đăng ký sử dụng theo API hoặc theo HTTT |
| API-02-060 | GET | `/subscriber-systems` | HTTT mà người gọi được đăng ký hoặc xem |
| API-02-061 | POST | `/subscriptions/{subscriptionId}:suspend` | Tạm ngừng đăng ký |
| API-02-062 | POST | `/subscriptions/{subscriptionId}:resume` | Tiếp tục đăng ký |
| API-02-063 | POST | `/subscriptions/{subscriptionId}:revoke` | Thu hồi đăng ký |
| API-02-064 | POST | `/subscriptions/{subscriptionId}:cancel` | Hủy đăng ký |
| API-02-065 | POST | `/subscriptions/{subscriptionId}:renew` | Gia hạn đăng ký |
| API-02-066 | POST | `/subscriptions/{subscriptionId}:confirm-review` | Xác nhận rà soát định kỳ đăng ký |
| API-02-067 | GET | `/subscriptions/{subscriptionId}/grant` | Trạng thái cấp phạm vi của đăng ký |
| API-02-068 | POST | `/subscriptions/{subscriptionId}:regrant` | Cấp lại phạm vi |
| API-02-069 | POST | `/national-sync/runs` | Đồng bộ danh mục lên Nền tảng quốc gia ngay |
| API-02-070 | GET | `/national-sync/summary` | Thẻ tổng trạng thái đồng bộ quốc gia |
| API-02-071 | POST | `/national-sync/records/{syncId}:resend` | Gửi lại một bản ghi đồng bộ |
| API-02-072 | GET | `/national-sync/records` | Danh sách bản ghi đồng bộ quốc gia |
| API-02-073 | PUT | `/apis/{apiCode}/versions/{versionNo}/sla` | Khai báo cam kết chất lượng dịch vụ (SLA) |
| API-02-074 | GET | `/apis/{apiCode}/versions/{versionNo}/sla` | Cam kết SLA hiện hành và đang chờ hiệu lực |
| API-02-075 | GET | `/apis/{apiCode}/versions/{versionNo}/sla/periods` | Đối chiếu SLA thực tế theo kỳ |
| API-02-076 | POST | `/apis/{apiCode}/change-notices` | Gửi thông báo thay đổi cho bên khai thác |
| API-02-077 | GET | `/change-notices` | Lịch sử thông báo thay đổi và bên nhận |
| API-02-078 | GET | `/apis/{apiCode}/versions/{versionNo}/usage-stats` | Thống kê sử dụng theo phiên bản |
| API-02-079 | GET | `/usage-stats/summary` | Thống kê cấp tenant |
| API-02-080 | GET | `/internal/gateway/published-config` | Dữ liệu công bố cho PH-03 |
| API-02-081 | GET | `/internal/portal/catalog` | Danh mục cho PH-15 |
| API-02-082 | POST | `/internal/gateway/apply-acks` | PH-03 xác nhận đã nạp cấu hình |
| API-02-083 | GET | `/gateway-reconciliations/latest` | Kết quả đối soát cấu hình công bố với gateway gần nhất |
| API-02-084 | POST | `/gateway-reconciliations` | Chạy đối soát tay và đẩy lại cấu hình lệch |
| API-02-085 | POST | `/legacy-imports` | Phân tích gói APIM cũ và xem trước |
| API-02-086 | POST | `/legacy-imports/{importId}:commit` | Xác nhận nhập API, gói, đăng ký từ APIM cũ |
| API-02-087 | GET | `/legacy-imports/{importId}/report` | Báo cáo đối chiếu sau nhập |
| API-02-088 | GET | `/settings` | Tham số `02.*` của tenant |
| API-02-089 | PATCH | `/settings` | Sửa tham số `02.*` (ghi qua PH-18) |
| API-02-090 | GET | `/apis/{apiCode}/versions` | Danh sách phiên bản của API |
| API-02-091 | GET | `/apis/{apiCode}/history` | Lịch sử thay đổi và vòng đời của API |
| API-02-092 | POST | `/apis/{apiCode}/versions/{versionNo}/lint-findings/{findingId}:acknowledge` | Chấp nhận cảnh báo quy ước kèm lý do |
| API-02-093 | POST | `/apis/{apiCode}/versions/{versionNo}/lint-findings/{findingId}:dispute-secret` | Đề nghị đánh dấu không phải bí mật |
| API-02-094 | POST | `/apis/{apiCode}/versions/{versionNo}/lint-findings/{findingId}:confirm-dispute` | Cán bộ ATTT xác nhận hoặc bác đề nghị không phải bí mật |
| API-02-095 | GET | `/operations/{operationId}` | Tiến độ và kết quả tác vụ bất đồng bộ |
| API-02-096 | GET | `/plans` | Danh sách gói sử dụng toàn tenant |
| API-02-097 | GET | `/sla/summary` | Tổng hợp tuân thủ SLA toàn tenant |
| API-02-098 | GET | `/review-requests/{reviewRequestId}` | Chi tiết một yêu cầu duyệt kèm điều kiện và lịch sử |

</details>

### PH-03 · Cổng API

<details><summary>openapi-gateway.yaml · 98 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-03-001 | GET | `/routes` | Danh sách route |
| API-03-002 | GET | `/routes/{routeCode}` | Chi tiết route |
| API-03-003 | POST | `/routes/{routeCode}:stop` | Dừng API |
| API-03-004 | POST | `/routes/{routeCode}:start` | Mở API |
| API-03-005 | GET | `/upstreams` | Danh sách upstream |
| API-03-006 | GET | `/upstreams/{upstreamCode}` | Chi tiết upstream |
| API-03-007 | GET | `/routes/{routeCode}/versions` | Các phiên bản API song song của route |
| API-03-008 | PUT | `/routes/{routeCode}/exposure` | Đặt cửa vào của route (EXT cần bốn mắt) |
| API-03-009 | PUT | `/routes/{routeCode}/request-limits` | Đặt giới hạn kích thước và cấu trúc yêu cầu |
| API-03-010 | PUT | `/routes/{routeCode}/timeouts` | Đặt thời hạn chờ của route |
| API-03-011 | GET | `/consumers` | Danh sách consumer |
| API-03-012 | GET | `/consumers/{consumerCode}` | Chi tiết consumer |
| API-03-013 | PUT | `/consumers/{consumerCode}` | Tạo hoặc cập nhật consumer |
| API-03-014 | PUT | `/consumers/{consumerCode}/credentials` | Cập nhật thông tin xác thực công khai của consumer |
| API-03-015 | DELETE | `/consumers/{consumerCode}` | Gỡ consumer |
| API-03-016 | GET | `/consumers/{consumerCode}/credentials` | Thông tin xác thực công khai của consumer |
| API-03-017 | POST | `/consumers/{consumerCode}:suspend` | Tạm ngừng khẩn cấp consumer |
| API-03-018 | POST | `/consumers/{consumerCode}:resume` | Mở lại consumer |
| API-03-019 | POST | `/routes/{routeCode}:suspend` | Tạm ngừng khẩn cấp route |
| API-03-020 | POST | `/routes/{routeCode}:resume` | Mở lại route |
| API-03-021 | GET | `/plan-policies` | Danh sách chính sách chiếu từ gói |
| API-03-022 | GET | `/plan-policies/{policyCode}` | Chi tiết chính sách chiếu từ gói |
| API-03-023 | GET | `/tenant-limits` | Hạn mức toàn tenant |
| API-03-024 | PUT | `/tenant-limits` | Đặt hạn mức toàn tenant (hạ cần bốn mắt) |
| API-03-025 | GET | `/rate-limit-overrides` | Danh sách ghi đè hạn mức |
| API-03-026 | POST | `/rate-limit-overrides` | Tạo ghi đè hạn mức |
| API-03-027 | PUT | `/rate-limit-overrides/{overrideId}` | Sửa ghi đè hạn mức |
| API-03-028 | DELETE | `/rate-limit-overrides/{overrideId}` | Xóa ghi đè hạn mức |
| API-03-029 | GET | `/consumers/{consumerCode}/usage` | Mức dùng hạn mức, hạn ngạch của consumer |
| API-03-030 | GET | `/quota-alerts` | Cảnh báo ngưỡng hạn ngạch |
| API-03-031 | GET | `/edge/tls-profile` | Hồ sơ TLS đang áp dụng ở hai cửa vào |
| API-03-032 | GET | `/tls-exceptions` | Danh sách ngoại lệ TLS 1.2 |
| API-03-033 | POST | `/tls-exceptions` | Tạo ngoại lệ TLS 1.2 có thời hạn |
| API-03-034 | POST | `/tls-exceptions/{exceptionId}:revoke` | Thu hồi ngoại lệ TLS 1.2 |
| API-03-035 | GET | `/edge/client-ca-bundles` | Bộ CA tin cậy cho chứng thư khách mTLS |
| API-03-036 | GET | `/ip-blocks` | Danh sách địa chỉ đang bị chặn |
| API-03-037 | POST | `/ip-blocks` | Chặn địa chỉ nguồn thủ công |
| API-03-038 | DELETE | `/ip-blocks/{blockId}` | Bỏ chặn địa chỉ nguồn |
| API-03-039 | GET | `/waf/events` | Sự kiện chặn của WAF |
| API-03-040 | GET | `/waf/mode` | Chế độ WAF và điều kiện chuyển sang chặn |
| API-03-041 | PUT | `/waf/mode` | Đổi chế độ WAF (cần bốn mắt) |
| API-03-042 | GET | `/waf/exceptions` | Danh sách ngoại lệ luật WAF |
| API-03-043 | POST | `/waf/exceptions` | Đề nghị ngoại lệ luật WAF |
| API-03-044 | POST | `/waf/exceptions/{exceptionId}:approve` | Duyệt ngoại lệ luật WAF |
| API-03-045 | POST | `/waf/exceptions/{exceptionId}:reject` | Từ chối ngoại lệ luật WAF |
| API-03-046 | POST | `/waf/exceptions/{exceptionId}:revoke` | Thu hồi ngoại lệ luật WAF |
| API-03-047 | GET | `/waf/virtual-patches` | Danh sách luật vá ảo |
| API-03-048 | POST | `/waf/virtual-patches` | Tạo luật vá ảo khẩn cấp |
| API-03-049 | POST | `/waf/virtual-patches/{patchId}:retire` | Gỡ luật vá ảo |
| API-03-050 | GET | `/cors-policies` | Danh sách chính sách CORS theo route |
| API-03-051 | PUT | `/cors-policies/{routeCode}` | Đặt chính sách CORS của route |
| API-03-052 | GET | `/auth/jwks-status` | Trạng thái bộ đệm JWKS của các nút |
| API-03-053 | POST | `/revocations` | Thu hồi token (danh sách chặn) |
| API-03-054 | GET | `/revocations` | Danh sách thu hồi token còn hiệu lực |
| API-03-055 | GET | `/authorization-bindings` | Chính sách OPA gắn với từng route |
| API-03-056 | GET | `/snapshots` | Danh sách ảnh chụp cấu hình |
| API-03-057 | GET | `/snapshots/{version}` | Chi tiết ảnh chụp cấu hình |
| API-03-058 | POST | `/snapshots:validate` | Kiểm tra hợp lệ cấu hình tổng hợp thử |
| API-03-059 | POST | `/snapshots:build` | Tổng hợp, kiểm tra và ký ảnh chụp cấu hình |
| API-03-060 | POST | `/snapshots/{version}:publish` | Phát ảnh chụp cấu hình tới Git và bucket |
| API-03-061 | POST | `/snapshots/{version}:rollback` | Quay lui bằng ảnh chụp mới mang nội dung bản cũ |
| API-03-062 | GET | `/snapshots/{version}/diff` | So sánh ảnh chụp với bản đang chạy |
| API-03-063 | GET | `/nodes` | Danh sách nút gateway và trạng thái đồng bộ |
| API-03-064 | GET | `/nodes/{nodeId}` | Chi tiết nút gateway |
| API-03-065 | GET | `/policy-templates` | Danh mục mẫu chính sách được duyệt |
| API-03-066 | GET | `/policy-templates/{templateCode}` | Chi tiết mẫu chính sách |
| API-03-067 | PUT | `/policy-templates/{templateCode}/enablement` | Bật, tắt mẫu chính sách cho tenant |
| API-03-068 | GET | `/certificates` | Danh sách chứng thư biên |
| API-03-069 | GET | `/certificates/{certCode}` | Chi tiết chứng thư biên |
| API-03-070 | POST | `/certificates/{certCode}:renew` | Gia hạn chứng thư biên thủ công |
| API-03-071 | GET | `/change-requests` | Danh sách yêu cầu thay đổi chờ duyệt |
| API-03-072 | POST | `/change-requests/{requestId}:approve` | Duyệt yêu cầu thay đổi |
| API-03-073 | POST | `/change-requests/{requestId}:reject` | Từ chối yêu cầu thay đổi |
| API-03-074 | GET | `/access-logs` | Tra cứu nhật ký lượt gọi |
| API-03-075 | GET | `/access-logs/{logId}` | Chi tiết một lượt gọi |
| API-03-076 | POST | `/access-logs:export` | Xuất nhật ký lượt gọi |
| API-03-077 | GET | `/overview` | Tổng quan lưu lượng và sức khỏe gateway |
| API-03-078 | GET | `/overview/top-consumers` | HTTT gọi nhiều nhất |
| API-03-079 | GET | `/overview/top-routes` | Route nhiều lượt gọi hoặc nhiều lỗi nhất |
| API-03-080 | GET | `/synthetic-checks` | Danh sách kiểm tra tổng hợp |
| API-03-081 | POST | `/synthetic-checks` | Tạo kiểm tra tổng hợp |
| API-03-082 | PUT | `/synthetic-checks/{checkId}` | Sửa kiểm tra tổng hợp |
| API-03-083 | DELETE | `/synthetic-checks/{checkId}` | Xóa kiểm tra tổng hợp |
| API-03-084 | GET | `/security-alerts` | Danh sách cảnh báo an ninh của gateway |
| API-03-085 | POST | `/security-alerts/{alertId}:acknowledge` | Xác nhận đã xử lý cảnh báo |
| API-03-086 | GET | `/settings` | Tham số gateway của tenant |
| API-03-087 | PUT | `/settings` | Đổi tham số gateway của tenant |
| API-03-088 | POST | `/simulations` | Chạy thử chính sách bằng mô phỏng |
| API-03-089 | GET | `/reports/usage` | Báo cáo sử dụng API theo HTTT, route, gói |
| API-03-090 | POST | `/reports/usage:export` | Xuất báo cáo sử dụng |
| API-03-091 | POST | `/migrations/legacy-gateway:import` | Tải gói cấu hình gateway cũ để phân tích |
| API-03-092 | GET | `/migrations/legacy-gateway/{importId}` | Kết quả phân tích gói gateway cũ |
| API-03-093 | POST | `/migrations/legacy-gateway/{importId}:apply` | Áp đề xuất nhập thành cấu hình nháp |
| API-03-094 | GET | `/tenant-redirects` | Danh sách chuyển tiếp tenant sáp nhập |
| API-03-095 | POST | `/tenant-redirects` | Tạo chuyển tiếp tenant sáp nhập |
| API-03-096 | POST | `/tenant-redirects/{redirectId}:end` | Kết thúc chuyển tiếp tenant sáp nhập |
| API-03-097 | POST | `/waf/virtual-patches:dry-run` | Thử khô luật vá ảo trên mẫu yêu cầu 24 giờ gần nhất |
| API-03-098 | POST | `/snapshots:release-hold` | Bỏ giữ tổng hợp tự động sau quay lui |

</details>

### PH-04 · Lõi tích hợp và trình thiết kế luồng

<details><summary>openapi-integration-internal.yaml · 2 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-04-092 | GET | `/testruns/{id}/bundle` | Lấy gói chạy thử cho sandbox |
| API-04-093 | POST | `/testruns/{id}/steps` | Gửi kết quả từng chặng của lần chạy thử |

</details>

<details><summary>openapi-integration.yaml · 70 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-04-001 | GET | `/workspaces` | Danh sách không gian làm việc |
| API-04-002 | POST | `/workspaces` | Tạo không gian làm việc |
| API-04-003 | POST | `/workspaces/{workspaceCode}:archive` | Lưu trữ không gian làm việc |
| API-04-004 | GET | `/workspaces/{workspaceCode}/members` | Danh sách thành viên |
| API-04-010 | GET | `/flows` | Danh sách luồng |
| API-04-011 | POST | `/flows` | Tạo luồng và phiên bản 1 |
| API-04-012 | GET | `/flows/{flowCode}` | Chi tiết luồng |
| API-04-013 | PATCH | `/flows/{flowCode}` | Sửa thông tin luồng |
| API-04-014 | POST | `/flows/{flowCode}:clone` | Nhân bản luồng |
| API-04-015 | POST | `/flows/{flowCode}:retire` | Gỡ luồng |
| API-04-016 | GET | `/flows/{flowCode}/dependencies` | Phụ thuộc của luồng |
| API-04-020 | GET | `/flows/{flowCode}/versions/{versionNo}` | Lấy phiên bản (định nghĩa, bố cục, bản tin mẫu) |
| API-04-021 | POST | `/flows/{flowCode}/versions` | Tạo phiên bản mới từ phiên bản có sẵn |
| API-04-022 | PUT | `/flows/{flowCode}/versions/{versionNo}/draft` | Lưu nháp |
| API-04-023 | POST | `/flows/{flowCode}/versions/{versionNo}:discard` | Hủy bản nháp |
| API-04-024 | GET | `/flows/{flowCode}/versions` | Danh sách phiên bản |
| API-04-025 | GET | `/flows/{flowCode}/versions/{versionNo}/diff` | So sánh với phiên bản khác |
| API-04-026 | GET | `/flows/{flowCode}/versions/{versionNo}/download` | Tải định nghĩa |
| API-04-027 | POST | `/flows/{flowCode}/versions/{versionNo}:import-yaml` | Nhập YAML thay định nghĩa |
| API-04-028 | POST | `/legacy-imports` | Chuyển Camel XML của Bus cũ |
| API-04-030 | POST | `/flows/{flowCode}/versions/{versionNo}:validate` | Kiểm tra hợp lệ phiên bản |
| API-04-031 | POST | `/validation:check` | Kiểm tra YAML chưa lưu |
| API-04-032 | POST | `/expressions:check` | Biên dịch, xem trước biểu thức |
| API-04-033 | POST | `/mappings:preview` | Xem trước ánh xạ (JQ) trên bản tin mẫu |
| API-04-034 | PUT | `/flows/{flowCode}/versions/{versionNo}/session` | Nhịp phiên soạn |
| API-04-040 | POST | `/flows/{flowCode}/versions/{versionNo}/test-runs` | Bắt đầu chạy thử |
| API-04-041 | GET | `/flows/{flowCode}/test-runs` | Lịch sử chạy thử |
| API-04-042 | GET | `/flows/{flowCode}/test-runs/{runId}` | Kết quả lần chạy thử |
| API-04-043 | POST | `/flows/{flowCode}/test-runs/{runId}:cancel` | Hủy lần chạy thử |
| API-04-044 | GET | `/flows/{flowCode}/test-cases` | Danh sách ca kiểm thử |
| API-04-050 | POST | `/flows/{flowCode}/versions/{versionNo}:submit` | Gửi duyệt |
| API-04-051 | POST | `/flows/{flowCode}/versions/{versionNo}:withdraw` | Rút lại yêu cầu duyệt |
| API-04-052 | POST | `/flows/{flowCode}/versions/{versionNo}:review` | Quyết định duyệt |
| API-04-053 | GET | `/reviews` | Hàng đợi duyệt |
| API-04-054 | GET | `/flows/{flowCode}/deployments` | Lịch sử triển khai |
| API-04-055 | POST | `/flows/{flowCode}/deployments:rollback` | Quay lui về phiên bản đã duyệt trước |
| API-04-056 | POST | `/flows/{flowCode}/deployments:promote` | Nâng phiên bản lên môi trường kế tiếp |
| API-04-060 | GET | `/flows/{flowCode}/runtime` | Tình trạng runtime theo môi trường |
| API-04-061 | POST | `/flows/{flowCode}/runtime/commands` | Tạm dừng, tiếp tục, dừng khẩn |
| API-04-062 | GET | `/flows/{flowCode}/endpoints` | Điểm kết nối và số liệu |
| API-04-063 | GET | `/flows/{flowCode}/metrics` | Số liệu theo luồng (từ PH-13) |
| API-04-070 | GET | `/catalog` | Chỉ mục catalog đã lọc chính sách |
| API-04-071 | GET | `/catalog/{kind}/{name}` | Lược đồ thuộc tính của thành phần |
| API-04-072 | GET | `/catalog/policies` | Chính sách thành phần (nền + tỉnh) |
| API-04-073 | GET | `/catalog/versions` | Phiên bản catalog và hồ sơ runtime |
| API-04-074 | GET | `/catalog/proposals` | Đề xuất thành phần |
| API-04-080 | GET | `/templates` | Danh sách khuôn mẫu |
| API-04-081 | GET | `/templates/{templateCode}` | Chi tiết khuôn và lược đồ tham số |
| API-04-082 | POST | `/templates` | Tạo khuôn của tỉnh từ phiên bản đã duyệt |
| API-04-090 | GET | `/settings` | Tham số 04.*, khoảng đóng băng, biến môi trường |
| API-04-091 | GET | `/flows/{flowCode}/history` | Lịch sử thao tác của luồng (từ PH-13) |
| API-04-095 | PATCH | `/workspaces/{workspaceCode}` | Sửa không gian làm việc |
| API-04-096 | PUT | `/workspaces/{workspaceCode}/members` | Thay danh sách thành viên |
| API-04-097 | GET | `/legacy-imports/{jobId}` | Kết quả chuyển đổi |
| API-04-098 | DELETE | `/flows/{flowCode}/versions/{versionNo}/session` | Kết thúc phiên soạn |
| API-04-099 | GET | `/flows/{flowCode}/test-runs/{runId}/events` | Luồng sự kiện lần chạy thử (SSE) |
| API-04-100 | GET | `/flows/{flowCode}/test-runs/{runId}/steps/{seqNo}/body` | Thân bản tin đầy đủ của một chặng |
| API-04-101 | POST | `/flows/{flowCode}/test-cases` | Tạo ca kiểm thử |
| API-04-102 | PUT | `/flows/{flowCode}/test-cases/{caseId}` | Sửa ca kiểm thử |
| API-04-103 | DELETE | `/flows/{flowCode}/test-cases/{caseId}` | Xóa (ngừng dùng) ca kiểm thử |
| API-04-104 | POST | `/flows/{flowCode}/deployments` | Phát hành phiên bản lên môi trường |
| API-04-105 | GET | `/flows/{flowCode}/deployments/{deploymentId}` | Chi tiết triển khai |
| API-04-106 | GET | `/flows/{flowCode}/deployments/{deploymentId}/events` | Tiến trình triển khai (SSE) |
| API-04-107 | GET | `/flows/{flowCode}/runtime/commands/{commandId}` | Trạng thái lệnh |
| API-04-108 | POST | `/flows/{flowCode}/runtime/commands/{commandId}:resend` | Gửi lại lệnh chưa đủ xác nhận |
| API-04-109 | PATCH | `/catalog/policies` | Sửa chính sách thành phần |
| API-04-110 | POST | `/catalog/proposals` | Đề xuất cho phép hoặc bổ sung thành phần |
| API-04-111 | POST | `/catalog/proposals/{proposalId}:decide` | Quyết định đề xuất |
| API-04-112 | POST | `/templates/{templateCode}:deprecate` | Ngừng dùng khuôn của tỉnh |
| API-04-113 | PUT | `/settings/env-vars` | Thay biến môi trường {{dh.env.*}} |

</details>

### PH-05 · Bộ điều hợp

<details><summary>openapi-adapter.yaml · 92 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-05-001 | GET | `/connection-types` | Danh sách loại kết nối được hỗ trợ |
| API-05-002 | GET | `/connection-types/{typeCode}` | Lược đồ tham số của một loại kết nối |
| API-05-003 | GET | `/connections` | Danh sách, tìm kiếm kết nối nguồn |
| API-05-004 | POST | `/connections` | Tạo kết nối nguồn |
| API-05-005 | GET | `/connections/{connectionCode}` | Chi tiết kết nối |
| API-05-006 | PATCH | `/connections/{connectionCode}` | Sửa thông tin kết nối |
| API-05-007 | POST | `/connections/{connectionCode}:suspend` | Tạm ngừng kết nối |
| API-05-008 | POST | `/connections/{connectionCode}:resume` | Tiếp tục kết nối |
| API-05-009 | POST | `/connections/{connectionCode}:retire` | Ngừng dùng kết nối |
| API-05-010 | GET | `/connections/{connectionCode}/environments` | Giá trị kết nối theo môi trường |
| API-05-011 | PUT | `/connections/{connectionCode}/environments/{env}` | Khai báo tham số không bí mật cho môi trường |
| API-05-012 | PUT | `/connections/{connectionCode}/environments/{env}/secret` | Ghi bí mật một chiều cho môi trường |
| API-05-013 | POST | `/connections/{connectionCode}/environments/{env}:enable` | Bật giá trị môi trường (PROD tạo đề nghị duyệt) |
| API-05-014 | POST | `/connections/{connectionCode}/environments/{env}:disable` | Tắt giá trị môi trường |
| API-05-015 | POST | `/connections/{connectionCode}/environments/{env}:approve` | Duyệt bật giá trị PROD |
| API-05-016 | POST | `/connections/{connectionCode}/environments/{env}:reject` | Từ chối bật giá trị PROD |
| API-05-017 | POST | `/connections/{connectionCode}/environments/{env}/tests` | Chạy kiểm tra kết nối |
| API-05-018 | GET | `/connections/{connectionCode}/tests` | Lịch sử kiểm tra kết nối |
| API-05-019 | GET | `/connections/{connectionCode}/tests/{testId}` | Kết quả một lần kiểm tra |
| API-05-020 | POST | `/connections/{connectionCode}/environments/{env}:rotate-secret` | Xoay vòng bí mật |
| API-05-021 | GET | `/connections/{connectionCode}/rotations` | Lịch sử xoay vòng bí mật |
| API-05-022 | GET | `/connections/{connectionCode}/grants` | Danh sách cấp quyền sử dụng |
| API-05-023 | POST | `/connections/{connectionCode}/grants` | Cấp quyền sử dụng cho không gian làm việc hoặc luồng |
| API-05-024 | DELETE | `/connections/{connectionCode}/grants/{grantId}` | Thu hồi quyền sử dụng |
| API-05-025 | GET | `/connections/{connectionCode}/usages` | Nơi đang dùng kết nối |
| API-05-026 | GET | `/connections/{connectionCode}/history` | Lịch sử thay đổi kết nối |
| API-05-027 | GET | `/connections:export` | Xuất danh sách kết nối (CSV, không bí mật) |
| API-05-028 | POST | `/connections/legacy-imports` | Tải gói kết nối hệ cũ để phân tích |
| API-05-029 | GET | `/connections/legacy-imports/{jobId}` | Kết quả phân tích gói hệ cũ |
| API-05-030 | POST | `/connections/legacy-imports/{jobId}:commit` | Tạo kết nối nháp từ gói hệ cũ |
| API-05-031 | POST | `/internal/connection-references:verify` | Xác minh tham chiếu kết nối cho PH-04 |
| API-05-032 | GET | `/internal/runtime/connections` | Cấu hình kết nối không bí mật cho runtime |
| API-05-033 | GET | `/health/overview` | Tổng quan sức khỏe kết nối và bộ điều hợp |
| API-05-034 | GET | `/connections/{connectionCode}/health` | Sức khỏe một kết nối |
| API-05-035 | GET | `/connections/{connectionCode}/flow-accounts` | Tài khoản CSDL theo luồng |
| API-05-036 | POST | `/connections/{connectionCode}/flow-accounts` | Yêu cầu cấp tài khoản CSDL cho luồng |
| API-05-037 | POST | `/connections/{connectionCode}/flow-accounts/{accountId}:consent` | Cán bộ ATTT đồng ý mục đích ghi |
| API-05-038 | POST | `/connections/{connectionCode}/flow-accounts/{accountId}:approve` | Duyệt tài khoản ghi |
| API-05-039 | POST | `/connections/{connectionCode}/flow-accounts/{accountId}:revoke` | Thu hồi tài khoản CSDL |
| API-05-040 | POST | `/connections/{connectionCode}/environments/{env}:inspect-privileges` | Kiểm tra quyền thực tế của tài khoản CSDL |
| API-05-041 | GET | `/db-access-logs` | Tra nhật ký truy cập CSDL của luồng |
| API-05-043 | GET | `/adapters` | Danh sách bộ điều hợp |
| API-05-044 | POST | `/adapters` | Tạo bộ điều hợp |
| API-05-045 | GET | `/adapters/{adapterCode}` | Chi tiết bộ điều hợp |
| API-05-046 | PATCH | `/adapters/{adapterCode}` | Sửa thông tin chung bộ điều hợp |
| API-05-047 | GET | `/adapters/{adapterCode}/versions` | Danh sách phiên bản |
| API-05-048 | POST | `/adapters/{adapterCode}/versions` | Tạo phiên bản nháp mới |
| API-05-049 | GET | `/adapters/{adapterCode}/versions/{version}` | Chi tiết một phiên bản |
| API-05-050 | PUT | `/adapters/{adapterCode}/versions/{version}/operations/{operationCode}` | Khai báo hoặc sửa thao tác |
| API-05-051 | DELETE | `/adapters/{adapterCode}/versions/{version}/operations/{operationCode}` | Xóa thao tác khỏi bản nháp |
| API-05-052 | POST | `/adapters/{adapterCode}/versions/{version}/tests` | Chạy kiểm thử bộ điều hợp |
| API-05-053 | GET | `/adapters/{adapterCode}/tests/{testId}` | Kết quả kiểm thử bộ điều hợp |
| API-05-054 | POST | `/adapters/{adapterCode}/versions/{version}:preview-transform` | Chạy thử chuyển đổi định dạng với dữ liệu mẫu |
| API-05-055 | POST | `/adapters/{adapterCode}/versions/{version}:submit` | Gửi duyệt phiên bản |
| API-05-056 | POST | `/adapters/{adapterCode}/versions/{version}:approve` | Duyệt phiên bản |
| API-05-057 | POST | `/adapters/{adapterCode}/versions/{version}:reject` | Từ chối phiên bản |
| API-05-058 | POST | `/adapters/{adapterCode}:suspend` | Tạm dừng bộ điều hợp |
| API-05-059 | POST | `/adapters/{adapterCode}:resume` | Tiếp tục bộ điều hợp |
| API-05-060 | POST | `/adapters/{adapterCode}:retire` | Ngừng dùng bộ điều hợp |
| API-05-061 | GET | `/adapters/{adapterCode}/health` | Sức khỏe bộ điều hợp |
| API-05-062 | GET | `/adapters/{adapterCode}/usages` | Nơi đang dùng bộ điều hợp |
| API-05-063 | POST | `/adapters/{adapterCode}/versions/{version}:compare` | Chạy so sánh phiên bản trên lưu lượng thật |
| API-05-064 | GET | `/adapters/{adapterCode}/comparisons/{comparisonId}` | Kết quả so sánh phiên bản |
| API-05-065 | POST | `/adapter-drafts:from-spec` | Sinh bộ điều hợp nháp từ OpenAPI hoặc WSDL |
| API-05-066 | GET | `/adapters/{adapterCode}/history` | Lịch sử thay đổi bộ điều hợp |
| API-05-067 | GET | `/adapters/{adapterCode}/cdc` | Cấu hình và trạng thái CDC |
| API-05-068 | PUT | `/adapters/{adapterCode}/cdc` | Khai báo cấu hình CDC |
| API-05-069 | POST | `/adapters/{adapterCode}/cdc:check-prerequisites` | Kiểm tra điều kiện CDC ở CSDL nguồn |
| API-05-070 | POST | `/adapters/{adapterCode}/cdc:start` | Chạy CDC |
| API-05-071 | POST | `/adapters/{adapterCode}/cdc:pause` | Tạm dừng CDC |
| API-05-072 | POST | `/adapters/{adapterCode}/cdc:resume` | Tiếp tục CDC |
| API-05-073 | POST | `/adapters/{adapterCode}/cdc:resnapshot` | Chụp ảnh lại dữ liệu nguồn |
| API-05-074 | GET | `/cdc/schema-changes` | Thay đổi lược đồ chờ xử lý |
| API-05-075 | POST | `/cdc/schema-changes/{changeId}:resolve` | Xử lý một thay đổi lược đồ |
| API-05-076 | GET | `/kamelets` | Danh mục Kamelet |
| API-05-077 | GET | `/kamelets/{kameletName}` | Chi tiết Kamelet |
| API-05-078 | GET | `/kamelets/{kameletName}/versions/{version}` | Định nghĩa YAML một phiên bản |
| API-05-079 | POST | `/kamelets` | Tạo bản nháp Kamelet hoặc phiên bản mới |
| API-05-080 | PUT | `/kamelets/{kameletName}/versions/{version}` | Sửa bản nháp Kamelet |
| API-05-081 | POST | `/kamelets/{kameletName}/versions/{version}:validate` | Kiểm tra tĩnh Kamelet |
| API-05-082 | POST | `/kamelets/{kameletName}/versions/{version}:submit` | Gửi duyệt Kamelet |
| API-05-083 | POST | `/kamelets/{kameletName}/versions/{version}:approve` | Duyệt Kamelet |
| API-05-084 | POST | `/kamelets/{kameletName}/versions/{version}:reject` | Từ chối Kamelet |
| API-05-085 | POST | `/kamelets/{kameletName}/versions/{version}:deprecate` | Đánh dấu ngừng khuyến nghị |
| API-05-086 | POST | `/kamelets/{kameletName}/versions/{version}:withdraw` | Thu hồi phiên bản Kamelet |
| API-05-087 | GET | `/kamelets/{kameletName}/usages` | Nơi đang dùng Kamelet |
| API-05-088 | POST | `/kamelets/{kameletName}:propose-common` | Đề xuất Kamelet tỉnh thành dùng chung |
| API-05-089 | GET | `/internal/catalog/kamelets` | Danh mục Kamelet cho trình thiết kế và runtime |
| API-05-090 | GET | `/settings` | Tham số phân hệ của tenant |
| API-05-091 | PUT | `/settings/connection-types/{typeCode}` | Bật, tắt loại kết nối và trần tham số |
| API-05-092 | GET | `/reports/usage` | Báo cáo sử dụng kết nối và bộ điều hợp |
| API-05-093 | GET | `/internal/health/states` | Trạng thái sức khỏe cho PH-04 và PH-13 |

</details>

### PH-06 · Dữ liệu chủ

<details><summary>openapi-mdm.yaml · 126 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-06-001 | GET | `/domains` | Danh sách, tìm kiếm domain |
| API-06-002 | GET | `/domains/{domainCode}` | Chi tiết domain |
| API-06-003 | POST | `/domains` | Tạo domain |
| API-06-004 | GET | `/domains/{domainCode}/model-versions` | Danh sách phiên bản mô hình |
| API-06-005 | POST | `/domains/{domainCode}/model-versions` | Tạo phiên bản mô hình nháp |
| API-06-006 | PUT | `/domains/{domainCode}/model-versions/{version}` | Sửa phiên bản mô hình nháp |
| API-06-007 | GET | `/domains/{domainCode}/model-versions/{version}/diff` | So sánh hai phiên bản mô hình |
| API-06-008 | POST | `/domains/{domainCode}/model-versions/{version}:submit` | Gửi duyệt phiên bản mô hình |
| API-06-009 | POST | `/domains/{domainCode}/model-versions/{version}:approve` | Duyệt phiên bản mô hình |
| API-06-010 | POST | `/domains/{domainCode}/model-versions/{version}:reject` | Từ chối phiên bản mô hình |
| API-06-011 | POST | `/domains/{domainCode}:suspend` | Tạm ngừng domain |
| API-06-012 | POST | `/domains:install-baseline` | Nạp gói domain nền |
| API-06-013 | POST | `/identifier-rules:test` | Thử bộ kiểm tra khóa định danh |
| API-06-014 | GET | `/sources` | Danh sách nguồn |
| API-06-015 | POST | `/sources` | Đăng ký nguồn |
| API-06-016 | PATCH | `/sources/{sourceCode}` | Sửa nguồn |
| API-06-017 | POST | `/sources/{sourceCode}:suspend` | Tạm ngừng nguồn |
| API-06-018 | GET | `/domains/{domainCode}/source-priorities` | Bảng ưu tiên nguồn hiện hành |
| API-06-019 | POST | `/domains/{domainCode}/source-priorities:propose` | Đề nghị thứ tự ưu tiên nguồn |
| API-06-020 | POST | `/source-priority-proposals/{proposalId}:approve` | Duyệt đề nghị ưu tiên nguồn |
| API-06-021 | POST | `/domains/{domainCode}/candidates` | Nạp bản ghi ứng viên qua API |
| API-06-022 | POST | `/internal/domains/{domainCode}/candidates` | Nạp bản ghi ứng viên qua luồng PH-04 |
| API-06-023 | POST | `/domains/{domainCode}/candidate-files` | Tải tệp lô lên để xem trước |
| API-06-024 | POST | `/candidate-files/{fileId}:confirm` | Xác nhận nạp tệp lô |
| API-06-025 | GET | `/candidate-files/{fileId}` | Trạng thái tệp lô |
| API-06-026 | GET | `/domains/{domainCode}/candidates` | Danh sách bản ghi ứng viên |
| API-06-027 | GET | `/domains/{domainCode}/candidates/{candidateId}` | Chi tiết bản ghi ứng viên |
| API-06-028 | POST | `/domains/{domainCode}/candidates:reprocess` | Xử lý lại ứng viên |
| API-06-029 | POST | `/normalization:preview` | Xem trước chuẩn hóa |
| API-06-030 | GET | `/domains/{domainCode}/rule-sets` | Danh sách bộ quy tắc đối sánh |
| API-06-031 | POST | `/domains/{domainCode}/rule-sets` | Tạo bộ quy tắc nháp |
| API-06-032 | PUT | `/domains/{domainCode}/rule-sets/{version}` | Sửa bộ quy tắc nháp |
| API-06-033 | POST | `/domains/{domainCode}/rule-sets/{version}:dry-run` | Chạy thử bộ quy tắc trên mẫu |
| API-06-034 | POST | `/domains/{domainCode}/rule-sets/{version}:evaluate` | Đo precision, recall của bộ quy tắc |
| API-06-035 | POST | `/domains/{domainCode}/rule-sets/{version}:submit` | Gửi duyệt bộ quy tắc |
| API-06-036 | GET | `/domains/{domainCode}/rule-sets/{version}/blocking-stats` | Thống kê khóa gom nhóm |
| API-06-037 | GET | `/domains/{domainCode}/label-sets` | Danh sách tập nhãn |
| API-06-038 | POST | `/domains/{domainCode}/label-sets` | Tạo tập nhãn |
| API-06-039 | POST | `/label-sets/{labelSetCode}/pairs` | Thêm cặp nhãn vào tập |
| API-06-040 | GET | `/domains/{domainCode}/accuracy-reports` | Danh sách báo cáo độ chính xác |
| API-06-041 | GET | `/match-jobs` | Danh sách job |
| API-06-042 | POST | `/domains/{domainCode}/match-jobs` | Tạo job đối sánh lô |
| API-06-043 | GET | `/match-jobs/{jobId}` | Chi tiết job |
| API-06-044 | POST | `/match-jobs/{jobId}:cancel` | Hủy job |
| API-06-045 | GET | `/stewardship/items` | Danh sách mục hàng đợi |
| API-06-046 | GET | `/stewardship/items/{itemId}` | So sánh cạnh nhau hai bản ghi |
| API-06-047 | POST | `/stewardship/items/{itemId}:claim` | Nhận mục hàng đợi |
| API-06-048 | POST | `/stewardship/items/{itemId}:decide` | Quyết định khớp, không khớp, hoãn |
| API-06-049 | POST | `/stewardship/items/{itemId}:approve` | Duyệt bốn mắt hợp nhất rủi ro cao |
| API-06-050 | GET | `/stewardship/stats` | Thống kê hàng đợi |
| API-06-051 | GET | `/domains/{domainCode}/survivorship-rules` | Cấu hình sống sót hiện hành |
| API-06-052 | PUT | `/domains/{domainCode}/survivorship-rules` | Soạn cấu hình sống sót |
| API-06-053 | POST | `/domains/{domainCode}/survivorship-rules:submit` | Gửi duyệt cấu hình sống sót |
| API-06-054 | POST | `/domains/{domainCode}/survivorship-rules:impact` | Xem trước tác động của cấu hình sống sót |
| API-06-055 | POST | `/domains/{domainCode}/survivorship-rules:reapply` | Áp lại sống sót hàng loạt |
| API-06-056 | GET | `/domains/{domainCode}/golden-records/{goldenId}` | Chi tiết bản ghi vàng |
| API-06-057 | PATCH | `/domains/{domainCode}/golden-records/{goldenId}/attributes` | Sửa tay thuộc tính bản ghi vàng |
| API-06-058 | POST | `/domains/{domainCode}/golden-records:merge` | Hợp nhất bản ghi vàng thủ công |
| API-06-059 | POST | `/domains/{domainCode}/golden-records/{goldenId}:split` | Tách bản ghi vàng |
| API-06-060 | POST | `/operations/{operationId}:undo` | Hoàn tác thao tác |
| API-06-061 | POST | `/operations/{operationId}:approve` | Duyệt thao tác rủi ro cao |
| API-06-062 | POST | `/domains/{domainCode}/golden-records/{goldenId}:retire` | Ngừng bản ghi vàng |
| API-06-063 | GET | `/domains/{domainCode}/golden-records/{goldenId}/history` | Lịch sử phiên bản bản ghi vàng |
| API-06-064 | GET | `/domains/{domainCode}/golden-records/{goldenId}/history/{version}` | Một phiên bản lịch sử và so sánh |
| API-06-065 | GET | `/domains/{domainCode}/golden-records/{goldenId}/lineage` | Truy nguồn gốc thuộc tính |
| API-06-066 | GET | `/domains/{domainCode}/golden-records/{goldenId}/xrefs` | Liên kết chéo của bản ghi vàng |
| API-06-067 | POST | `/domains/{domainCode}/golden-records/{goldenId}/xrefs/{xrefId}:detach` | Gỡ liên kết chéo |
| API-06-068 | GET | `/domains/{domainCode}/xrefs/{sourceCode}/{sourceKey}` | Tra ID vàng theo ID nguồn |
| API-06-069 | POST | `/domains/{domainCode}/xrefs:batch-lookup` | Tra hàng loạt liên kết chéo |
| API-06-070 | POST | `/domains/{domainCode}/golden-records:lookup` | Tra cứu bản ghi vàng theo ID hoặc khóa định danh |
| API-06-071 | POST | `/domains/{domainCode}:resolve` | Giải quyết bản ghi trực tuyến (resolve) |
| API-06-072 | POST | `/domains/{domainCode}/golden-records:search` | Tìm kiếm bản ghi vàng theo thuộc tính |
| API-06-073 | POST | `/domains/{domainCode}/exports` | Đề nghị xuất dữ liệu chủ |
| API-06-074 | GET | `/exports/{exportId}` | Trạng thái yêu cầu xuất |
| API-06-075 | POST | `/exports/{exportId}:approve` | Chấp thuận yêu cầu xuất |
| API-06-076 | GET | `/exports/{exportId}/file` | Tải tệp xuất |
| API-06-077 | GET | `/update-subscriptions` | Danh sách đăng ký nhận cập nhật |
| API-06-078 | POST | `/update-subscriptions` | Đăng ký nhận cập nhật cho HTTT |
| API-06-079 | POST | `/update-subscriptions/{subscriptionId}:approve` | Chấp thuận đăng ký nhận cập nhật |
| API-06-080 | GET | `/national-sync/status` | Trạng thái đồng bộ quốc gia |
| API-06-081 | POST | `/national-sync/runs` | Chạy đồng bộ quốc gia thủ công |
| API-06-082 | POST | `/national-sync:pause` | Tạm dừng đồng bộ quốc gia |
| API-06-083 | GET | `/national-sync/discrepancies` | Danh sách lệch đồng bộ quốc gia |
| API-06-084 | POST | `/national-sync/discrepancies:resolve` | Xử lý lệch đồng bộ quốc gia |
| API-06-085 | GET | `/dashboard/metrics` | Chỉ số dashboard dữ liệu chủ |
| API-06-086 | GET | `/job-schedules` | Danh sách lịch job |
| API-06-087 | PUT | `/job-schedules/{jobType}` | Sửa lịch job |
| API-06-088 | GET | `/processing-logs` | Nhật ký xử lý |
| API-06-089 | GET | `/access-logs` | Nhật ký truy cập |
| API-06-090 | POST | `/subject-requests` | Tiếp nhận yêu cầu của chủ thể dữ liệu |
| API-06-091 | GET | `/subject-requests/{requestId}` | Chi tiết yêu cầu của chủ thể dữ liệu |
| API-06-092 | POST | `/subject-requests/{requestId}:complete` | Hoàn tất yêu cầu của chủ thể dữ liệu |
| API-06-093 | GET | `/retention-policies` | Danh sách chính sách lưu giữ |
| API-06-094 | PUT | `/retention-policies/{objectType}` | Sửa chính sách lưu giữ |
| API-06-095 | GET | `/settings` | Danh sách tham số phân hệ |
| API-06-096 | PUT | `/settings` | Sửa tham số phân hệ |
| API-06-097 | POST | `/domains/{domainCode}:resume` | Tiếp tục domain |
| API-06-098 | POST | `/domains/{domainCode}:retire` | Ngừng domain |
| API-06-099 | POST | `/sources/{sourceCode}:resume` | Tiếp tục nguồn |
| API-06-100 | POST | `/sources/{sourceCode}:retire` | Ngừng nguồn |
| API-06-101 | POST | `/source-priority-proposals/{proposalId}:reject` | Từ chối đề nghị ưu tiên nguồn |
| API-06-102 | POST | `/domains/{domainCode}/candidates:discard` | Loại bỏ ứng viên |
| API-06-103 | POST | `/domains/{domainCode}/rule-sets/{version}:approve` | Duyệt bộ quy tắc |
| API-06-104 | POST | `/domains/{domainCode}/rule-sets/{version}:reject` | Từ chối bộ quy tắc |
| API-06-105 | POST | `/match-jobs/{jobId}:rerun` | Chạy lại job |
| API-06-106 | POST | `/match-jobs/{jobId}:confirm` | Xác nhận job vượt ngưỡng an toàn |
| API-06-107 | POST | `/stewardship/items/{itemId}:release` | Trả mục hàng đợi |
| API-06-108 | POST | `/stewardship/items/{itemId}:assign` | Phân công mục hàng đợi |
| API-06-109 | POST | `/stewardship/items/{itemId}:reject` | Từ chối hợp nhất rủi ro cao |
| API-06-110 | POST | `/domains/{domainCode}/survivorship-rules:approve` | Duyệt cấu hình sống sót |
| API-06-111 | POST | `/domains/{domainCode}/survivorship-rules:reject` | Từ chối cấu hình sống sót |
| API-06-112 | POST | `/operations/{operationId}:reject` | Từ chối thao tác rủi ro cao |
| API-06-113 | POST | `/domains/{domainCode}/golden-records/{goldenId}:restore` | Khôi phục bản ghi vàng |
| API-06-114 | POST | `/exports/{exportId}:reject` | Từ chối yêu cầu xuất |
| API-06-115 | POST | `/update-subscriptions/{subscriptionId}:suspend` | Tạm ngừng đăng ký nhận cập nhật |
| API-06-116 | POST | `/update-subscriptions/{subscriptionId}:resume` | Tiếp tục đăng ký nhận cập nhật |
| API-06-117 | POST | `/update-subscriptions/{subscriptionId}:revoke` | Thu hồi đăng ký nhận cập nhật |
| API-06-118 | POST | `/national-sync:resume` | Tiếp tục đồng bộ quốc gia |
| API-06-119 | POST | `/subject-requests/{requestId}:forward` | Chuyển yêu cầu sửa tới nguồn |
| API-06-120 | POST | `/subject-requests/{requestId}:reject` | Từ chối yêu cầu của chủ thể dữ liệu |
| API-06-121 | POST | `/stewardship/items/{itemId}:reopen` | Mở lại quyết định hàng đợi |
| API-06-122 | GET | `/domains/{domainCode}/golden-records/{goldenId}/operations` | Danh sách thao tác của bản ghi vàng |
| API-06-123 | POST | `/label-sets/{labelSetCode}:lock` | Khóa tập nhãn kiểm chứng |
| API-06-124 | POST | `/stewardship/items:claim-next` | Nhận mục hàng đợi tiếp theo |
| API-06-125 | POST | `/subject-requests/{requestId}:lift-restriction` | Gỡ hạn chế xử lý dữ liệu |
| API-06-126 | POST | `/internal/stewardship/items:from-dq` | Tạo mục hàng đợi từ phát hiện chất lượng (PH-08) |

</details>

### PH-07 · Danh mục dùng chung

<details><summary>openapi-rdm.yaml · 77 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-07-001 | GET | `/catalogs` | Danh sách danh mục |
| API-07-002 | POST | `/catalogs` | Tạo danh mục kèm bản nháp phiên bản 1 |
| API-07-003 | GET | `/catalogs/{catalogCode}` | Chi tiết danh mục |
| API-07-004 | PATCH | `/catalogs/{catalogCode}` | Cập nhật thông tin danh mục |
| API-07-005 | DELETE | `/catalogs/{catalogCode}` | Xóa danh mục chưa phát hành |
| API-07-006 | POST | `/catalogs/{catalogCode}:retire` | Ngừng hiệu lực danh mục |
| API-07-007 | GET | `/catalog-groups` | Cây nhóm danh mục |
| API-07-008 | POST | `/catalog-groups` | Tạo nhóm danh mục |
| API-07-009 | PATCH | `/catalog-groups/{groupId}` | Sửa nhóm danh mục |
| API-07-010 | DELETE | `/catalog-groups/{groupId}` | Xóa nhóm rỗng |
| API-07-011 | GET | `/catalogs/{catalogCode}/versions` | Danh sách phiên bản |
| API-07-012 | POST | `/catalogs/{catalogCode}/versions` | Tạo bản nháp từ phiên bản hiện hành |
| API-07-013 | GET | `/catalogs/{catalogCode}/versions/{versionRef}` | Chi tiết phiên bản |
| API-07-014 | PATCH | `/catalogs/{catalogCode}/versions/{versionRef}` | Sửa ngày hiệu lực, căn cứ, ghi chú của bản nháp |
| API-07-015 | DELETE | `/catalogs/{catalogCode}/versions/{versionRef}` | Hủy bản nháp |
| API-07-016 | POST | `/catalogs/{catalogCode}/versions/{versionRef}:validate` | Kiểm tra hợp lệ toàn bản nháp |
| API-07-017 | POST | `/catalogs/{catalogCode}/versions/{versionRef}:submit` | Trình duyệt phiên bản |
| API-07-018 | POST | `/catalogs/{catalogCode}/versions/{versionRef}:approve` | Duyệt phiên bản |
| API-07-019 | POST | `/catalogs/{catalogCode}/versions/{versionRef}:reject` | Từ chối phiên bản |
| API-07-020 | POST | `/catalogs/{catalogCode}/versions/{versionRef}:publish` | Phát hành phiên bản |
| API-07-021 | GET | `/catalogs/{catalogCode}/versions/{versionRef}/diff` | So sánh hai phiên bản |
| API-07-022 | GET | `/catalogs/{catalogCode}/versions/{versionRef}/attributes` | Danh sách thuộc tính của phiên bản |
| API-07-023 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/attributes` | Thêm thuộc tính vào bản nháp |
| API-07-024 | PATCH | `/catalogs/{catalogCode}/versions/{versionRef}/attributes/{attrCode}` | Sửa thuộc tính trên bản nháp |
| API-07-025 | DELETE | `/catalogs/{catalogCode}/versions/{versionRef}/attributes/{attrCode}` | Xóa thuộc tính khỏi bản nháp |
| API-07-026 | GET | `/catalogs/{catalogCode}/versions/{versionRef}/items` | Bản ghi của một phiên bản (quản trị) |
| API-07-027 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/items` | Thêm bản ghi vào bản nháp |
| API-07-028 | PATCH | `/catalogs/{catalogCode}/versions/{versionRef}/items/{itemCode}` | Sửa bản ghi trên bản nháp |
| API-07-029 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/items/{itemCode}:deprecate` | Ngừng dùng bản ghi, ghi mã thay thế |
| API-07-030 | DELETE | `/catalogs/{catalogCode}/versions/{versionRef}/items/{itemCode}` | Xóa bản ghi mới thêm trong bản nháp |
| API-07-031 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/items:batch` | Nhập lô bản ghi vào bản nháp (≤ 5.000 thao tác) |
| API-07-032 | GET | `/catalogs/{catalogCode}/import-template` | Tải tệp mẫu nhập theo lược đồ |
| API-07-033 | POST | `/import-jobs` | Tải tệp và tạo tác vụ nhập (pha 1) |
| API-07-034 | GET | `/import-jobs/{jobId}` | Trạng thái, tóm tắt và xem trước tác vụ nhập |
| API-07-035 | GET | `/import-jobs/{jobId}/rows` | Dòng xem trước hoặc báo cáo lỗi |
| API-07-036 | POST | `/import-jobs/{jobId}:commit` | Ghi kết quả nhập vào bản nháp (pha 2) |
| API-07-037 | POST | `/import-jobs/{jobId}:cancel` | Hủy tác vụ nhập |
| API-07-038 | POST | `/export-jobs` | Xuất phiên bản danh mục |
| API-07-039 | GET | `/export-jobs/{jobId}` | Trạng thái tác vụ xuất và URL tải |
| API-07-040 | GET | `/jobs` | Lịch sử tác vụ nhập xuất |
| API-07-041 | GET | `/catalogs/{catalogCode}/items` | Lấy toàn bộ bản ghi hiệu lực (con trỏ) |
| API-07-042 | GET | `/catalogs/{catalogCode}/items/{itemCode}` | Tra một mã tại thời điểm |
| API-07-043 | POST | `/catalogs/{catalogCode}/items:lookup` | Tra lô tối đa 500 mã |
| API-07-044 | GET | `/catalogs/{catalogCode}/tree` | Lấy cây hoặc nhánh con |
| API-07-045 | GET | `/catalogs/{catalogCode}/items:search` | Tìm kiếm không dấu trong danh mục |
| API-07-046 | GET | `/catalogs/{catalogCode}/changes` | Lấy thay đổi kể từ một phiên bản (delta) |
| API-07-047 | POST | `/catalogs/{catalogCode}/items:query` | Truy vấn có cấu trúc bằng DSL JSON |
| API-07-048 | GET | `/catalogs/{catalogCode}/schema` | Lược đồ danh mục và JSON Schema |
| API-07-049 | GET | `/catalogs/{catalogCode}/snapshots/{versionRef}` | Tải ảnh chụp phiên bản (chuyển hướng tới URL ký sẵn) |
| API-07-050 | GET | `/catalogs/{catalogCode}/items/{itemCode}/lineage` | Dòng lịch sử của một bản ghi |
| API-07-051 | POST | `/admin-units:convert` | Chuyển mã ĐVHC cũ sang mới (lô ≤ 1.000) |
| API-07-052 | GET | `/catalogs/{catalogCode}/versions/{versionRef}/successions` | Sự kiện sắp xếp ghi nhận trong phiên bản |
| API-07-053 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/successions` | Ghi sự kiện sắp xếp vào bản nháp |
| API-07-054 | DELETE | `/catalogs/{catalogCode}/versions/{versionRef}/successions/{successionId}` | Xóa sự kiện sắp xếp trong bản nháp |
| API-07-055 | GET | `/sync-sources` | Danh sách nguồn đồng bộ |
| API-07-056 | POST | `/sync-sources` | Tạo nguồn đồng bộ (đăng ký đồng bộ danh mục quốc gia) |
| API-07-057 | PATCH | `/sync-sources/{sourceId}` | Sửa nguồn đồng bộ |
| API-07-058 | POST | `/sync-sources/{sourceId}:run` | Chạy đồng bộ ngay |
| API-07-059 | GET | `/sync-runs` | Lịch sử lần chạy đồng bộ |
| API-07-060 | GET | `/sync-runs/{runId}` | Chi tiết lần chạy và danh sách thay đổi |
| API-07-061 | POST | `/sync-runs/{runId}:accept` | Xác nhận áp dụng thay đổi phá vỡ |
| API-07-062 | POST | `/sync-runs/{runId}:reject` | Từ chối thay đổi từ nguồn quốc gia |
| API-07-063 | GET | `/national-catalogs` | Khám phá danh mục quốc gia trên NDXP |
| API-07-064 | GET | `/code-systems` | Danh sách hệ thống mã ngoài |
| API-07-065 | POST | `/code-systems` | Tạo hệ thống mã ngoài |
| API-07-066 | PATCH | `/code-systems/{csCode}` | Sửa hệ thống mã ngoài |
| API-07-067 | GET | `/catalogs/{catalogCode}/mappings` | Bảng ánh xạ mã của danh mục |
| API-07-068 | PUT | `/catalogs/{catalogCode}/mappings/{csCode}` | Ghi lô ánh xạ (upsert) |
| API-07-069 | DELETE | `/catalogs/{catalogCode}/mappings/{csCode}/{mappingId}` | Xóa ánh xạ |
| API-07-070 | POST | `/mappings:translate` | Chuyển mã qua bảng ánh xạ (lô ≤ 500) |
| API-07-071 | GET | `/catalogs/{catalogCode}/mappings/{csCode}/coverage` | Độ phủ ánh xạ |
| API-07-072 | GET | `/catalogs/{catalogCode}/history` | Lịch sử kiểm toán của danh mục |
| API-07-073 | POST | `/tenants/{tenantId}:seed` | Nạp gói danh mục nền cho tenant mới |
| API-07-074 | POST | `/catalogs/{catalogCode}/proposals` | Đề xuất bổ sung bản ghi lên danh mục quốc gia |
| API-07-075 | GET | `/catalogs/{catalogCode}/access-grants` | Danh sách HTTT được cấp quyền khai thác |
| API-07-077 | POST | `/catalogs/{catalogCode}/versions/{versionRef}/items/{itemCode}:restore` | Khôi phục bản ghi đã ngừng dùng trong bản nháp |
| API-07-079 | PUT | `/catalogs/{catalogCode}/access-grants` | Thay toàn bộ danh sách cấp quyền khai thác |

</details>

### PH-08 · Chất lượng dữ liệu

<details><summary>openapi-dq.yaml · 132 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-08-001 | GET | `/domains` | Danh sách miền chất lượng |
| API-08-002 | POST | `/domains` | Khai báo miền chất lượng |
| API-08-003 | GET | `/domains/{domainCode}` | Chi tiết miền chất lượng |
| API-08-004 | PATCH | `/domains/{domainCode}` | Sửa miền chất lượng |
| API-08-005 | GET | `/assets` | Danh sách đối tượng đo |
| API-08-006 | POST | `/assets` | Đăng ký đối tượng đo |
| API-08-007 | GET | `/assets/{assetCode}` | Chi tiết đối tượng đo |
| API-08-008 | PATCH | `/assets/{assetCode}` | Sửa đối tượng đo |
| API-08-009 | POST | `/assets/{assetCode}:activate` | Kích hoạt đối tượng đo |
| API-08-010 | POST | `/assets/{assetCode}:suspend` | Tạm ngừng đối tượng đo |
| API-08-011 | POST | `/assets/{assetCode}:resume` | Tiếp tục đối tượng đo |
| API-08-012 | POST | `/assets/{assetCode}:retire` | Ngừng đối tượng đo |
| API-08-013 | GET | `/assets/{assetCode}/fields` | Danh sách trường và CDE của đối tượng |
| API-08-014 | PUT | `/assets/{assetCode}/fields/{fieldPath}` | Khai báo trường và CDE |
| API-08-015 | POST | `/assets/{assetCode}/fields:sync-classification` | Đồng bộ phân loại trường từ PH-09 |
| API-08-016 | GET | `/sources/mdm-domains` | Domain PH-06 có thể đo |
| API-08-017 | GET | `/sources/rdm-catalogs` | Danh mục PH-07 có thể đo |
| API-08-018 | POST | `/sources/connections/{connectionCode}:discover` | Khám phá bảng của kết nối PH-05 |
| API-08-019 | POST | `/assets/{assetCode}/profile-runs` | Chạy hồ sơ dữ liệu |
| API-08-020 | GET | `/assets/{assetCode}/profile-runs` | Danh sách lần hồ sơ của đối tượng |
| API-08-021 | GET | `/profile-runs/{runId}` | Chi tiết lần hồ sơ |
| API-08-022 | GET | `/profile-runs/{runId}/columns` | Thống kê cột của lần hồ sơ |
| API-08-023 | POST | `/profile-runs/{runId}:suggest-rules` | Gợi ý quy tắc từ hồ sơ |
| API-08-024 | POST | `/internal/profile-metrics` | Nhận chỉ số hồ sơ từ PH-05 |
| API-08-025 | GET | `/rule-sets` | Danh sách bộ quy tắc |
| API-08-026 | POST | `/rule-sets` | Tạo bộ quy tắc |
| API-08-027 | GET | `/rule-sets/{ruleSetCode}` | Chi tiết bộ quy tắc |
| API-08-028 | GET | `/rule-sets/{ruleSetCode}/versions` | Danh sách phiên bản bộ quy tắc |
| API-08-029 | POST | `/rule-sets/{ruleSetCode}/versions` | Tạo phiên bản nháp |
| API-08-030 | GET | `/rule-sets/{ruleSetCode}/versions/{version}` | Chi tiết phiên bản kèm quy tắc |
| API-08-031 | POST | `/rule-sets/{ruleSetCode}/versions/{version}/rules` | Thêm quy tắc vào phiên bản nháp |
| API-08-032 | PUT | `/rule-sets/{ruleSetCode}/versions/{version}/rules/{ruleCode}` | Sửa quy tắc trong phiên bản nháp |
| API-08-033 | DELETE | `/rule-sets/{ruleSetCode}/versions/{version}/rules/{ruleCode}` | Xóa quy tắc khỏi phiên bản nháp |
| API-08-034 | POST | `/rules:validate-expression` | Kiểm biểu thức CEL, vị từ SQL |
| API-08-035 | GET | `/rule-templates` | Danh sách quy tắc mẫu |
| API-08-036 | POST | `/rule-templates` | Tạo quy tắc mẫu |
| API-08-037 | POST | `/rule-sets/{ruleSetCode}/versions/{version}:dry-run` | Chạy thử phiên bản trên mẫu |
| API-08-038 | POST | `/rule-sets/{ruleSetCode}/versions/{version}:submit` | Gửi duyệt phiên bản |
| API-08-039 | POST | `/rule-sets/{ruleSetCode}/versions/{version}:approve` | Duyệt phiên bản |
| API-08-040 | POST | `/rule-sets/{ruleSetCode}/versions/{version}:reject` | Từ chối phiên bản |
| API-08-041 | POST | `/rule-sets/{ruleSetCode}/versions/{version}:activate` | Kích hoạt phiên bản |
| API-08-042 | POST | `/rule-sets/{ruleSetCode}:retire` | Ngừng bộ quy tắc |
| API-08-043 | GET | `/rule-sets/{ruleSetCode}/versions/{version}/diff` | So sánh hai phiên bản |
| API-08-044 | POST | `/rule-sets/{ruleSetCode}:copy` | Sao chép bộ quy tắc |
| API-08-045 | GET | `/rule-sets/{ruleSetCode}/versions/{version}/export` | Xuất phiên bản YAML, JSON |
| API-08-046 | POST | `/rule-sets:import` | Nhập bộ quy tắc từ tệp |
| API-08-047 | GET | `/weight-configs` | Danh sách cấu hình trọng số |
| API-08-048 | POST | `/weight-configs` | Tạo cấu hình trọng số nháp |
| API-08-049 | PUT | `/weight-configs/{configId}` | Sửa cấu hình trọng số nháp |
| API-08-050 | POST | `/weight-configs/{configId}:submit` | Gửi duyệt cấu hình trọng số |
| API-08-051 | POST | `/weight-configs/{configId}:approve` | Duyệt cấu hình trọng số |
| API-08-052 | POST | `/weight-configs/{configId}:reject` | Từ chối cấu hình trọng số |
| API-08-053 | GET | `/rules` | Tìm quy tắc trong toàn tenant |
| API-08-054 | GET | `/schedules` | Danh sách lịch đo |
| API-08-055 | POST | `/schedules` | Tạo lịch đo |
| API-08-056 | PATCH | `/schedules/{scheduleId}` | Sửa lịch đo |
| API-08-057 | POST | `/schedules/{scheduleId}:pause` | Tạm dừng lịch đo |
| API-08-058 | POST | `/schedules/{scheduleId}:resume` | Tiếp tục lịch đo |
| API-08-059 | POST | `/scans` | Chạy đo theo yêu cầu |
| API-08-060 | GET | `/scans` | Danh sách lần đo |
| API-08-061 | GET | `/scans/{scanId}` | Chi tiết lần đo |
| API-08-062 | POST | `/scans/{scanId}:cancel` | Hủy lần đo |
| API-08-063 | POST | `/scans/{scanId}:rerun` | Chạy lại lần đo |
| API-08-064 | GET | `/scans/{scanId}/rule-results` | Kết quả theo quy tắc của lần đo |
| API-08-065 | GET | `/scans/{scanId}/score` | Điểm và điểm chiều của lần đo |
| API-08-066 | GET | `/assets/{assetCode}/score-history` | Lịch sử điểm của đối tượng |
| API-08-067 | GET | `/scans/{scanId}/tasks` | Tác vụ phân mảnh của lần đo |
| API-08-068 | POST | `/checks:evaluate` | Kiểm tra trực tuyến một bản ghi |
| API-08-069 | POST | `/checks:evaluate-batch` | Kiểm tra trực tuyến lô bản ghi |
| API-08-070 | GET | `/inline-stats` | Thống kê kiểm tra trực tuyến |
| API-08-071 | PUT | `/assets/{assetCode}/inline-config` | Cấu hình kiểm tra trực tuyến |
| API-08-072 | GET | `/assets/{assetCode}/inline-config` | Xem cấu hình kiểm tra trực tuyến |
| API-08-073 | GET | `/findings` | Danh sách bản ghi lỗi |
| API-08-074 | GET | `/findings/{findingId}` | Chi tiết bản ghi lỗi |
| API-08-075 | POST | `/findings:export` | Đề nghị xuất bản ghi lỗi |
| API-08-076 | POST | `/exports/{exportId}:approve` | Chấp thuận hoặc từ chối xuất |
| API-08-077 | GET | `/exports/{exportId}` | Trạng thái và liên kết tải tệp xuất |
| API-08-078 | GET | `/finding-groups` | Nhóm bản ghi lỗi |
| API-08-079 | POST | `/waivers` | Đề nghị ngoại lệ chấp nhận |
| API-08-080 | GET | `/waivers` | Danh sách ngoại lệ |
| API-08-081 | POST | `/waivers/{waiverId}:approve` | Duyệt ngoại lệ |
| API-08-082 | POST | `/waivers/{waiverId}:reject` | Từ chối ngoại lệ |
| API-08-083 | POST | `/waivers/{waiverId}:revoke` | Thu hồi ngoại lệ |
| API-08-084 | POST | `/issues` | Mở phiếu khắc phục |
| API-08-085 | GET | `/issues` | Danh sách phiếu khắc phục |
| API-08-086 | GET | `/issues/{issueCode}` | Chi tiết phiếu khắc phục |
| API-08-087 | POST | `/issues/{issueCode}:assign` | Phân công phiếu |
| API-08-088 | POST | `/issues/{issueCode}:start` | Bắt đầu xử lý phiếu |
| API-08-089 | POST | `/issues/{issueCode}/activities` | Thêm trao đổi vào phiếu |
| API-08-090 | POST | `/issues/{issueCode}:mark-fixed` | Báo đã sửa |
| API-08-091 | POST | `/issues/{issueCode}:verify` | Xác nhận, đo kiểm chứng |
| API-08-092 | POST | `/issues/{issueCode}:reject` | Từ chối phiếu |
| API-08-093 | POST | `/issues/{issueCode}:transfer` | Chuyển phiếu sang tổ chức khác |
| API-08-094 | POST | `/issues/{issueCode}:escalate` | Leo thang phiếu |
| API-08-095 | POST | `/issues/{issueCode}:send-to-steward` | Chuyển lỗi bản ghi vàng sang steward PH-06 |
| API-08-096 | POST | `/issues/{issueCode}:cancel` | Hủy phiếu |
| API-08-097 | GET | `/issues/{issueCode}/activities` | Lịch sử trao đổi của phiếu |
| API-08-098 | GET | `/alert-rules` | Danh sách quy tắc cảnh báo |
| API-08-099 | POST | `/alert-rules` | Tạo quy tắc cảnh báo |
| API-08-100 | PUT | `/alert-rules/{alertRuleCode}` | Sửa quy tắc cảnh báo |
| API-08-101 | GET | `/alerts` | Danh sách cảnh báo |
| API-08-102 | POST | `/alerts/{alertId}:acknowledge` | Xác nhận cảnh báo |
| API-08-103 | POST | `/alerts/{alertId}:silence` | Tắt tiếng cảnh báo |
| API-08-104 | GET | `/dashboard` | Bảng điều khiển chất lượng |
| API-08-105 | GET | `/scorecards` | Thẻ điểm theo phạm vi |
| API-08-106 | GET | `/scorecards/assets/{assetCode}` | Thẻ điểm của một đối tượng đo |
| API-08-107 | POST | `/reports` | Tạo báo cáo |
| API-08-108 | GET | `/reports` | Danh sách báo cáo |
| API-08-109 | GET | `/reports/{reportCode}` | Chi tiết báo cáo |
| API-08-110 | PATCH | `/reports/{reportCode}` | Sửa báo cáo nháp |
| API-08-111 | POST | `/reports/{reportCode}:submit` | Gửi duyệt báo cáo |
| API-08-112 | POST | `/reports/{reportCode}:approve` | Duyệt và công bố báo cáo |
| API-08-113 | POST | `/reports/{reportCode}:reject` | Từ chối báo cáo |
| API-08-114 | POST | `/reports/{reportCode}:withdraw` | Thu hồi báo cáo |
| API-08-115 | POST | `/reports:check-annual-readiness` | Kiểm điều kiện báo cáo năm |
| API-08-116 | POST | `/reports/{reportCode}/exports` | Xuất báo cáo PDF, XLSX |
| API-08-117 | GET | `/reports/{reportCode}/exports/{exportId}` | Tải tệp xuất báo cáo |
| API-08-118 | POST | `/reports/{reportCode}:sign` | Ký số báo cáo |
| API-08-119 | GET | `/report-subscriptions` | Danh sách đăng ký nhận báo cáo |
| API-08-120 | POST | `/report-subscriptions` | Đăng ký nhận báo cáo |
| API-08-121 | DELETE | `/report-subscriptions/{subscriptionId}` | Hủy đăng ký nhận báo cáo |
| API-08-122 | GET | `/kpi/snapshots` | Ảnh chụp KPI đã đẩy sang PH-16 |
| API-08-123 | GET | `/settings` | Xem tham số chất lượng của tenant |
| API-08-124 | PUT | `/settings` | Sửa tham số chất lượng của tenant |
| API-08-125 | GET | `/retention-runs` | Lịch sử chạy dọn dữ liệu |
| API-08-126 | POST | `/retention-runs:preview` | Xem trước dọn dữ liệu |
| API-08-127 | GET | `/audit-events` | Nhật ký kiểm toán PH-08 |
| API-08-128 | GET | `/platform/benchmarks` | So sánh liên tenant ẩn danh |
| API-08-129 | POST | `/findings:search` | Tìm bản ghi lỗi theo khóa bản ghi |
| API-08-130 | POST | `/assets/{assetCode}:enable-incremental` | Bật đo tăng dần cho đối tượng |
| API-08-131 | POST | `/assets/{assetCode}:disable-incremental` | Tắt đo tăng dần cho đối tượng |
| API-08-132 | POST | `/weight-configs:preview` | Xem trước điểm theo trọng số và ngưỡng |

</details>

### PH-09 · Quyền riêng tư

<details><summary>openapi-privacy.yaml · 245 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-09-001 | GET | `/data-classes` | Liệt kê mức phân loại |
| API-09-002 | PATCH | `/data-classes/{code}` | Sửa chính sách log, hiển thị của mức |
| API-09-003 | GET | `/secret-labels` | Liệt kê nhãn chặn |
| API-09-004 | POST | `/secret-labels` | Đề nghị gán nhãn STATE_SECRET |
| API-09-005 | POST | `/secret-labels/{labelId}:request-release` | Đề nghị gỡ nhãn |
| API-09-006 | POST | `/secret-labels/{labelId}:approve-release` | Duyệt gỡ nhãn (người thứ hai) |
| API-09-007 | GET | `/personal-data-categories` | Liệt kê loại DLCN |
| API-09-008 | POST | `/personal-data-categories` | Thêm loại DLCN |
| API-09-009 | PATCH | `/personal-data-categories/{code}` | Sửa, ngừng loại DLCN |
| API-09-010 | GET | `/data-elements` | Liệt kê phần tử dữ liệu |
| API-09-011 | GET | `/data-elements/{elementId}` | Chi tiết phần tử |
| API-09-012 | POST | `/data-elements:register` | Đăng ký phần tử (hàng loạt) |
| API-09-013 | POST | `/data-elements:import-schema` | Nhập lược đồ OpenAPI, JSON Schema, Avro |
| API-09-014 | POST | `/data-elements:import-declarations` | Nhập khai báo MVP (@Classified, x-dh-classification) |
| API-09-015 | PUT | `/data-elements/{elementId}/classification` | Đề xuất phân loại |
| API-09-016 | POST | `/classifications/{classificationId}:confirm` | Xác nhận phân loại |
| API-09-017 | POST | `/classifications/{classificationId}:reject` | Từ chối đề xuất |
| API-09-018 | POST | `/classifications:bulk-confirm` | Xác nhận hàng loạt |
| API-09-019 | GET | `/data-elements/{elementId}/history` | Lịch sử phân loại |
| API-09-020 | POST | `/scans` | Tạo lượt quét phát hiện |
| API-09-021 | GET | `/scans` | Liệt kê lượt quét |
| API-09-022 | GET | `/scans/{scanId}` | Chi tiết lượt quét |
| API-09-023 | GET | `/scans/{scanId}/findings` | Kết quả phát hiện |
| API-09-024 | POST | `/findings/{findingId}:resolve` | Xử lý kết quả: đề xuất phân loại hoặc loại trừ |
| API-09-025 | GET | `/detectors` | Liệt kê mẫu phát hiện |
| API-09-026 | PUT | `/detectors/{detectorCode}` | Sửa mẫu phát hiện, ngưỡng |
| API-09-027 | GET | `/contract-levels` | Mức phân loại của hợp đồng |
| API-09-028 | GET | `/contract-levels/{kind}/{contractId}` | Chi tiết mức một hợp đồng |
| API-09-029 | POST | `/contract-levels:recompute` | Tính lại mức hợp đồng |
| API-09-030 | POST | `/classification-exports` | Xuất danh mục phân loại (nền) |
| API-09-031 | GET | `/classification-exports/{exportId}` | Trạng thái, tải tệp xuất |
| API-09-032 | GET | `/processing-activities` | Liệt kê hoạt động xử lý |
| API-09-033 | POST | `/processing-activities` | Tạo hoạt động xử lý |
| API-09-034 | GET | `/processing-activities/{activityId}` | Chi tiết hoạt động |
| API-09-035 | PUT | `/processing-activities/{activityId}` | Sửa bản nháp |
| API-09-036 | POST | `/processing-activities/{activityId}:submit` | Gửi duyệt |
| API-09-037 | POST | `/processing-activities/{activityId}:approve` | Duyệt, kích hoạt |
| API-09-038 | POST | `/processing-activities/{activityId}:reject` | Từ chối |
| API-09-039 | POST | `/processing-activities/{activityId}:retire` | Ngừng hoạt động |
| API-09-040 | GET | `/processing-activities/{activityId}/versions` | Phiên bản và so sánh |
| API-09-041 | GET | `/processing-activities/{activityId}/links` | Liên kết của hoạt động |
| API-09-042 | POST | `/processing-activities/{activityId}/links` | Thêm liên kết |
| API-09-043 | DELETE | `/processing-activities/{activityId}/links/{linkId}` | Gỡ liên kết |
| API-09-044 | GET | `/processing-activities:unlinked-elements` | Trường DLCN chưa thuộc hoạt động nào |
| API-09-045 | GET | `/legal-bases` | Cơ sở pháp lý |
| API-09-046 | POST | `/legal-bases` | Thêm cơ sở pháp lý |
| API-09-047 | PATCH | `/legal-bases/{code}` | Sửa, ngừng cơ sở |
| API-09-048 | GET | `/legal-documents` | Danh mục văn bản căn cứ |
| API-09-049 | POST | `/legal-documents` | Thêm văn bản căn cứ |
| API-09-050 | PATCH | `/legal-documents/{documentId}` | Sửa hiệu lực văn bản |
| API-09-051 | GET | `/ropa-templates` | Mẫu xuất sổ |
| API-09-052 | POST | `/ropa-exports` | Xuất sổ theo mẫu (nền) |
| API-09-053 | GET | `/ropa-exports/{exportId}` | Trạng thái, tải tệp |
| API-09-054 | GET | `/purposes` | Danh mục mục đích |
| API-09-055 | POST | `/purposes` | Thêm mục đích |
| API-09-056 | PATCH | `/purposes/{code}` | Sửa mục đích |
| API-09-057 | POST | `/purposes/{code}:retire` | Ngừng mục đích |
| API-09-058 | GET | `/access-requests` | Liệt kê yêu cầu khai thác |
| API-09-059 | POST | `/access-requests` | Tạo yêu cầu (nháp) |
| API-09-060 | GET | `/access-requests/{requestId}` | Chi tiết yêu cầu |
| API-09-061 | PUT | `/access-requests/{requestId}` | Sửa nháp |
| API-09-062 | POST | `/access-requests/{requestId}:submit` | Gửi thẩm định |
| API-09-063 | POST | `/access-requests/{requestId}:withdraw` | Rút yêu cầu |
| API-09-064 | GET | `/access-requests:inbox` | Hộp việc thẩm định của chủ quản |
| API-09-065 | POST | `/access-requests/{requestId}:decide` | Chấp thuận, chấp thuận có điều kiện, từ chối |
| API-09-066 | POST | `/access-requests/{requestId}:request-info` | Yêu cầu bổ sung thông tin |
| API-09-067 | GET | `/purpose-grants` | Liệt kê chấp thuận |
| API-09-068 | GET | `/purpose-grants/{grantId}` | Chi tiết chấp thuận |
| API-09-069 | POST | `/purpose-grants/{grantId}:renew` | Gia hạn |
| API-09-070 | POST | `/purpose-grants/{grantId}:amend` | Sửa trường, điều kiện, hạn ngạch |
| API-09-071 | POST | `/purpose-grants/{grantId}:suspend` | Tạm dừng |
| API-09-072 | POST | `/purpose-grants/{grantId}:resume` | Khôi phục sau tạm dừng |
| API-09-073 | POST | `/purpose-grants/{grantId}:revoke` | Thu hồi |
| API-09-074 | GET | `/policy-bundles` | Lịch sử bundle |
| API-09-075 | GET | `/policy-bundles/{bundleId}` | Chi tiết bundle, kết quả kiểm thử |
| API-09-076 | POST | `/policy-bundles:publish` | Dựng và phát hành bundle thủ công |
| API-09-077 | POST | `/policy-bundles/{bundleId}:rollback` | Quay lại bundle trước |
| API-09-078 | GET | `/policy-bundles:sync-status` | Độ trễ đồng bộ của từng điểm thực thi |
| API-09-079 | GET | `/usage-anomalies` | Liệt kê cảnh báo khai thác |
| API-09-080 | GET | `/usage-anomalies/{anomalyId}` | Chi tiết cảnh báo |
| API-09-081 | POST | `/usage-anomalies/{anomalyId}:acknowledge` | Ghi nhận đã xem |
| API-09-082 | POST | `/usage-anomalies/{anomalyId}:dismiss` | Loại trừ có lý do |
| API-09-083 | POST | `/usage-anomalies/{anomalyId}:escalate` | Chuyển thành vụ việc vi phạm |
| API-09-084 | GET | `/anomaly-rules` | Quy tắc, ngưỡng cảnh báo |
| API-09-085 | PUT | `/anomaly-rules` | Sửa ngưỡng cảnh báo |
| API-09-086 | GET | `/usage-reports` | Báo cáo khai thác theo mục đích |
| API-09-087 | POST | `/usage-reports:export` | Xuất báo cáo khai thác (nền) |
| API-09-088 | POST | `/activation-checks` | Kiểm tra điều kiện kích hoạt hợp đồng (PH-02, PH-04) |
| API-09-089 | GET | `/activation-checks:blocked` | Hợp đồng đang bị chặn kích hoạt |
| API-09-090 | GET | `/mask-types` | Kiểu che và mẫu che |
| API-09-091 | PUT | `/mask-types/{code}/patterns` | Sửa mẫu che của kiểu |
| API-09-092 | GET | `/mask-policies` | Liệt kê chính sách che |
| API-09-093 | POST | `/mask-policies` | Tạo chính sách (phiên bản nháp) |
| API-09-094 | GET | `/mask-policies/{policyId}` | Chi tiết, quy tắc, phiên bản |
| API-09-095 | PUT | `/mask-policies/{policyId}/versions/{version}` | Sửa quy tắc bản nháp |
| API-09-096 | POST | `/mask-policies/{policyId}/versions/{version}:submit` | Gửi duyệt |
| API-09-097 | POST | `/mask-policies/{policyId}/versions/{version}:approve` | Duyệt, kích hoạt |
| API-09-098 | POST | `/mask-policies/{policyId}/versions/{version}:reject` | Từ chối |
| API-09-099 | POST | `/mask-policies/{policyId}:rollback` | Quay lại phiên bản trước |
| API-09-100 | GET | `/mask-policies/{policyId}/versions/{version}/diff` | So sánh hai phiên bản |
| API-09-101 | POST | `/mask-simulations` | Mô phỏng chính sách trên dữ liệu mẫu |
| API-09-102 | POST | `/reveal-grants` | Xin xem giá trị đầy đủ có lý do |
| API-09-103 | GET | `/reveal-grants` | Lịch sử xem đầy đủ |
| API-09-104 | GET | `/log-masking-config` | Cấu hình che log |
| API-09-105 | PUT | `/log-masking-config` | Sửa cấu hình che log |
| API-09-106 | GET | `/leak-findings` | Kết quả quét rò rỉ log |
| API-09-107 | POST | `/leak-findings/{findingId}:resolve` | Xử lý kết quả rò rỉ |
| API-09-108 | POST | `/leak-scans` | Chạy quét rò rỉ ngay |
| API-09-109 | GET | `/pseudonym-domains` | Liệt kê miền giả danh |
| API-09-110 | POST | `/pseudonym-domains` | Tạo miền (kèm khóa đầu tiên) |
| API-09-111 | GET | `/pseudonym-domains/{domainCode}` | Chi tiết miền |
| API-09-112 | PATCH | `/pseudonym-domains/{domainCode}` | Sửa mô tả, chu kỳ xoay |
| API-09-113 | POST | `/pseudonym-domains/{domainCode}:suspend` | Tạm dừng miền |
| API-09-114 | POST | `/pseudonym-domains/{domainCode}:retire` | Ngừng miền |
| API-09-115 | GET | `/pseudonym-domains/{domainCode}/keys` | Phiên bản khóa của miền |
| API-09-116 | POST | `/pseudonym-domains/{domainCode}/keys:rotate` | Xoay khóa |
| API-09-117 | POST | `/pseudonym-keys/{keyId}:disable` | Ngừng khóa (chỉ giải) |
| API-09-118 | POST | `/pseudonym-keys/{keyId}:destroy` | Hủy khóa (hai người) |
| API-09-119 | POST | `/reidentification-requests` | Đề nghị khôi phục giá trị gốc |
| API-09-120 | GET | `/reidentification-requests` | Liệt kê đề nghị |
| API-09-121 | GET | `/reidentification-requests/{requestId}` | Chi tiết đề nghị |
| API-09-122 | POST | `/reidentification-requests/{requestId}:approve` | Duyệt cấp một, cấp hai |
| API-09-123 | POST | `/reidentification-requests/{requestId}:reject` | Từ chối |
| API-09-124 | POST | `/reidentification-requests/{requestId}:execute` | Thực hiện khôi phục (yêu cầu MFA) |
| API-09-125 | GET | `/anonymization-configs` | Cấu hình ẩn danh |
| API-09-126 | POST | `/anonymization-configs` | Tạo cấu hình |
| API-09-127 | GET | `/anonymization-configs/{configId}` | Chi tiết cấu hình |
| API-09-128 | PUT | `/anonymization-configs/{configId}` | Sửa bản nháp |
| API-09-129 | POST | `/anonymization-configs/{configId}:approve` | Duyệt cấu hình (bốn mắt) |
| API-09-130 | POST | `/anonymization-jobs` | Chạy ẩn danh hóa tập dữ liệu |
| API-09-131 | GET | `/anonymization-jobs` | Liệt kê job |
| API-09-132 | GET | `/anonymization-jobs/{jobId}` | Chi tiết job |
| API-09-133 | POST | `/anonymization-jobs/{jobId}:cancel` | Hủy job |
| API-09-134 | GET | `/anonymization-jobs/{jobId}/risk-report` | Báo cáo rủi ro của job |
| API-09-135 | POST | `/anonymization-jobs/{jobId}:approve-risk` | Duyệt rủi ro mức MEDIUM |
| API-09-136 | POST | `/risk-assessments` | Đánh giá rủi ro tập có sẵn |
| API-09-137 | POST | `/data-preparations` | Chuẩn bị dữ liệu cho AI, môi trường không phải PROD |
| API-09-138 | GET | `/data-preparations/{preparationId}` | Trạng thái chuẩn bị |
| API-09-139 | GET | `/data-preparations` | Liệt kê yêu cầu chuẩn bị |
| API-09-140 | GET | `/anonymized-datasets` | Liệt kê tập đã ẩn danh |
| API-09-141 | GET | `/anonymized-datasets/{datasetId}` | Chi tiết tập |
| API-09-142 | POST | `/anonymized-datasets/{datasetId}:publish` | Phát hành tập |
| API-09-143 | POST | `/anonymized-datasets/{datasetId}:withdraw` | Rút lại tập |
| API-09-144 | PUT | `/anonymized-datasets/{datasetId}/terms` | Điều kiện sử dụng, hạn dùng |
| API-09-145 | GET | `/retention-schedules` | Lịch lưu giữ |
| API-09-146 | POST | `/retention-schedules` | Tạo lịch (bản nháp) |
| API-09-147 | GET | `/retention-schedules/{scheduleId}` | Chi tiết lịch |
| API-09-148 | PUT | `/retention-schedules/{scheduleId}` | Sửa bản nháp |
| API-09-149 | POST | `/retention-schedules/{scheduleId}:submit` | Gửi duyệt |
| API-09-150 | POST | `/retention-schedules/{scheduleId}:approve` | Duyệt, kích hoạt |
| API-09-151 | POST | `/retention-schedules/{scheduleId}:reject` | Từ chối |
| API-09-152 | GET | `/retention-tasks` | Tác vụ xóa, giả danh hóa |
| API-09-153 | GET | `/retention-tasks/{taskId}` | Chi tiết tác vụ |
| API-09-154 | POST | `/retention-tasks:run` | Chạy ngay hoặc chạy thử (dry-run) |
| API-09-155 | POST | `/retention-tasks/{taskId}:cancel` | Hủy tác vụ chưa chạy |
| API-09-156 | GET | `/legal-holds` | Giữ pháp lý |
| API-09-157 | POST | `/legal-holds` | Đặt giữ pháp lý |
| API-09-158 | POST | `/legal-holds/{holdId}:release` | Gỡ giữ pháp lý |
| API-09-159 | POST | `/tenant-shred-requests` | Đề nghị xóa mật mã tenant |
| API-09-160 | GET | `/tenant-shred-requests/{requestId}` | Trạng thái xóa mật mã |
| API-09-161 | POST | `/tenant-shred-requests/{requestId}:approve` | Duyệt xóa mật mã (hai người) |
| API-09-162 | POST | `/tenant-shred-requests/{requestId}:cancel` | Hủy trước khi thực hiện |
| API-09-163 | GET | `/retention-reports` | Báo cáo tuân thủ thời hạn lưu |
| API-09-164 | GET | `/subject-requests` | Liệt kê yêu cầu chủ thể |
| API-09-165 | POST | `/subject-requests` | Tiếp nhận yêu cầu |
| API-09-166 | GET | `/subject-requests/{requestId}` | Chi tiết yêu cầu |
| API-09-167 | POST | `/subject-requests/{requestId}:verify` | Ghi kết quả xác minh danh tính |
| API-09-168 | POST | `/subject-requests/{requestId}:search` | Tra cứu dữ liệu về chủ thể |
| API-09-169 | GET | `/subject-requests/{requestId}/findings` | Kết quả tra cứu |
| API-09-170 | POST | `/subject-requests/{requestId}/tasks` | Tạo, chuyển tác vụ |
| API-09-171 | GET | `/subject-requests/{requestId}/tasks` | Liệt kê tác vụ |
| API-09-172 | POST | `/subject-requests/{requestId}/tasks/{taskId}:complete` | Báo hoàn tất tác vụ |
| API-09-173 | POST | `/subject-requests/{requestId}:assign` | Phân công người xử lý |
| API-09-174 | GET | `/subject-requests:due` | Yêu cầu sắp đến hạn, quá hạn |
| API-09-175 | POST | `/subject-requests/{requestId}:respond` | Soạn, gửi câu trả lời |
| API-09-176 | POST | `/subject-requests/{requestId}:close` | Đóng yêu cầu |
| API-09-177 | POST | `/subject-requests/{requestId}:reject` | Từ chối có căn cứ |
| API-09-178 | POST | `/subject-requests/{requestId}:lift-restriction` | Gỡ hạn chế xử lý |
| API-09-179 | POST | `/subject-requests/{requestId}:access-report` | Lập báo cáo ai đã truy cập dữ liệu |
| API-09-180 | GET | `/subject-requests/{requestId}/access-report` | Tải báo cáo truy cập |
| API-09-181 | GET | `/subject-request-reports` | Báo cáo xử lý yêu cầu, tuân thủ hạn |
| API-09-182 | GET | `/consent-templates` | Mẫu đồng ý |
| API-09-183 | POST | `/consent-templates` | Tạo mẫu |
| API-09-184 | PUT | `/consent-templates/{templateCode}/versions/{version}` | Sửa bản nháp |
| API-09-185 | POST | `/consent-templates/{templateCode}/versions/{version}:submit` | Gửi duyệt |
| API-09-186 | POST | `/consent-templates/{templateCode}/versions/{version}:approve` | Duyệt, kích hoạt |
| API-09-187 | POST | `/consent-templates/{templateCode}:retire` | Ngừng mẫu |
| API-09-188 | POST | `/consents` | Ghi nhận đồng ý |
| API-09-189 | POST | `/consents/{consentId}:withdraw` | Rút đồng ý |
| API-09-190 | GET | `/consents` | Tra cứu đồng ý theo băm chủ thể, mẫu |
| API-09-191 | GET | `/consents/{consentId}/proof` | Bằng chứng đồng ý |
| API-09-192 | GET | `/dpia-records` | Liệt kê hồ sơ đánh giá tác động |
| API-09-193 | POST | `/dpia-records` | Tạo hồ sơ |
| API-09-194 | GET | `/dpia-records/{dpiaId}` | Chi tiết hồ sơ |
| API-09-195 | PUT | `/dpia-records/{dpiaId}` | Sửa bản nháp |
| API-09-196 | POST | `/dpia-records/{dpiaId}:submit` | Gửi duyệt |
| API-09-197 | POST | `/dpia-records/{dpiaId}:approve` | Duyệt |
| API-09-198 | POST | `/dpia-records/{dpiaId}:reject` | Từ chối |
| API-09-199 | GET | `/dpia-records:reviews-due` | Hồ sơ đến hạn rà soát |
| API-09-200 | POST | `/dpia-records/{dpiaId}:export-a05` | Xuất hồ sơ gửi Cục A05 (nền) |
| API-09-201 | POST | `/dpia-records/{dpiaId}:mark-submitted` | Ghi nhận đã gửi, số công văn |
| API-09-202 | GET | `/breaches` | Liệt kê vụ việc |
| API-09-203 | POST | `/breaches` | Ghi nhận vi phạm (người dùng hoặc PH-18) |
| API-09-204 | GET | `/breaches/{breachId}` | Chi tiết vụ việc |
| API-09-205 | PATCH | `/breaches/{breachId}` | Cập nhật mô tả, phạm vi |
| API-09-206 | POST | `/breaches/{breachId}:assess` | Đánh giá ảnh hưởng, mức nghiêm trọng |
| API-09-207 | GET | `/breaches/{breachId}/clock` | Đồng hồ 72 giờ |
| API-09-208 | POST | `/breaches/{breachId}/notifications` | Soạn thông báo Cục A05, chủ thể |
| API-09-209 | POST | `/breaches/{breachId}/notifications/{notificationId}:mark-sent` | Ghi nhận đã gửi |
| API-09-210 | POST | `/breaches/{breachId}/affected-subjects` | Nhập danh sách chủ thể bị ảnh hưởng (băm) |
| API-09-211 | POST | `/breaches/{breachId}/actions` | Ghi biện pháp khắc phục |
| API-09-212 | POST | `/breaches/{breachId}/lessons` | Ghi bài học |
| API-09-213 | POST | `/breaches/{breachId}:close` | Đóng hồ sơ |
| API-09-214 | GET | `/breaches/{breachId}/dossier` | Tải hồ sơ vi phạm |
| API-09-215 | GET | `/audit-events` | Tra nhật ký bảo vệ dữ liệu |
| API-09-216 | GET | `/audit-events/{eventId}` | Chi tiết bản ghi |
| API-09-217 | POST | `/audit-exports` | Xuất nhật ký (nền) |
| API-09-218 | GET | `/compliance-dashboard` | Số liệu bảng điều khiển |
| API-09-219 | GET | `/compliance-dashboard/metrics/{metric}` | Chi tiết một chỉ số |
| API-09-220 | GET | `/compliance-reports` | Báo cáo tuân thủ đã lập |
| API-09-221 | POST | `/compliance-reports` | Lập báo cáo theo kỳ |
| API-09-222 | GET | `/compliance-reports/{reportId}` | Tải báo cáo |
| API-09-223 | PUT | `/compliance-reports:schedule` | Lịch lập báo cáo |
| API-09-224 | GET | `/settings` | Tham số tenant |
| API-09-225 | PUT | `/settings` | Sửa tham số |
| API-09-226 | GET | `/settings/history` | Lịch sử sửa tham số |
| API-09-227 | POST | `/privacy/v1/purpose:decide` | Quyết định mục đích trực tuyến |
| API-09-228 | POST | `/privacy/v1/mask-plans:resolve` | Kế hoạch che theo chủ thể, mục đích, kênh |
| API-09-229 | POST | `/privacy/v1/messages:apply` | Áp che bản tin cho luồng |
| API-09-230 | POST | `/privacy/v1/pseudonyms:issue` | Giả danh hóa lô giá trị |
| API-09-231 | POST | `/privacy/v1/classification:check` | Kiểm tra nhãn chặn và phân loại bản tin, lược đồ |
| API-09-232 | GET | `/privacy/v1/classification-index` | Bản chụp chỉ mục phân loại (ETag) |
| API-09-233 | GET | `/privacy/v1/bundles/current` | Bundle OPA hiện hành (ETag) |
| API-09-234 | POST | `/privacy/v1/consents:check` | Tra trạng thái đồng ý |
| API-09-235 | POST | `/privacy/v1/subject-hashes:compute` | Tính băm HMAC định danh chủ thể |
| API-09-236 | POST | `/privacy/v1/reveal-grants/{grantId}:verify` | Xác thực phiếu xem đầy đủ |
| API-09-237 | POST | `/privacy/v1/usage-events:report` | Điểm thực thi báo lượt khai thác theo lô |
| API-09-238 | GET | `/consent-templates/{templateCode}` | Chi tiết mẫu đồng ý và các phiên bản |
| API-09-239 | GET | `/breaches/{breachId}/notifications` | Liệt kê thông báo của vụ việc |
| API-09-240 | GET | `/breaches/{breachId}/actions` | Liệt kê biện pháp khắc phục của vụ việc |
| API-09-241 | GET | `/reveal-grants/{grantId}` | Chi tiết một phiếu xem đầy đủ (không kèm giá trị) |
| API-09-242 | POST | `/subject-requests/{requestId}:extend` | Gia hạn hạn trả lời kèm lý do |
| API-09-243 | POST | `/data-elements/{elementId}:retire` | Ngừng phần tử dữ liệu |
| API-09-244 | POST | `/subject-requests/{requestId}:withdraw` | Rút yêu cầu của chủ thể |
| API-09-245 | POST | `/consents:search` | Tra đồng ý theo định danh trong thân, trả danh sách theo băm |

</details>

### PH-10 · Sự kiện

<details><summary>openapi-event.yaml · 121 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-10-001 | GET | `/projects` | Danh sách, tìm kiếm, lọc dự án |
| API-10-002 | POST | `/projects` | Tạo dự án tích hợp |
| API-10-003 | GET | `/projects/{projectCode}` | Chi tiết dự án |
| API-10-004 | PATCH | `/projects/{projectCode}` | Sửa dự án |
| API-10-005 | POST | `/projects/{projectCode}:archive` | Lưu trữ dự án |
| API-10-006 | POST | `/projects/{projectCode}:restore` | Khôi phục dự án đã lưu trữ |
| API-10-007 | GET | `/graph` | Sơ đồ kết nối bên phát, topic, bên nhận |
| API-10-008 | GET | `/topics` | Danh sách topic; tra cứu topic dùng được cho luồng |
| API-10-009 | POST | `/topics` | Tạo topic (người) hoặc đăng ký topic CDC, SYSTEM (máy) |
| API-10-010 | GET | `/topics/{topicName}` | Chi tiết topic |
| API-10-011 | PATCH | `/topics/{topicName}` | Sửa mô tả; sửa cấu hình khi còn DRAFT |
| API-10-012 | POST | `/topics/{topicName}:submit` | Gửi duyệt tạo topic |
| API-10-013 | POST | `/topics/{topicName}:retry-provisioning` | Thử lại cấp phát topic FAILED |
| API-10-014 | POST | `/topics/{topicName}:cancel-provisioning` | Hủy cấp phát, đưa topic về DRAFT |
| API-10-015 | POST | `/topics/{topicName}/change-requests` | Đề nghị đổi phân vùng, lưu giữ, dọn, định tuyến, mức tương thích |
| API-10-016 | POST | `/topics/{topicName}:deprecate` | Ngừng khuyến nghị topic |
| API-10-017 | POST | `/topics/{topicName}:retire` | Đề nghị ngừng dùng topic |
| API-10-018 | POST | `/topics/{topicName}:new-major-version` | Tạo phiên bản chính mới của topic |
| API-10-019 | GET | `/topics/{topicName}/migration-status` | Tiến độ chuyển bên nhận sang topic kế nhiệm |
| API-10-020 | GET | `/topics/{topicName}/connection-info` | Thông tin kết nối và cấu hình mẫu cho bên phát, bên nhận |
| API-10-021 | GET | `/topics/{topicName}/schema` | Lược đồ của topic (định dạng, mức tương thích) |
| API-10-022 | GET | `/topics/{topicName}/schema/versions` | Danh sách phiên bản lược đồ |
| API-10-023 | POST | `/topics/{topicName}/schema/versions` | Tạo phiên bản lược đồ nháp (người) hoặc đăng ký phiên bản CDC (máy) |
| API-10-024 | GET | `/topics/{topicName}/schema/versions/{versionNo}` | Chi tiết một phiên bản lược đồ |
| API-10-025 | PUT | `/topics/{topicName}/schema/versions/{versionNo}` | Sửa nội dung phiên bản nháp |
| API-10-026 | POST | `/topics/{topicName}/schema/versions/{versionNo}:check` | Kiểm tra cú pháp, tương thích, dữ liệu cá nhân |
| API-10-027 | POST | `/topics/{topicName}/schema/versions/{versionNo}:submit` | Gửi duyệt phiên bản lược đồ |
| API-10-028 | POST | `/topics/{topicName}/schema/versions/{versionNo}:deprecate` | Ngừng khuyến nghị phiên bản lược đồ |
| API-10-029 | POST | `/topics/{topicName}/schema/versions/{versionNo}:disable` | Vô hiệu phiên bản lược đồ |
| API-10-030 | GET | `/topics/{topicName}/schema/diff` | So sánh hai phiên bản lược đồ |
| API-10-031 | GET | `/topics/{topicName}/compliance` | Tuân thủ lược đồ của bên phát Kafka trực tiếp |
| API-10-032 | GET | `/publishers` | Danh sách bên phát |
| API-10-033 | POST | `/publishers` | Đăng ký bên phát |
| API-10-034 | GET | `/publishers/{publisherCode}` | Chi tiết bên phát |
| API-10-035 | PATCH | `/publishers/{publisherCode}` | Sửa bên phát |
| API-10-036 | POST | `/publishers/{publisherCode}:suspend` | Tạm ngừng bên phát |
| API-10-037 | GET | `/subscribers` | Danh sách bên nhận |
| API-10-038 | POST | `/subscribers` | Đăng ký bên nhận |
| API-10-039 | GET | `/subscribers/{subscriberCode}` | Chi tiết bên nhận |
| API-10-040 | PATCH | `/subscribers/{subscriberCode}` | Sửa bên nhận |
| API-10-041 | POST | `/subscribers/{subscriberCode}:suspend` | Tạm ngừng bên nhận |
| API-10-042 | GET | `/publications` | Danh sách publication |
| API-10-043 | POST | `/publications` | Đề nghị publication |
| API-10-044 | GET | `/publications/{publicationCode}` | Chi tiết publication |
| API-10-045 | POST | `/publications/{publicationCode}:suspend` | Tạm ngừng publication |
| API-10-046 | GET | `/subscriptions` | Danh sách subscription |
| API-10-047 | POST | `/subscriptions` | Đề nghị subscription |
| API-10-048 | GET | `/subscriptions/{subscriptionCode}` | Chi tiết subscription |
| API-10-049 | PATCH | `/subscriptions/{subscriptionCode}` | Sửa tham số subscription |
| API-10-050 | POST | `/subscriptions/{subscriptionCode}:pause` | Tạm dừng subscription |
| API-10-051 | POST | `/endpoint-verifications` | Xác minh endpoint webhook |
| API-10-052 | GET | `/subscriptions/{subscriptionCode}/stats` | Thống kê giao nhận theo thời gian |
| API-10-053 | GET | `/subscriptions/{subscriptionCode}/failures` | Lượt giao lỗi gần đây |
| API-10-054 | POST | `/subscriptions/{subscriptionCode}/signing-keys:rotate` | Xoay khóa ký webhook |
| API-10-055 | GET | `/subscriptions/{subscriptionCode}/lag` | Độ trễ tiêu thụ theo phân vùng |
| API-10-056 | POST | `/subscriptions/{subscriptionCode}/lag-alerts:acknowledge` | Xác nhận cảnh báo lag |
| API-10-057 | GET | `/approval-requests` | Danh sách yêu cầu duyệt |
| API-10-058 | GET | `/approval-requests/{requestCode}` | Chi tiết yêu cầu duyệt |
| API-10-059 | POST | `/approval-requests/{requestCode}:approve` | Duyệt yêu cầu |
| API-10-060 | GET | `/dlq-entries` | Danh sách mục DLQ (siêu dữ liệu) |
| API-10-061 | GET | `/dlq-entries/{dlqEntryId}` | Siêu dữ liệu một mục DLQ |
| API-10-062 | POST | `/dlq-entries:discard` | Loại bỏ mục DLQ |
| API-10-063 | GET | `/replays` | Danh sách lượt phát lại |
| API-10-064 | POST | `/replays` | Đề nghị phát lại theo khoảng, đặt lại offset, mục DLQ |
| API-10-065 | POST | `/replays/{replayCode}:cancel` | Hủy lượt phát lại |
| API-10-066 | GET | `/dashboard` | Dashboard sự kiện của tenant |
| API-10-067 | GET | `/comm-types` | Danh mục kiểu giao tiếp |
| API-10-068 | GET | `/routing-modes` | Danh mục chế độ định tuyến |
| API-10-069 | GET | `/quota` | Hạn mức sự kiện của tenant và mức dùng |
| API-10-070 | GET | `/settings` | Tham số 10.* hiệu lực của tenant |
| API-10-071 | POST | `/permissions:check` | Kiểm tra quyền phát, nhận của luồng PH-04 |
| API-10-072 | POST | `/flows/{flowCode}:ensure-party` | Tạo bên tham gia FLOW và đề nghị quan hệ cho luồng |
| API-10-073 | GET | `/runtime/subscriptions` | Cấu hình runtime: topic, subscription, lượt phát lại |
| API-10-074 | POST | `/exports` | Xuất khai báo EventManifest |
| API-10-075 | POST | `/imports` | Tải tệp khai báo hoặc kiểm kê Pulsar để kiểm tra |
| API-10-076 | GET | `/migrations/mappings` | Danh sách ánh xạ di trú Pulsar |
| API-10-077 | GET | `/migrations/bridges` | Danh sách cầu nối di trú |
| API-10-078 | POST | `/migrations/mappings/{mappingId}:cut-over` | Đề nghị chuyển hẳn một ánh xạ |
| API-10-079 | POST | `/topics/{topicName}/events` | Phát một sự kiện hoặc một lô sự kiện |
| API-10-080 | GET | `/subscriptions/{subscriptionCode}/events` | Kéo lô sự kiện (lease, chờ dài) |
| API-10-081 | POST | `/subscriptions/{subscriptionCode}/events:ack` | Xác nhận lô đã kéo |
| API-10-082 | POST | `/subscriptions/{subscriptionCode}/events:nack` | Báo sự kiện xử lý lỗi, đưa vào DLQ |
| API-10-083 | POST | `/subscriptions/{subscriptionCode}/dead-letters` | Bên nhận Kafka ngoài báo bản tin lỗi vào DLQ |
| API-10-084 | GET | `/registry/{registryPath}` | Tra cứu lược đồ chỉ đọc (Apicurio v3, ccompat/v7) |
| API-10-085 | POST | `/runtime/delivery-reports` | Báo cáo giao nhận theo phút |
| API-10-086 | POST | `/runtime/subscriptions/{subscriptionCode}:suspend` | Tạm ngừng do ngắt mạch hoặc failurePolicy BLOCK |
| API-10-087 | POST | `/runtime/replays/{replayCode}:start` | Nhận chạy lượt phát lại APPROVED |
| API-10-088 | POST | `/runtime/replays/{replayCode}/results` | Báo tiến độ, kết quả từng mục DLQ, kết thúc lượt phát lại |
| API-10-089 | POST | `/runtime/dlq-entries:fetch-payloads` | Lấy nội dung mục DLQ theo lô ≤ 100 |
| API-10-090 | POST | `/runtime/bridges/{bridgeCode}/status` | Báo trạng thái, số bản tin, lag của cầu nối |
| API-10-091 | POST | `/subscriptions/{subscriptionCode}/endpoint-verification:waive` | Ngoại lệ xác minh endpoint có thời hạn |
| API-10-092 | POST | `/publishers/{publisherCode}:resume` | Tiếp tục bên phát |
| API-10-093 | POST | `/publishers/{publisherCode}:retire` | Ngừng dùng bên phát |
| API-10-094 | POST | `/subscribers/{subscriberCode}:resume` | Tiếp tục bên nhận |
| API-10-095 | POST | `/subscribers/{subscriberCode}:retire` | Ngừng dùng bên nhận |
| API-10-096 | POST | `/publications/{publicationCode}:resume` | Tiếp tục publication |
| API-10-097 | POST | `/publications/{publicationCode}:revoke` | Thu hồi publication |
| API-10-098 | POST | `/subscriptions/{subscriptionCode}:resume` | Tiếp tục subscription |
| API-10-099 | POST | `/subscriptions/{subscriptionCode}:revoke` | Thu hồi subscription |
| API-10-100 | POST | `/subscriptions/{subscriptionCode}/signing-keys:revoke` | Thu hồi khẩn khóa ký, sinh khóa mới |
| API-10-101 | POST | `/approval-requests/{requestCode}:reject` | Từ chối yêu cầu |
| API-10-102 | POST | `/approval-requests/{requestCode}:withdraw` | Rút yêu cầu đã gửi |
| API-10-103 | GET | `/dlq-entries/{dlqEntryId}/payload` | Nội dung một mục DLQ |
| API-10-104 | GET | `/replays/{replayCode}` | Chi tiết, tiến độ lượt phát lại |
| API-10-105 | PATCH | `/comm-types/{commTypeCode}` | Bật, tắt kiểu giao tiếp cho tenant |
| API-10-106 | PATCH | `/routing-modes/{routingModeCode}` | Bật, tắt chế độ định tuyến cho tenant |
| API-10-107 | PUT | `/quota` | Đặt trần (PA) hoặc phân bổ hạn mức (TA) |
| API-10-108 | PATCH | `/settings` | Sửa tham số 10.* trong miền cho phép |
| API-10-109 | GET | `/flows/{flowCode}/dependencies` | Publication, subscription của luồng (cho API-04-016) |
| API-10-110 | GET | `/imports/{jobCode}` | Trạng thái, xem trước tác vụ nhập |
| API-10-111 | POST | `/imports/{jobCode}:apply` | Áp dụng tác vụ nhập (tạo đối tượng ở trạng thái đầu) |
| API-10-112 | PATCH | `/migrations/mappings/{mappingId}` | Sửa đích hoặc bỏ qua một ánh xạ |
| API-10-113 | POST | `/migrations/bridges` | Đề nghị cầu nối Pulsar sang Kafka hoặc ngược lại |
| API-10-114 | POST | `/migrations/bridges/{bridgeCode}:stop` | Dừng cầu nối |
| API-10-115 | POST | `/migrations/bridges/{bridgeCode}:resume` | Chạy lại cầu nối đã dừng |
| API-10-116 | POST | `/migrations/mappings/{mappingId}:rollback` | Quay lui một ánh xạ đã chuyển hẳn |
| API-10-117 | GET | `/migrations/reconciliations` | Kết quả đối chiếu Pulsar và Kafka |
| API-10-118 | GET | `/migrations/progress` | Báo cáo tiến độ di trú |
| API-10-119 | POST | `/runtime/subscriptions/{subscriptionCode}:resume` | Tự tiếp tục sau ngắt mạch (chỉ CIRCUIT_BREAKER) |
| API-10-120 | POST | `/subscriptions/{subscriptionCode}/signing-keys:claim` | Nhận khóa ký đầu tiên một lần sau khi duyệt |
| API-10-121 | POST | `/imports/{jobCode}:cancel` | Hủy tác vụ nhập ở `VALIDATING`, `PREVIEW` (người tạo) |

</details>

### PH-11 · Quy trình liên thông

<details><summary>openapi-bpm.yaml · 137 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-11-001 | GET | `/models` | Danh sách, tìm kiếm mô hình |
| API-11-002 | GET | `/models/{processKey}` | Chi tiết mô hình |
| API-11-003 | POST | `/models` | Tạo mô hình |
| API-11-004 | POST | `/models:import` | Nhập mô hình từ tệp BPMN |
| API-11-005 | PATCH | `/models/{processKey}` | Sửa thuộc tính mô hình |
| API-11-006 | POST | `/models/{processKey}:archive` | Lưu trữ mô hình |
| API-11-007 | GET | `/models/{processKey}/versions` | Danh sách phiên bản mô hình |
| API-11-008 | POST | `/models/{processKey}/versions` | Tạo phiên bản nháp |
| API-11-009 | GET | `/models/{processKey}/versions/{version}` | Chi tiết phiên bản và BPMN XML |
| API-11-010 | PUT | `/models/{processKey}/versions/{version}/bpmn` | Lưu sơ đồ BPMN của bản nháp |
| API-11-011 | PUT | `/models/{processKey}/versions/{version}/elements/{elementId}` | Cấu hình thuộc tính một phần tử |
| API-11-012 | POST | `/models/{processKey}/versions/{version}:lock` | Khóa soạn thảo bản nháp |
| API-11-013 | POST | `/models/{processKey}/versions/{version}:unlock` | Mở khóa soạn thảo bản nháp |
| API-11-014 | POST | `/models/{processKey}/versions/{version}:validate` | Kiểm tra tĩnh phiên bản |
| API-11-015 | GET | `/models/{processKey}/versions/{version}/diff` | So sánh hai phiên bản |
| API-11-016 | POST | `/models/{processKey}/versions/{version}:submit` | Gửi duyệt phát hành |
| API-11-017 | POST | `/models/{processKey}/versions/{version}:withdraw` | Rút lại đề nghị phát hành |
| API-11-018 | GET | `/publish-requests` | Danh sách đề nghị phát hành |
| API-11-019 | GET | `/publish-requests/{id}` | Chi tiết đề nghị phát hành |
| API-11-020 | POST | `/publish-requests/{id}:approve` | Duyệt phát hành và triển khai |
| API-11-021 | POST | `/publish-requests/{id}:reject` | Từ chối phát hành |
| API-11-022 | POST | `/models/{processKey}/versions/{version}:deprecate` | Ngừng dùng phiên bản |
| API-11-023 | POST | `/models/{processKey}/versions/{version}:retire` | Thu hồi phiên bản |
| API-11-024 | GET | `/models/{processKey}/versions/{version}/export` | Xuất tệp BPMN hoặc gói quy trình |
| API-11-025 | POST | `/models/{processKey}/versions/{version}/test-runs` | Tạo phiên chạy thử |
| API-11-026 | GET | `/test-runs/{id}` | Chi tiết phiên chạy thử |
| API-11-027 | POST | `/test-runs/{id}:step` | Chạy bước tiếp của phiên chạy thử |
| API-11-028 | GET | `/element-catalog` | Danh mục phần tử BPMN hỗ trợ |
| API-11-029 | GET | `/forms` | Danh sách biểu mẫu |
| API-11-030 | POST | `/forms` | Tạo biểu mẫu |
| API-11-031 | GET | `/forms/{formKey}` | Chi tiết biểu mẫu |
| API-11-032 | PUT | `/forms/{formKey}/versions/{version}` | Lưu phiên bản biểu mẫu |
| API-11-033 | POST | `/forms/{formKey}/versions/{version}:publish` | Phát hành phiên bản biểu mẫu |
| API-11-034 | GET | `/intents` | Danh sách ý định nghiệp vụ |
| API-11-035 | POST | `/intents` | Đăng ký ý định nghiệp vụ |
| API-11-036 | PUT | `/intents/{intentCode}` | Sửa ý định và ánh xạ luồng |
| API-11-037 | POST | `/intents/{intentCode}:deprecate` | Ngừng dùng ý định |
| API-11-038 | GET | `/intents/{intentCode}/bindings` | Ánh xạ ý định sang luồng PH-04 |
| API-11-039 | GET | `/compensations` | Danh sách hành động bù trừ |
| API-11-040 | PUT | `/models/{processKey}/versions/{version}/compensations` | Lưu hành động bù trừ của phiên bản |
| API-11-041 | GET | `/templates` | Danh sách mẫu quy trình |
| API-11-042 | POST | `/templates` | Tạo mẫu quy trình |
| API-11-043 | POST | `/templates/{templateCode}:publish` | Phát hành mẫu quy trình |
| API-11-044 | GET | `/models/{processKey}/versions/{version}/variables` | Danh sách biến của phiên bản |
| API-11-045 | PUT | `/models/{processKey}/versions/{version}/variables` | Lưu biến của phiên bản |
| API-11-046 | GET | `/decision-tables` | Danh sách bảng quyết định |
| API-11-047 | PUT | `/decision-tables/{code}` | Lưu bảng quyết định |
| API-11-048 | POST | `/decision-tables/{code}:evaluate` | Thử bảng quyết định |
| API-11-049 | POST | `/instances` | Khởi tạo phiên |
| API-11-050 | GET | `/instances` | Danh sách, tìm kiếm phiên |
| API-11-051 | GET | `/instances/{instanceId}` | Chi tiết phiên |
| API-11-052 | GET | `/instances:by-key` | Tra phiên theo mã hồ sơ |
| API-11-053 | GET | `/instances/{instanceId}/timeline` | Dòng thời gian bước của phiên |
| API-11-054 | GET | `/instances/{instanceId}/diagram` | Sơ đồ tiến độ của phiên |
| API-11-055 | GET | `/instances/{instanceId}/variables` | Biến của phiên |
| API-11-056 | POST | `/instances/{instanceId}:suspend` | Tạm dừng phiên |
| API-11-057 | POST | `/instances/{instanceId}:resume` | Tiếp tục phiên |
| API-11-058 | POST | `/instances/{instanceId}:cancel` | Hủy phiên |
| API-11-059 | POST | `/instances/{instanceId}/changes` | Đề nghị sửa biến hoặc chuyển bước |
| API-11-060 | GET | `/instance-changes/{id}` | Chi tiết đề nghị thay đổi phiên |
| API-11-061 | POST | `/instance-changes/{id}:approve` | Duyệt đề nghị thay đổi phiên |
| API-11-062 | POST | `/instance-changes/{id}:reject` | Từ chối đề nghị thay đổi phiên |
| API-11-063 | POST | `/migration-plans` | Tạo kế hoạch di trú |
| API-11-064 | POST | `/migration-plans/{id}:validate` | Kiểm tra kế hoạch di trú |
| API-11-065 | POST | `/migration-plans/{id}:submit` | Gửi duyệt kế hoạch di trú |
| API-11-066 | POST | `/migration-plans/{id}:approve` | Duyệt và chạy di trú |
| API-11-067 | POST | `/migration-plans/{id}:reject` | Từ chối kế hoạch di trú |
| API-11-068 | GET | `/migration-plans/{id}` | Chi tiết kế hoạch di trú |
| API-11-069 | POST | `/messages` | Gửi thông điệp tương quan vào phiên |
| API-11-070 | GET | `/instances/{instanceId}/service-calls` | Danh sách lệnh service task của phiên |
| API-11-071 | POST | `/service-calls/{commandId}:resend` | Gửi lại lệnh service task |
| API-11-072 | GET | `/tasks` | Danh sách việc |
| API-11-073 | GET | `/tasks/{taskId}` | Chi tiết việc |
| API-11-074 | POST | `/tasks/{taskId}:claim` | Nhận việc |
| API-11-075 | POST | `/tasks/{taskId}:unclaim` | Trả lại việc |
| API-11-076 | POST | `/tasks/{taskId}:complete` | Hoàn thành việc |
| API-11-077 | PUT | `/tasks/{taskId}/draft` | Lưu nháp kết quả việc |
| API-11-078 | POST | `/tasks/{taskId}:transfer` | Chuyển việc cho người khác |
| API-11-079 | GET | `/delegations` | Danh sách ủy quyền |
| API-11-080 | POST | `/delegations` | Tạo ủy quyền |
| API-11-081 | POST | `/delegations/{id}:revoke` | Thu hồi ủy quyền |
| API-11-082 | POST | `/tasks:bulk-reassign` | Phân công lại hàng loạt |
| API-11-083 | GET | `/tasks/{taskId}/comments` | Danh sách ý kiến trên việc |
| API-11-084 | POST | `/tasks/{taskId}/comments` | Thêm ý kiến trên việc |
| API-11-085 | POST | `/tasks/{taskId}/attachments` | Đính kèm tệp vào việc |
| API-11-086 | GET | `/tasks/{taskId}/attachments/{attachmentId}` | Tải tệp đính kèm |
| API-11-087 | POST | `/tasks/{taskId}:return` | Trả về bước trước |
| API-11-088 | POST | `/tasks/{taskId}:request-supplement` | Yêu cầu bổ sung hồ sơ |
| API-11-089 | POST | `/instances/{instanceId}:supplement-received` | Báo hồ sơ đã bổ sung |
| API-11-090 | GET | `/calendars` | Xem lịch làm việc |
| API-11-091 | PUT | `/calendars/{year}` | Lưu lịch làm việc theo năm |
| API-11-092 | POST | `/calendars/{year}:import` | Nhập lịch làm việc từ tệp |
| API-11-093 | POST | `/calendars:compute-due` | Tính thử hạn xử lý |
| API-11-094 | GET | `/reports/due` | Báo cáo đúng hạn, trễ hạn |
| API-11-095 | POST | `/reports/due:export` | Xuất báo cáo hạn |
| API-11-096 | GET | `/sagas` | Danh sách Saga |
| API-11-097 | GET | `/sagas/{sagaId}` | Chi tiết Saga |
| API-11-098 | POST | `/instances/{instanceId}:compensate` | Kích hoạt bù trừ thủ công |
| API-11-099 | POST | `/sagas/{sagaId}/steps/{stepId}:retry` | Thử lại bước bù trừ |
| API-11-100 | POST | `/sagas/{sagaId}/steps/{stepId}:resolve-manual` | Xác nhận đã xử lý thủ công bước bù trừ |
| API-11-101 | POST | `/sagas/{sagaId}/steps/{stepId}:skip` | Đề nghị bỏ qua bước bù trừ |
| API-11-102 | GET | `/reconciliations` | Danh sách lượt đối soát bù trừ |
| API-11-103 | POST | `/reconciliations` | Chạy đối soát bù trừ |
| API-11-104 | GET | `/progress/{businessKey}` | Tiến độ hồ sơ cho kênh DVC |
| API-11-105 | GET | `/instances/{instanceId}/history` | Lịch sử bước đầy đủ của phiên |
| API-11-106 | POST | `/instances/{instanceId}/history:export` | Xuất lịch sử bước |
| API-11-107 | GET | `/monitoring/summary` | Bảng điều khiển giám sát |
| API-11-108 | GET | `/monitoring/bottlenecks` | Bước tắc nghẽn |
| API-11-109 | GET | `/incidents` | Danh sách sự cố engine |
| API-11-110 | GET | `/incidents/{incidentId}` | Chi tiết sự cố |
| API-11-111 | POST | `/incidents/{incidentId}:retry` | Thử lại sự cố |
| API-11-112 | POST | `/incidents/{incidentId}:ignore` | Bỏ qua sự cố |
| API-11-113 | POST | `/incidents:bulk-retry` | Thử lại sự cố hàng loạt |
| API-11-114 | GET | `/alert-rules` | Xem quy tắc cảnh báo |
| API-11-115 | PUT | `/alert-rules` | Lưu quy tắc cảnh báo |
| API-11-116 | GET | `/settings` | Xem tham số tenant |
| API-11-117 | PUT | `/settings` | Lưu tham số tenant |
| API-11-118 | GET | `/retention-policy` | Xem chính sách lưu giữ |
| API-11-119 | PUT | `/retention-policy` | Sửa chính sách lưu giữ |
| API-11-120 | POST | `/legal-holds` | Đặt giữ pháp lý cho hồ sơ |
| API-11-121 | POST | `/compliance/sample-runs` | Chạy mẫu bằng chứng tuân thủ |
| API-11-122 | GET | `/compliance/evidence-packs/{id}` | Tải gói bằng chứng tuân thủ |
| API-11-123 | GET | `/audit-logs` | Nhật ký kiểm toán phân hệ |
| API-11-124 | POST | `/tasks/{taskId}/ai-suggestions` | Gợi ý xử lý việc bằng AI |
| API-11-125 | GET | `/inbox-items` | Hộp việc cho Việc của tôi |
| API-11-126 | GET | `/event-start-bindings` | Danh sách liên kết sự kiện khởi tạo |
| API-11-127 | GET | `/models/{processKey}/start-form` | Biểu mẫu khởi tạo thủ công |
| API-11-128 | POST | `/instances:export` | Xuất danh sách phiên ra CSV |
| API-11-129 | POST | `/sagas:export` | Xuất danh sách Saga ra CSV |
| API-11-130 | POST | `/audit-logs:export` | Xuất nhật ký kiểm toán ra CSV |
| API-11-131 | POST | `/models/{processKey}/versions/{version}:restore` | Đề nghị khôi phục phiên bản ngừng dùng |
| API-11-132 | POST | `/sagas/{sagaId}/steps/{stepId}:approve-skip` | Duyệt bỏ qua bước bù trừ |
| API-11-133 | POST | `/sagas/{sagaId}/steps/{stepId}:reject-skip` | Từ chối bỏ qua bước bù trừ |
| API-11-134 | GET | `/legal-holds` | Danh sách giữ pháp lý |
| API-11-135 | POST | `/legal-holds/{holdId}:release` | Gỡ giữ pháp lý |
| API-11-136 | POST | `/models/{processKey}/versions/{version}:request-lock` | Yêu cầu quyền sửa bản nháp |
| API-11-137 | GET | `/compliance/sample-runs` | Danh sách lần chạy mẫu tuân thủ |

</details>

### PH-12 · Định danh và phân quyền

<details><summary>openapi-iam.yaml · 113 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-12-001 | GET | `/users` | Danh sách, tìm kiếm, lọc người dùng |
| API-12-002 | GET | `/users/{userId}` | Chi tiết người dùng |
| API-12-003 | POST | `/users` | Tạo tài khoản người dùng |
| API-12-004 | PATCH | `/users/{userId}` | Sửa thông tin, chuyển đơn vị người dùng |
| API-12-005 | POST | `/users/{userId}:lock` | Khóa tài khoản |
| API-12-006 | POST | `/users/{userId}:unlock` | Mở khóa tài khoản |
| API-12-007 | POST | `/users/{userId}:disable` | Vô hiệu tài khoản |
| API-12-008 | POST | `/users/{userId}:enable` | Kích hoạt lại tài khoản |
| API-12-009 | POST | `/users/{userId}:resend-activation` | Gửi lại liên kết kích hoạt |
| API-12-010 | POST | `/user-imports` | Tải tệp nhập người dùng để kiểm tra |
| API-12-011 | GET | `/user-imports/{importId}` | Kết quả kiểm tra tệp nhập |
| API-12-012 | POST | `/user-imports/{importId}:commit` | Ghi nhận tệp nhập, tạo tài khoản |
| API-12-013 | GET | `/users/{userId}/effective-permissions` | Quyền hiệu lực của người dùng |
| API-12-014 | GET | `/directory/users` | Tra danh bạ người dùng (thông tin tối thiểu) |
| API-12-015 | POST | `/users/{userId}:reset-mfa` | Đặt lại yếu tố thứ hai |
| API-12-016 | GET | `/users/{userId}/sessions` | Danh sách phiên của người dùng |
| API-12-017 | POST | `/users/{userId}:sign-out` | Buộc đăng xuất mọi phiên |
| API-12-018 | POST | `/users/{userId}:revoke-access` | Thu hồi truy cập tức thời của người dùng |
| API-12-019 | GET | `/roles` | Danh mục vai trò |
| API-12-020 | GET | `/roles/{roleCode}` | Chi tiết vai trò và quyền |
| API-12-021 | GET | `/permissions` | Danh mục quyền PERM |
| API-12-022 | POST | `/roles` | Tạo vai trò tùy biến (Đợt 2) |
| API-12-023 | PATCH | `/roles/{roleCode}` | Sửa vai trò tùy biến (Đợt 2) |
| API-12-024 | POST | `/roles/{roleCode}:retire` | Ngừng dùng vai trò tùy biến (Đợt 2) |
| API-12-025 | GET | `/role-assignments` | Danh sách gán vai trò |
| API-12-026 | POST | `/role-assignments` | Gán vai trò cho người dùng |
| API-12-027 | DELETE | `/role-assignments/{assignmentId}` | Gỡ vai trò |
| API-12-028 | GET | `/sod-rules` | Danh sách cặp vai trò xung đột |
| API-12-029 | POST | `/sod-exceptions` | Đề nghị ngoại lệ tách nhiệm vụ |
| API-12-030 | POST | `/sod-exceptions/{exceptionId}:decide` | Duyệt hoặc từ chối ngoại lệ tách nhiệm vụ |
| API-12-031 | POST | `/sod-exceptions/{exceptionId}:revoke` | Thu hồi ngoại lệ tách nhiệm vụ |
| API-12-032 | GET | `/groups` | Danh sách nhóm, đơn vị tổ chức |
| API-12-033 | POST | `/groups` | Tạo nhóm |
| API-12-034 | PATCH | `/groups/{groupId}` | Sửa nhóm |
| API-12-035 | PUT | `/groups/{groupId}/members` | Đặt danh sách thành viên nhóm |
| API-12-036 | POST | `/privileged-grants` | Đề nghị quyền có thời hạn |
| API-12-037 | GET | `/privileged-grants` | Danh sách quyền có thời hạn |
| API-12-038 | POST | `/privileged-grants/{grantId}:approve` | Duyệt quyền có thời hạn |
| API-12-039 | POST | `/privileged-grants/{grantId}:reject` | Từ chối quyền có thời hạn |
| API-12-040 | POST | `/privileged-grants/{grantId}:revoke` | Thu hồi quyền có thời hạn |
| API-12-041 | POST | `/recertification-campaigns` | Mở chiến dịch rà soát quyền |
| API-12-042 | GET | `/recertification-campaigns/{campaignId}` | Chi tiết chiến dịch rà soát |
| API-12-043 | POST | `/recertification-campaigns/{campaignId}/items/{itemId}:decide` | Quyết định giữ hoặc gỡ một quyền |
| API-12-044 | POST | `/recertification-campaigns/{campaignId}:close` | Đóng chiến dịch rà soát |
| API-12-045 | POST | `/tenant-merges/{mergeId}/identity:plan` | Lập kế hoạch chuyển định danh khi sáp nhập |
| API-12-046 | POST | `/tenant-merges/{mergeId}/identity:execute` | Thực hiện chuyển định danh khi sáp nhập |
| API-12-047 | GET | `/ldap-federations` | Danh sách liên kết LDAP, AD |
| API-12-048 | PUT | `/ldap-federations/{federationCode}` | Khai báo liên kết LDAP, AD |
| API-12-049 | POST | `/ldap-federations/{federationCode}:test` | Kiểm tra liên kết LDAP, AD |
| API-12-050 | POST | `/ldap-federations/{federationCode}:sync` | Chạy đồng bộ LDAP, AD |
| API-12-051 | GET | `/saml-clients` | Danh sách ứng dụng SAML |
| API-12-052 | POST | `/saml-clients` | Đăng ký ứng dụng SAML |
| API-12-053 | PATCH | `/saml-clients/{samlClientCode}` | Sửa ứng dụng SAML |
| API-12-054 | POST | `/users/{userId}/vneid-link:confirm` | Xác nhận liên kết VNeID |
| API-12-055 | DELETE | `/users/{userId}/vneid-link` | Gỡ liên kết VNeID |
| API-12-056 | GET | `/clients` | Danh sách client của HTTT |
| API-12-057 | GET | `/clients/{clientId}` | Chi tiết client |
| API-12-058 | POST | `/clients` | Cấp client cho HTTT thành viên |
| API-12-059 | PATCH | `/clients/{clientId}` | Sửa client |
| API-12-060 | POST | `/clients/{clientId}:suspend` | Tạm ngừng client |
| API-12-061 | POST | `/clients/{clientId}:resume` | Tiếp tục client |
| API-12-062 | POST | `/clients/{clientId}:revoke` | Thu hồi client vĩnh viễn |
| API-12-063 | POST | `/dev-clients` | Cấp client cho ứng dụng nhà phát triển ở sandbox |
| API-12-064 | PUT | `/clients/{clientId}/credentials/certificate` | Đăng ký chứng thư mTLS của client |
| API-12-065 | PUT | `/clients/{clientId}/credentials/jwks` | Đăng ký khóa công khai (JWKS) của client |
| API-12-066 | POST | `/clients/{clientId}/credentials/secret:rotate` | Xoay bí mật client |
| API-12-067 | GET | `/clients/{clientId}/scopes` | Scope hiện có của client |
| API-12-068 | PUT | `/clients/{clientId}/scopes` | Ghi đè scope của client theo nguồn đã duyệt |
| API-12-069 | GET | `/service-accounts` | Danh sách tài khoản dịch vụ nội bộ |
| API-12-070 | POST | `/service-accounts` | Tạo tài khoản dịch vụ nội bộ |
| API-12-071 | POST | `/service-accounts/{accountCode}/credentials:rotate` | Xoay thông tin xác thực của tài khoản dịch vụ |
| API-12-072 | GET | `/realms/dh-{tenant}/.well-known/openid-configuration` | Tài liệu khám phá OIDC của realm |
| API-12-073 | GET | `/realms/dh-{tenant}/protocol/openid-connect/auth` | Điểm cuối cấp quyền (Authorization Code + PKCE) |
| API-12-074 | POST | `/realms/dh-{tenant}/protocol/openid-connect/token` | Điểm cuối token |
| API-12-075 | GET | `/realms/dh-{tenant}/protocol/openid-connect/certs` | Công bố JWKS của realm |
| API-12-076 | POST | `/realms/dh-{tenant}/protocol/openid-connect/logout` | Đăng xuất |
| API-12-077 | POST | `/realms/dh-{tenant}/protocol/openid-connect/revoke` | Thu hồi token (RFC 7009) |
| API-12-078 | GET | `/realms/dh-{tenant}/protocol/openid-connect/userinfo` | Thông tin người dùng theo token |
| API-12-079 | GET | `/revocations` | Danh sách chặn truy cập cho APISIX và DU |
| API-12-080 | POST | `/realms` | Khởi tạo realm của tenant từ mẫu |
| API-12-081 | GET | `/realms/{tenantCode}` | Trạng thái realm của tenant |
| API-12-082 | GET | `/realms/{tenantCode}/drift` | Đối chiếu cấu hình realm với mẫu |
| API-12-083 | POST | `/realms/{tenantCode}:reconcile` | Áp lại cấu hình mẫu cho realm |
| API-12-084 | POST | `/realms/{tenantCode}:suspend` | Tạm ngừng realm |
| API-12-085 | POST | `/realms/{tenantCode}:resume` | Khôi phục realm |
| API-12-086 | POST | `/decide` | Quyết định ủy quyền một yêu cầu |
| API-12-087 | POST | `/decide:batch` | Quyết định ủy quyền theo lô (tối đa 100) |
| API-12-088 | POST | `/xacml` | Quyết định theo XACML 3.0 JSON profile |
| API-12-089 | GET | `/policies` | Danh sách chính sách |
| API-12-090 | GET | `/policies/{policyCode}` | Chi tiết chính sách |
| API-12-091 | POST | `/policies` | Tạo chính sách kèm phiên bản đầu |
| API-12-092 | POST | `/policies/{policyCode}/versions` | Tạo phiên bản nháp mới |
| API-12-093 | GET | `/policies/{policyCode}/versions/{versionNo}` | Chi tiết một phiên bản chính sách |
| API-12-094 | POST | `/policies/{policyCode}/versions/{versionNo}:test` | Chạy bộ ca kiểm thử |
| API-12-095 | POST | `/policies/{policyCode}/versions/{versionNo}:dry-run` | Chạy khô trên lưu lượng thật |
| API-12-096 | POST | `/policies/{policyCode}/versions/{versionNo}:submit` | Gửi duyệt phiên bản chính sách |
| API-12-097 | POST | `/policies/{policyCode}/versions/{versionNo}:approve` | Duyệt và phát hành phiên bản chính sách |
| API-12-098 | POST | `/policies/{policyCode}/versions/{versionNo}:reject` | Từ chối phiên bản chính sách |
| API-12-099 | POST | `/policies/{policyCode}/versions/{versionNo}:revoke` | Thu hồi phiên bản đang chạy |
| API-12-100 | POST | `/policy-bundles:rollback` | Quay lui về gói chính sách đã từng chạy |
| API-12-101 | GET | `/policy-bundles` | Danh sách gói chính sách đã phát hành |
| API-12-102 | POST | `/policy-data:regenerate` | Sinh lại dữ liệu vai trò–quyền cho OPA |
| API-12-103 | GET | `/decisions` | Tra nhật ký quyết định ủy quyền |
| API-12-104 | GET | `/decisions/{decisionId}` | Chi tiết một quyết định ủy quyền |
| API-12-105 | GET | `/security-events` | Tra sự kiện xác thực và quản trị định danh |
| API-12-106 | GET | `/alerts` | Danh sách cảnh báo an ninh |
| API-12-107 | POST | `/alerts/{alertId}:acknowledge` | Xác nhận cảnh báo |
| API-12-108 | GET | `/reports/accounts` | Báo cáo tình trạng tài khoản |
| API-12-109 | GET | `/reports/mfa-coverage` | Báo cáo phủ xác thực hai yếu tố |
| API-12-110 | GET | `/settings` | Tham số phân hệ của tenant |
| API-12-111 | PUT | `/settings` | Sửa tham số phân hệ trong trần |
| API-12-112 | PUT | `/policies/{policyCode}/versions/{versionNo}` | Ghi đè nội dung bản nháp của phiên bản chính sách (tự lưu) |
| API-12-113 | GET | `/realms` | Danh sách realm của các tenant, lọc theo lệch cấu hình |

</details>

### PH-13 · Giám sát và kiểm toán

<details><summary>openapi-giam-sat-kiem-toan.yaml · 90 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-13-001 | GET | `/api/observability/v1/overview` | Tổng quan nền tảng của tenant |
| API-13-002 | GET | `/api/observability/v1/components` | Sức khỏe các thành phần nền tảng |
| API-13-003 | GET | `/api/observability/v1/deployments` | Danh sách đơn vị triển khai và tài nguyên |
| API-13-004 | GET | `/api/observability/v1/deployments/{deploymentCode}` | Chi tiết đơn vị triển khai |
| API-13-005 | GET | `/api/observability/v1/flows` | Bảng điều khiển các luồng |
| API-13-006 | GET | `/api/observability/v1/flows/{flowCode}/metrics` | Chỉ số một luồng |
| API-13-007 | GET | `/api/observability/v1/flows/{flowCode}/routes/{routeId}/metrics` | Chỉ số một route của luồng |
| API-13-008 | GET | `/api/observability/v1/endpoints/stats` | Thống kê theo endpoint |
| API-13-009 | GET | `/api/observability/v1/apis/stats` | Thống kê theo API |
| API-13-010 | GET | `/api/observability/v1/systems/{systemCode}/stats` | Thống kê theo HTTT |
| API-13-011 | GET | `/api/observability/v1/gateways` | Danh sách nút gateway |
| API-13-012 | GET | `/api/observability/v1/gateways/{nodeId}` | Chi tiết nút gateway |
| API-13-013 | GET | `/api/observability/v1/gateways/{nodeId}/resources` | Tài nguyên của nút gateway |
| API-13-014 | GET | `/api/observability/v1/kafka/cluster` | Bảng điều khiển cụm Kafka |
| API-13-015 | GET | `/api/observability/v1/dashboards/business` | Bảng điều khiển hoạt động nghiệp vụ |
| API-13-016 | GET | `/api/observability/v1/dashboards/security` | Bảng điều khiển an ninh |
| API-13-017 | GET | `/api/observability/v1/dashboard-sets` | Danh sách bộ dashboard chuẩn và trạng thái đồng bộ |
| API-13-018 | POST | `/api/observability/v1/dashboard-sets/{setCode}:sync` | Đồng bộ bộ dashboard sang Grafana của tenant |
| API-13-019 | POST | `/api/observability/v1/logs:search` | Tra log tập trung |
| API-13-020 | GET | `/api/observability/v1/logs/{logId}/context` | Ngữ cảnh quanh một dòng log |
| API-13-021 | GET | `/api/observability/v1/logs:tail` | Theo dõi log trực tiếp (SSE) |
| API-13-022 | GET | `/api/observability/v1/traces` | Tìm trace theo điều kiện |
| API-13-023 | GET | `/api/observability/v1/traces/{traceId}` | Chi tiết trace và biểu đồ thác nước |
| API-13-024 | GET | `/api/observability/v1/correlations/{traceId}` | Liên kết chỉ số, trace, log, kiểm toán theo trace_id |
| API-13-025 | POST | `/api/observability/v1/access-logs:search` | Tra nhật ký truy cập API |
| API-13-026 | GET | `/api/observability/v1/access-logs/{recordId}` | Chi tiết một lượt gọi API |
| API-13-027 | GET | `/api/observability/v1/saved-queries` | Truy vấn đã lưu của tôi và được chia sẻ |
| API-13-028 | POST | `/api/observability/v1/saved-queries` | Lưu một truy vấn |
| API-13-029 | DELETE | `/api/observability/v1/saved-queries/{queryId}` | Xóa truy vấn đã lưu |
| API-13-030 | GET | `/api/observability/v1/alerts` | Danh sách cảnh báo |
| API-13-031 | GET | `/api/observability/v1/alerts/{alertId}` | Chi tiết cảnh báo |
| API-13-032 | POST | `/api/observability/v1/alerts/{alertId}:acknowledge` | Xác nhận cảnh báo |
| API-13-033 | POST | `/api/observability/v1/alerts/{alertId}:resolve` | Đánh dấu đã xử lý |
| API-13-034 | POST | `/api/observability/v1/alerts/{alertId}:silence` | Tạm ẩn cảnh báo |
| API-13-035 | GET | `/api/observability/v1/alert-rules` | Danh sách luật cảnh báo |
| API-13-036 | POST | `/api/observability/v1/alert-rules` | Tạo luật cảnh báo kèm runbook |
| API-13-037 | GET | `/api/observability/v1/alert-rules/{ruleCode}` | Chi tiết luật cảnh báo |
| API-13-038 | PATCH | `/api/observability/v1/alert-rules/{ruleCode}` | Sửa luật cảnh báo |
| API-13-039 | POST | `/api/observability/v1/alert-rules/{ruleCode}:test` | Chạy thử luật trên dữ liệu 24 giờ gần nhất |
| API-13-040 | POST | `/api/observability/v1/alert-rules/{ruleCode}:disable` | Tắt luật cảnh báo |
| API-13-041 | POST | `/api/observability/v1/alert-rules/{ruleCode}:enable` | Bật lại luật cảnh báo |
| API-13-042 | GET | `/api/observability/v1/runbooks` | Danh sách runbook |
| API-13-043 | POST | `/api/observability/v1/runbooks` | Tạo runbook |
| API-13-044 | PATCH | `/api/observability/v1/runbooks/{runbookCode}` | Sửa runbook |
| API-13-045 | GET | `/api/observability/v1/oncall-schedules` | Danh sách lịch trực |
| API-13-046 | POST | `/api/observability/v1/oncall-schedules` | Tạo lịch trực |
| API-13-047 | PATCH | `/api/observability/v1/oncall-schedules/{scheduleCode}` | Sửa lịch trực |
| API-13-048 | GET | `/api/observability/v1/notification-channels` | Danh sách kênh thông báo |
| API-13-049 | POST | `/api/observability/v1/notification-channels` | Tạo kênh thông báo |
| API-13-050 | PATCH | `/api/observability/v1/notification-channels/{channelCode}` | Sửa kênh thông báo |
| API-13-051 | POST | `/api/observability/v1/notification-channels/{channelCode}:test` | Gửi thử qua kênh thông báo |
| API-13-052 | GET | `/api/observability/v1/alert-stats` | Thống kê hiệu quả cảnh báo |
| API-13-053 | GET | `/api/observability/v1/monitoring-health` | Sức khỏe của chính hệ thống giám sát |
| API-13-054 | GET | `/api/observability/v1/detection-rules` | Danh sách luật phát hiện UC-SEC |
| API-13-055 | PATCH | `/api/observability/v1/detection-rules/{ruleCode}` | Tinh chỉnh ngưỡng luật phát hiện |
| API-13-056 | GET | `/api/observability/v1/security-alerts` | Danh sách cảnh báo an ninh |
| API-13-057 | GET | `/api/observability/v1/security-alerts/{alertId}` | Chi tiết cảnh báo an ninh |
| API-13-058 | POST | `/api/observability/v1/security-alerts/{alertId}:acknowledge` | Tiếp nhận cảnh báo an ninh |
| API-13-059 | POST | `/api/observability/v1/security-alerts/{alertId}:close` | Đóng cảnh báo an ninh kèm kết luận |
| API-13-060 | POST | `/api/observability/v1/security-alerts/{alertId}:propose-suspension` | Đề xuất tạm ngừng HTTT |
| API-13-061 | GET | `/api/observability/v1/siem-targets` | Danh sách mục tiêu SIEM |
| API-13-062 | POST | `/api/observability/v1/siem-targets` | Tạo mục tiêu SIEM |
| API-13-063 | PATCH | `/api/observability/v1/siem-targets/{targetCode}` | Sửa mục tiêu SIEM |
| API-13-064 | POST | `/api/observability/v1/siem-targets/{targetCode}:test` | Gửi thử tới mục tiêu SIEM |
| API-13-065 | POST | `/api/observability/v1/incident-reports:generate` | Sinh báo cáo sự cố từ cảnh báo an ninh |
| API-13-066 | GET | `/api/observability/v1/incident-reports/{reportId}` | Chi tiết báo cáo sự cố |
| API-13-067 | POST | `/api/observability/v1/metrics:query` | Truy vấn số liệu tổng hợp cho PH-16 |
| API-13-068 | GET | `/api/observability/v1/metrics/summary` | Tóm tắt số liệu theo kỳ cho PH-16 |
| API-13-069 | GET | `/api/observability/v1/diagnostics/{traceId}` | Ngữ cảnh chẩn đoán theo trace_id cho PH-18 |
| API-13-070 | GET | `/api/observability/v1/settings` | Tham số quan sát 13.* của tenant |
| API-13-071 | PATCH | `/api/observability/v1/settings` | Sửa tham số, hạn mức, kiểm tra tổng hợp |
| API-13-072 | POST | `/api/platform/v1/tenants/{tenantCode}/observability:provision` | Khởi tạo quan sát và chuỗi kiểm toán cho tenant mới |
| API-13-073 | POST | `/api/platform/v1/tenants/{tenantCode}/audit-chain:close` | Đóng chuỗi kiểm toán khi tenant ngừng hoặc sáp nhập |
| API-13-074 | POST | `/api/audit/v1/records:search` | Tra cứu nhật ký kiểm toán |
| API-13-075 | GET | `/api/audit/v1/records/{auditId}` | Chi tiết bản ghi kiểm toán và xác minh băm |
| API-13-076 | GET | `/api/audit/v1/objects/{objectType}/{objectId}/history` | Lịch sử theo đối tượng cho tab Lịch sử |
| API-13-077 | POST | `/api/audit/v1/verifications` | Yêu cầu kiểm tra toàn vẹn chuỗi theo yêu cầu |
| API-13-078 | GET | `/api/audit/v1/verifications` | Danh sách lượt kiểm tra toàn vẹn |
| API-13-079 | GET | `/api/audit/v1/verifications/{verificationId}` | Kết quả một lượt kiểm tra toàn vẹn |
| API-13-080 | GET | `/api/audit/v1/anchors` | Danh sách neo băm |
| API-13-081 | GET | `/api/audit/v1/anchors/{anchorId}` | Chi tiết neo băm |
| API-13-082 | POST | `/api/audit/v1/exports` | Yêu cầu xuất bằng chứng kiểm toán ký số |
| API-13-083 | GET | `/api/audit/v1/exports/{exportId}` | Trạng thái yêu cầu xuất bằng chứng |
| API-13-084 | GET | `/api/audit/v1/exports/{exportId}/download` | Tải gói bằng chứng |
| API-13-085 | GET | `/api/audit/v1/cross-tenant-access` | Báo cáo truy cập liên tenant |
| API-13-086 | GET | `/api/audit/v1/reconciliations` | Kết quả đối chiếu số bản ghi theo DU |
| API-13-087 | GET | `/api/audit/v1/chain-status` | Trạng thái chuỗi kiểm toán của tenant |
| API-13-088 | GET | `/api/audit/v1/partitions` | Danh sách phân vùng kiểm toán |
| API-13-089 | POST | `/api/audit/v1/internal/records:batch` | Ghi lô bản ghi kiểm toán dự phòng |
| API-13-090 | POST | `/api/observability/v1/internal/alertmanager:webhook` | Nhận cảnh báo từ Alertmanager |

</details>

### PH-14 · Kết nối quốc gia

<details><summary>openapi-national.yaml · 94 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-14-001 | GET | `/api/national/v1/platforms` | Liệt kê nền tảng quốc gia |
| API-14-002 | POST | `/api/national/v1/platforms` | Khai báo nền tảng quốc gia |
| API-14-003 | GET | `/api/national/v1/platforms/{platformCode}` | Chi tiết nền tảng quốc gia |
| API-14-004 | PATCH | `/api/national/v1/platforms/{platformCode}` | Sửa nền tảng quốc gia |
| API-14-005 | POST | `/api/national/v1/platforms/{platformCode}:suspend` | Tạm ngừng nền tảng |
| API-14-006 | POST | `/api/national/v1/platforms/{platformCode}:resume` | Tiếp tục nền tảng |
| API-14-007 | POST | `/api/national/v1/platforms/{platformCode}:retire` | Ngừng dùng nền tảng |
| API-14-008 | POST | `/api/national/v1/platforms/{platformCode}:request-activation` | Gửi duyệt bật nền tảng |
| API-14-009 | POST | `/api/national/v1/platforms/{platformCode}:approve-activation` | Duyệt hoặc từ chối bật nền tảng |
| API-14-010 | GET | `/api/national/v1/services` | Liệt kê, tìm dịch vụ quốc gia |
| API-14-011 | POST | `/api/national/v1/services` | Khai báo dịch vụ quốc gia |
| API-14-012 | GET | `/api/national/v1/services/{serviceCode}` | Chi tiết dịch vụ, hợp đồng và nhãn đối chiếu |
| API-14-013 | PATCH | `/api/national/v1/services/{serviceCode}` | Sửa dịch vụ quốc gia |
| API-14-014 | POST | `/api/national/v1/service-reconciliations` | Chạy đối chiếu danh mục dịch vụ với NDXP |
| API-14-015 | GET | `/api/national/v1/service-reconciliations/{runId}` | Kết quả một lần đối chiếu |
| API-14-016 | POST | `/api/national/v1/service-reconciliations/{runId}:apply` | Áp dụng kết quả đối chiếu |
| API-14-017 | POST | `/api/national/v1/services/{serviceCode}:set-label` | Đặt nhãn đối chiếu bằng tay |
| API-14-018 | GET | `/api/national/v1/services/{serviceCode}/specs` | Danh sách phiên bản đặc tả của dịch vụ |
| API-14-019 | POST | `/api/national/v1/services/{serviceCode}/specs` | Nạp đặc tả dịch vụ |
| API-14-020 | POST | `/api/national/v1/services/{serviceCode}/specs/{specVersion}:activate` | Kích hoạt phiên bản đặc tả |
| API-14-021 | GET | `/api/national/v1/services/{serviceCode}/exposure` | Xem cung cấp lại của dịch vụ |
| API-14-022 | PUT | `/api/national/v1/services/{serviceCode}/exposure` | Khai báo cung cấp lại dịch vụ |
| API-14-023 | POST | `/api/national/v1/services/{serviceCode}/exposure:publish` | Công bố cung cấp lại lên danh mục dịch vụ PH-02 |
| API-14-024 | GET | `/api/national/v1/routing-rules` | Liệt kê luật định tuyến |
| API-14-025 | POST | `/api/national/v1/routing-rules` | Tạo luật định tuyến |
| API-14-026 | PATCH | `/api/national/v1/routing-rules/{ruleId}` | Sửa luật định tuyến |
| API-14-027 | POST | `/api/national/v1/routing-rules/{ruleId}:approve` | Duyệt hoặc từ chối luật định tuyến |
| API-14-028 | POST | `/api/national/v1/routing-rules:simulate` | Mô phỏng định tuyến |
| API-14-029 | GET | `/api/national/v1/certificates` | Liệt kê chứng thư số |
| API-14-030 | POST | `/api/national/v1/certificates` | Nạp chứng thư số |
| API-14-031 | GET | `/api/national/v1/certificates/{certCode}` | Chi tiết chứng thư số |
| API-14-032 | POST | `/api/national/v1/certificates/{certCode}:request-activation` | Yêu cầu kích hoạt chứng thư |
| API-14-033 | POST | `/api/national/v1/certificates/{certCode}:approve-activation` | Duyệt hoặc từ chối kích hoạt chứng thư |
| API-14-034 | POST | `/api/national/v1/certificates/{certCode}:revoke` | Thu hồi chứng thư số |
| API-14-035 | GET | `/api/national/v1/trust-store` | Xem chuỗi tin cậy và danh sách thu hồi |
| API-14-036 | POST | `/api/national/v1/trust-store:refresh` | Làm mới chuỗi tin cậy và danh sách thu hồi |
| API-14-037 | GET | `/api/national/v1/signature-incidents` | Liệt kê sự cố chữ ký |
| API-14-038 | POST | `/api/national/v1/signature-incidents/{incidentId}:transition` | Xử lý sự cố chữ ký |
| API-14-039 | POST | `/api/national/v1/platforms/{platformCode}/credentials:rotate` | Xoay vòng thông tin xác thực nền tảng |
| API-14-040 | POST | `/api/national/v1/platforms/{platformCode}/token:test` | Thử lấy token của nền tảng |
| API-14-041 | GET | `/api/national/v1/quotas` | Liệt kê hạn mức |
| API-14-042 | POST | `/api/national/v1/quotas` | Khai báo hạn mức do trung ương áp |
| API-14-043 | GET | `/api/national/v1/quotas/usage` | Mức dùng hạn mức hiện tại |
| API-14-044 | GET | `/api/national/v1/quota-allocations` | Liệt kê phân bổ hạn mức theo HTTT |
| API-14-045 | PUT | `/api/national/v1/quota-allocations/{systemCode}` | Đặt phân bổ hạn mức cho một HTTT |
| API-14-046 | GET | `/api/national/v1/cache/stats` | Thống kê đệm |
| API-14-047 | POST | `/api/national/v1/cache:invalidate` | Vô hiệu đệm |
| API-14-048 | GET | `/api/national/v1/inbound-endpoints` | Liệt kê điểm cuối chiều vào |
| API-14-049 | POST | `/api/national/v1/inbound-endpoints` | Đăng ký điểm cuối chiều vào |
| API-14-050 | PATCH | `/api/national/v1/inbound-endpoints/{endpointCode}` | Sửa điểm cuối chiều vào |
| API-14-051 | GET | `/api/national/v1/inbound-endpoints/{endpointCode}/allowed-senders` | Danh sách nguồn được phép |
| API-14-052 | PUT | `/api/national/v1/inbound-endpoints/{endpointCode}/allowed-senders` | Đặt danh sách nguồn được phép |
| API-14-053 | GET | `/api/national/v1/sync/runs` | Liệt kê phiên đồng bộ |
| API-14-054 | POST | `/api/national/v1/sync/catalog-runs` | Chạy đồng bộ danh mục dịch vụ lên Bộ |
| API-14-055 | GET | `/api/national/v1/sync/runs/{runId}` | Chi tiết một phiên đồng bộ |
| API-14-056 | POST | `/api/national/v1/sync/master-data-runs` | Chạy đồng bộ dữ liệu chủ |
| API-14-057 | POST | `/api/national/v1/sync/runs/{runId}:retry` | Thử lại bản ghi lỗi của phiên đồng bộ |
| API-14-058 | GET | `/api/national/v1/health` | Sức khỏe nền tảng quốc gia |
| API-14-059 | POST | `/api/national/v1/platforms/{platformCode}:probe` | Kiểm tra kết nối tay |
| API-14-060 | GET | `/api/national/v1/dashboard` | Tổng quan kết nối quốc gia |
| API-14-061 | GET | `/api/national/v1/transactions` | Tra cứu giao dịch quốc gia |
| API-14-062 | GET | `/api/national/v1/transactions/{transactionCode}` | Chi tiết giao dịch (nội dung đã che) |
| API-14-063 | POST | `/api/national/v1/transactions/{transactionCode}:reveal` | Xem nội dung bản tin đầy đủ có lý do |
| API-14-064 | POST | `/api/national/v1/transactions:export-evidence` | Xuất bằng chứng giao dịch |
| API-14-065 | GET | `/api/national/v1/usage` | Nhật ký khai thác theo HTTT |
| API-14-066 | POST | `/api/national/v1/usage:export` | Xuất báo cáo sử dụng |
| API-14-067 | GET | `/api/national/v1/anomaly-alerts` | Liệt kê cảnh báo bất thường khai thác |
| API-14-068 | POST | `/api/national/v1/anomaly-alerts/{alertId}:resolve` | Xử lý cảnh báo bất thường |
| API-14-069 | POST | `/api/national/v1/reports/quota-efficiency` | Sinh báo cáo hạn mức và hiệu quả đệm |
| API-14-070 | GET | `/api/national/v1/settings` | Xem tham số phân hệ |
| API-14-071 | PUT | `/api/national/v1/settings` | Đặt tham số phân hệ |
| API-14-072 | POST | `/api/national/v1/migration/parallel-runs` | Tạo phiên chạy song song với hệ cũ |
| API-14-073 | GET | `/api/national/v1/migration/parallel-runs/{runId}` | Kết quả phiên chạy song song |
| API-14-074 | POST | `/api/national/v1/migration/legacy-services:import` | Nhập cấu hình dịch vụ từ hệ cũ |
| API-14-075 | POST | `/internal/national/v1/invocations` | Gọi dịch vụ quốc gia qua điểm gọi chung |
| API-14-076 | POST | `/internal/national/v1/async-invocations` | Gửi yêu cầu bất đồng bộ vào hàng chờ |
| API-14-077 | GET | `/internal/national/v1/async-invocations/{requestId}` | Tra kết quả yêu cầu bất đồng bộ |
| API-14-078 | POST | `/internal/national/v1/async-invocations/{requestId}:cancel` | Hủy yêu cầu bất đồng bộ còn trong hàng chờ |
| API-14-079 | GET | `/internal/national/v1/national-catalogs` | Liệt kê danh mục dùng chung quốc gia |
| API-14-080 | GET | `/internal/national/v1/national-catalogs/{remoteCode}/structure` | Cấu trúc một danh mục quốc gia |
| API-14-081 | GET | `/internal/national/v1/national-catalogs/{remoteCode}/data` | Dữ liệu một danh mục quốc gia |
| API-14-082 | POST | `/internal/national/v1/national-catalogs/{remoteCode}/proposals` | Gửi đề xuất bổ sung danh mục quốc gia |
| API-14-083 | GET | `/internal/national/v1/national-catalogs/{remoteCode}/proposals/{proposalId}` | Trạng thái đề xuất bổ sung danh mục |
| API-14-084 | POST | `/inbound/v1/{endpointCode}/{serviceCode}` | Tiếp nhận yêu cầu từ nền tảng quốc gia |
| API-14-085 | POST | `/inbound/v1/{endpointCode}/notifications` | Tiếp nhận thông báo thay đổi từ quốc gia |
| API-14-086 | POST | `/api/national/v1/platforms/{platformCode}/breaker:set` | Ép đóng hoặc mở ngắt mạch bằng tay |
| API-14-087 | POST | `/api/national/v1/open-datasets` | Công bố tập dữ liệu mở lên NDOP |
| API-14-088 | POST | `/api/national/v1/open-datasets/{datasetCode}:withdraw` | Gỡ tập dữ liệu mở |
| API-14-089 | POST | `/api/national/v1/migration/parallel-runs/{runId}/observations` | Gửi quan sát cho phiên chạy song song |
| API-14-090 | POST | `/api/national/v1/inbound-endpoints/{endpointCode}:confirm` | Xác nhận vân tay chứng thư nguồn và bật điểm cuối |
| API-14-091 | GET | `/internal/national/v1/runtime-config` | Ảnh chụp cấu hình không bí mật cho cổng quốc gia |
| API-14-092 | DELETE | `/api/national/v1/certificates/{certCode}` | Xóa chứng thư chưa từng kích hoạt |
| API-14-093 | GET | `/api/national/v1/approval-requests` | Liệt kê yêu cầu chờ duyệt bốn mắt của phân hệ |
| API-14-094 | POST | `/api/national/v1/approval-requests/{approvalId}:decide` | Duyệt hoặc từ chối một yêu cầu chờ duyệt |

</details>

### PH-15 · Cổng nhà phát triển

<details><summary>openapi-portal.yaml · 142 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-15-001 | GET | `/public/home` | Trang chủ cổng cho khách ẩn danh |
| API-15-002 | GET | `/home` | Trang chủ cổng cho người dùng đã đăng nhập |
| API-15-003 | GET | `/public/catalog/apis` | Danh mục dịch vụ công khai |
| API-15-004 | GET | `/public/catalog/apis/{apiCode}` | Chi tiết dịch vụ công khai |
| API-15-005 | GET | `/catalog/apis` | Duyệt, lọc, sắp xếp danh mục dịch vụ |
| API-15-006 | GET | `/catalog/facets` | Giá trị bộ lọc (facets) của danh mục |
| API-15-007 | GET | `/catalog/apis/{apiCode}` | Chi tiết dịch vụ: phiên bản, gói, SLA |
| API-15-008 | GET | `/catalog/apis/{apiCode}/usage` | Đường dẫn sử dụng của dịch vụ |
| API-15-009 | GET | `/catalog/sync-status` | Trạng thái đồng bộ danh mục |
| API-15-010 | GET | `/public/search` | Tìm kiếm toàn văn công khai |
| API-15-011 | GET | `/search` | Tìm kiếm toàn văn theo quyền xem |
| API-15-012 | GET | `/search/suggest` | Gợi ý tìm kiếm |
| API-15-013 | GET | `/catalog/topics` | Danh sách dịch vụ sự kiện (topic) |
| API-15-014 | GET | `/catalog/topics/{topicCode}` | Chi tiết dịch vụ sự kiện |
| API-15-015 | GET | `/catalog/apis/{apiCode}/versions` | Danh sách phiên bản API |
| API-15-016 | GET | `/catalog/apis/{apiCode}/versions/{versionNo}/spec` | Tải đặc tả của một phiên bản |
| API-15-017 | GET | `/catalog/apis/{apiCode}/versions/{versionNo}/operations` | Các thao tác của đặc tả OpenAPI |
| API-15-018 | GET | `/catalog/topics/{topicCode}/events` | Kênh, thông điệp của dịch vụ sự kiện (AsyncAPI) |
| API-15-019 | GET | `/catalog/apis/{apiCode}/samples` | Mẫu mã gọi API |
| API-15-020 | GET | `/catalog/apis/{apiCode}/diff` | So sánh hai phiên bản API |
| API-15-021 | GET | `/catalog/apis/{apiCode}/changelog` | Changelog và lộ trình ngừng dùng |
| API-15-022 | GET | `/content/pages` | Danh sách trang nội dung (soạn thảo) |
| API-15-023 | POST | `/content/pages` | Tạo trang nội dung Markdown |
| API-15-024 | GET | `/content/pages/{pageCode}` | Chi tiết trang nội dung (soạn thảo) |
| API-15-025 | PUT | `/content/pages/{pageCode}` | Sửa trang nội dung |
| API-15-026 | POST | `/content/pages/{pageCode}:submit` | Gửi duyệt trang nội dung |
| API-15-027 | POST | `/content/pages/{pageCode}:approve` | Duyệt và đăng trang |
| API-15-028 | POST | `/content/pages/{pageCode}:reject` | Từ chối duyệt trang |
| API-15-029 | POST | `/content/pages/{pageCode}:unpublish` | Gỡ đăng trang |
| API-15-030 | GET | `/content/pages/{pageCode}/versions` | Danh sách phiên bản của trang |
| API-15-031 | GET | `/content/pages/{pageCode}/versions/{versionNo}` | Chi tiết một phiên bản trang |
| API-15-032 | POST | `/content/pages/{pageCode}/versions/{versionNo}:restore` | Khôi phục phiên bản trang thành bản nháp |
| API-15-033 | POST | `/content/attachments` | Tải ảnh đính kèm cho trang |
| API-15-034 | GET | `/public/pages` | Danh sách trang công khai |
| API-15-035 | GET | `/public/pages/{pageCode}` | Xem trang công khai |
| API-15-036 | GET | `/pages` | Danh sách trang theo quyền xem |
| API-15-037 | GET | `/pages/{pageCode}` | Xem trang theo quyền xem |
| API-15-038 | GET | `/content/git-sources` | Danh sách nguồn Git nhập nội dung |
| API-15-039 | POST | `/content/git-sources` | Khai báo nguồn Git |
| API-15-040 | POST | `/content/git-sources/{sourceId}:sync` | Đồng bộ nội dung từ kho Git |
| API-15-041 | GET | `/me` | Hồ sơ người dùng hiện tại |
| API-15-042 | PUT | `/me` | Sửa hồ sơ cá nhân |
| API-15-043 | GET | `/me/sessions` | Danh sách phiên đăng nhập |
| API-15-044 | DELETE | `/me/sessions/{sessionId}` | Đăng xuất một phiên |
| API-15-045 | POST | `/developer-registrations` | Tự đăng ký tài khoản dh-dev |
| API-15-046 | POST | `/developer-registrations:verify-email` | Xác minh thư điện tử đăng ký |
| API-15-047 | GET | `/terms/current` | Điều khoản sử dụng hiện hành |
| API-15-048 | POST | `/terms/acceptances` | Chấp nhận điều khoản sử dụng |
| API-15-049 | GET | `/teams` | Danh sách nhóm phát triển |
| API-15-050 | POST | `/teams` | Tạo nhóm phát triển |
| API-15-051 | POST | `/teams/{teamCode}/invitations` | Mời thành viên vào nhóm |
| API-15-052 | POST | `/me/invitations/{invitationId}:respond` | Phản hồi lời mời vào nhóm |
| API-15-053 | DELETE | `/teams/{teamCode}/members/{userId}` | Gỡ thành viên khỏi nhóm |
| API-15-054 | POST | `/me:request-erasure` | Yêu cầu xóa tài khoản |
| API-15-055 | GET | `/apps` | Danh sách ứng dụng của tôi |
| API-15-056 | POST | `/apps` | Tạo ứng dụng sandbox |
| API-15-057 | GET | `/apps/{appCode}` | Chi tiết ứng dụng |
| API-15-058 | PATCH | `/apps/{appCode}` | Sửa ứng dụng |
| API-15-059 | POST | `/apps/{appCode}:archive` | Lưu trữ ứng dụng |
| API-15-060 | POST | `/apps/{appCode}:restore` | Khôi phục ứng dụng đã lưu trữ |
| API-15-061 | GET | `/apps/{appCode}/credentials` | Danh sách thông tin xác thực của ứng dụng |
| API-15-062 | POST | `/apps/{appCode}/credentials` | Cấp thông tin xác thực sandbox (client_credentials hoặc API key) |
| API-15-063 | POST | `/apps/{appCode}/credentials/{credentialId}:rotate` | Xoay vòng thông tin xác thực |
| API-15-064 | POST | `/apps/{appCode}/credentials/{credentialId}:revoke` | Thu hồi thông tin xác thực |
| API-15-065 | GET | `/apps/{appCode}/prod-credentials` | Tham chiếu thông tin xác thực production của ứng dụng |
| API-15-066 | GET | `/apps/{appCode}/members` | Danh sách thành viên ứng dụng |
| API-15-067 | PUT | `/apps/{appCode}/members/{userId}` | Giao hoặc đổi vai trò thành viên ứng dụng |
| API-15-068 | DELETE | `/apps/{appCode}/members/{userId}` | Gỡ thành viên khỏi ứng dụng |
| API-15-069 | GET | `/catalog/apis/{apiCode}/sandbox` | Xem hồ sơ sandbox của dịch vụ |
| API-15-070 | PUT | `/catalog/apis/{apiCode}/sandbox` | Khai báo hồ sơ sandbox của dịch vụ |
| API-15-071 | POST | `/try/requests:validate` | Kiểm tra yêu cầu thử trước khi gửi |
| API-15-072 | POST | `/try/requests` | Thử API (sandbox hoặc production) |
| API-15-073 | GET | `/try/requests/{tryId}` | Xem một lượt thử |
| API-15-074 | GET | `/try/quota` | Hạn mức thử còn lại |
| API-15-075 | GET | `/try/history` | Lịch sử thử của tôi |
| API-15-076 | DELETE | `/try/history` | Xóa lịch sử thử của tôi |
| API-15-077 | GET | `/try/collections` | Danh sách bộ sưu tập yêu cầu |
| API-15-078 | POST | `/try/collections` | Tạo bộ sưu tập yêu cầu |
| API-15-079 | PUT | `/try/collections/{collectionId}` | Sửa bộ sưu tập yêu cầu |
| API-15-080 | DELETE | `/try/collections/{collectionId}` | Xóa bộ sưu tập yêu cầu |
| API-15-081 | GET | `/try/collections/{collectionId}/export` | Xuất bộ sưu tập (Postman, Bruno, HTTP) |
| API-15-082 | POST | `/internal/v1/sandbox/authorize` | forward-auth: kiểm tra ứng dụng và hạn mức của lời gọi sandbox |
| API-15-083 | GET | `/admin/try-production` | Danh sách trạng thái thử production theo dịch vụ |
| API-15-084 | PUT | `/admin/try-production/{apiCode}` | Đề xuất bật thử production cho dịch vụ |
| API-15-085 | POST | `/admin/try-production/{apiCode}:approve` | Duyệt bật thử production |
| API-15-086 | POST | `/admin/try-production/{apiCode}:disable` | Tắt thử production |
| API-15-087 | POST | `/subscriptions` | Gửi đăng ký sử dụng API production |
| API-15-088 | GET | `/subscriptions` | Danh sách đăng ký sử dụng của tổ chức |
| API-15-089 | GET | `/subscriptions/{subscriptionId}` | Chi tiết và dòng thời gian đăng ký sử dụng |
| API-15-090 | POST | `/subscriptions/{subscriptionId}:cancel` | Hủy đăng ký sử dụng |
| API-15-091 | POST | `/onboarding/applications` | Gửi hồ sơ kết nạp HTTT (F-01) |
| API-15-092 | GET | `/onboarding/applications` | Danh sách hồ sơ kết nạp của tôi |
| API-15-093 | GET | `/onboarding/applications/{applicationId}` | Chi tiết hồ sơ kết nạp |
| API-15-094 | POST | `/publications` | Gửi công bố API (F-02) |
| API-15-095 | GET | `/publications` | Danh sách công bố API của tôi |
| API-15-096 | GET | `/publications/{publicationId}` | Chi tiết công bố API |
| API-15-097 | GET | `/dashboard` | Bảng điều khiển cá nhân |
| API-15-098 | GET | `/apps/{appCode}/stats` | Thống kê lượt gọi và lỗi của ứng dụng |
| API-15-099 | GET | `/apps/{appCode}/logs` | Nhật ký gọi của ứng dụng (đã che dữ liệu) |
| API-15-100 | GET | `/apps/{appCode}/logs/{logId}` | Chi tiết một bản ghi nhật ký gọi |
| API-15-101 | GET | `/notification-subscriptions` | Danh sách theo dõi thông báo thay đổi API |
| API-15-102 | PUT | `/notification-subscriptions/{apiCode}` | Đăng ký hoặc sửa theo dõi thông báo của một API |
| API-15-103 | DELETE | `/notification-subscriptions/{apiCode}` | Bỏ theo dõi thông báo của một API |
| API-15-104 | GET | `/inbox` | Hộp thông báo |
| API-15-105 | POST | `/inbox/{messageId}:read` | Đánh dấu một thông báo đã đọc |
| API-15-106 | POST | `/inbox:read-all` | Đánh dấu tất cả thông báo đã đọc |
| API-15-107 | GET | `/catalog/apis/{apiCode}/questions` | Danh sách hỏi đáp của một API |
| API-15-108 | POST | `/catalog/apis/{apiCode}/questions` | Gửi câu hỏi hoặc báo lỗi tài liệu của một API |
| API-15-109 | POST | `/feedback` | Gửi đánh giá trang hoặc phản hồi |
| API-15-110 | POST | `/support/tickets` | Tạo phiếu hỗ trợ |
| API-15-111 | GET | `/support/tickets` | Danh sách phiếu hỗ trợ của tôi |
| API-15-112 | GET | `/support/tickets/{ticketCode}` | Chi tiết phiếu hỗ trợ |
| API-15-113 | POST | `/support/tickets/{ticketCode}/messages` | Nhắn thêm vào phiếu hỗ trợ |
| API-15-114 | GET | `/admin/support/tickets` | Danh sách phiếu hỗ trợ cần xử lý |
| API-15-115 | POST | `/admin/support/tickets/{ticketCode}:transition` | Chuyển trạng thái, trả lời phiếu hỗ trợ |
| API-15-116 | GET | `/admin/branding` | Xem cấu hình nhận diện cổng |
| API-15-117 | PUT | `/admin/branding` | Sửa cấu hình nhận diện cổng |
| API-15-118 | POST | `/admin/branding/logo` | Tải logo cổng |
| API-15-119 | GET | `/admin/settings` | Xem tham số cổng |
| API-15-120 | PUT | `/admin/settings` | Sửa tham số cổng |
| API-15-121 | GET | `/admin/dev-accounts` | Danh sách tài khoản dh-dev |
| API-15-122 | POST | `/admin/dev-accounts/{userId}:approve` | Duyệt tài khoản dh-dev |
| API-15-123 | POST | `/admin/dev-accounts/{userId}:reject` | Từ chối tài khoản dh-dev |
| API-15-124 | POST | `/admin/dev-accounts/{userId}:lock` | Khóa tài khoản dh-dev |
| API-15-125 | POST | `/admin/dev-accounts/{userId}:unlock` | Mở khóa tài khoản dh-dev |
| API-15-126 | POST | `/admin/apps/{appCode}:suspend` | Tạm khóa ứng dụng sandbox |
| API-15-127 | POST | `/admin/apps/{appCode}:resume` | Mở khóa ứng dụng sandbox |
| API-15-128 | GET | `/admin/audit` | Nhật ký truy cập và thử API của cổng |
| API-15-129 | GET | `/admin/usage-report` | Báo cáo sử dụng cổng |
| API-15-130 | POST | `/admin/audit:export` | Xuất nhật ký kiểm toán của cổng |
| API-15-131 | POST | `/admin/sync:run` | Chạy đồng bộ danh mục với PH-02 |
| API-15-132 | GET | `/admin/sync/runs` | Lịch sử các lần đồng bộ |
| API-15-133 | POST | `/admin/reconciliations` | Chạy đối soát danh mục với PH-02 |
| API-15-134 | GET | `/admin/reconciliations/latest` | Báo cáo đối soát gần nhất |
| API-15-135 | POST | `/admin/migrations` | Tải gói di trú nội dung portal hệ cũ |
| API-15-136 | GET | `/admin/migrations/{migrationId}` | Xem tiến độ và báo cáo xem trước di trú |
| API-15-137 | POST | `/admin/migrations/{migrationId}:confirm` | Xác nhận áp dụng gói di trú |
| API-15-138 | GET | `/content/attachments/{attachmentId}` | Đọc ảnh đính kèm của trang |
| API-15-139 | GET | `/public/branding` | Nhận diện công khai của cổng |
| API-15-140 | GET | `/inbox/unread-count` | Số thông báo chưa đọc |
| API-15-141 | GET | `/apps:check-code` | Kiểm tra mã ứng dụng đã dùng chưa |
| API-15-142 | GET | `/content/pages/{pageCode}/diff` | So sánh hai phiên bản của trang |

</details>

### PH-16 · Báo cáo chỉ tiêu và sổ kiến trúc

<details><summary>openapi-kpi.yaml · 130 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-16-001 | GET | `/indicators` | Danh sách chỉ tiêu |
| API-16-002 | POST | `/indicators` | Tạo chỉ tiêu và phiên bản nháp đầu tiên |
| API-16-003 | GET | `/indicators/{indicatorCode}` | Chi tiết chỉ tiêu |
| API-16-004 | GET | `/indicators/{indicatorCode}/versions` | Danh sách phiên bản định nghĩa |
| API-16-005 | POST | `/indicators/{indicatorCode}/versions` | Mở phiên bản định nghĩa mới |
| API-16-006 | GET | `/indicators/{indicatorCode}/versions/{version}` | Chi tiết phiên bản, so sánh với phiên bản khác |
| API-16-007 | PATCH | `/indicators/{indicatorCode}/versions/{version}` | Sửa công thức, mục tiêu, ngưỡng của phiên bản nháp |
| API-16-008 | POST | `/indicators/{indicatorCode}/versions/{version}:validate` | Kiểm cú pháp công thức |
| API-16-009 | POST | `/indicators/{indicatorCode}/versions/{version}:dry-run` | Thử tính trên dữ liệu kỳ trước |
| API-16-010 | GET | `/metrics` | Danh sách biến quan sát có thể dùng |
| API-16-011 | POST | `/indicators/{indicatorCode}/versions/{version}:submit` | Gửi duyệt phiên bản định nghĩa |
| API-16-012 | POST | `/indicators/{indicatorCode}/versions/{version}:approve` | Duyệt phiên bản định nghĩa |
| API-16-013 | POST | `/indicators/{indicatorCode}/versions/{version}:request-changes` | Yêu cầu sửa phiên bản định nghĩa |
| API-16-014 | POST | `/indicators/{indicatorCode}/versions/{version}:withdraw` | Rút phiên bản khỏi hàng chờ duyệt |
| API-16-015 | POST | `/indicators/{indicatorCode}:retire` | Ngừng, thay thế chỉ tiêu |
| API-16-016 | GET | `/groups` | Danh sách nhóm chỉ tiêu và trọng số |
| API-16-017 | PUT | `/groups` | Đặt nhóm chỉ tiêu và trọng số |
| API-16-018 | POST | `/indicators:adopt-common` | Kế thừa chỉ tiêu mẫu COMMON |
| API-16-019 | GET | `/common-updates` | Danh sách cập nhật mẫu chờ quyết định |
| API-16-020 | POST | `/common-updates/{indicatorCode}:decide` | Chấp nhận hoặc bỏ qua cập nhật mẫu |
| API-16-021 | GET | `/sources` | Danh sách nguồn số liệu |
| API-16-022 | POST | `/sources` | Đăng ký nguồn số liệu |
| API-16-023 | GET | `/sources/{sourceCode}` | Chi tiết nguồn số liệu, độ tươi |
| API-16-024 | PATCH | `/sources/{sourceCode}` | Sửa nguồn số liệu |
| API-16-025 | POST | `/sources/{sourceCode}:test` | Thử đọc nguồn |
| API-16-026 | POST | `/sources/{sourceCode}:pause` | Tạm dừng nguồn |
| API-16-027 | POST | `/sources/{sourceCode}:resume` | Tiếp tục nguồn |
| API-16-028 | POST | `/sources/{sourceCode}:retire` | Ngừng nguồn |
| API-16-029 | POST | `/sources/{sourceCode}:pull` | Kéo số liệu ngay hoặc đọc bù |
| API-16-030 | POST | `/ingest/observations` | Nhận quan sát qua API đẩy |
| API-16-031 | GET | `/manual-values` | Danh sách số liệu nhập tay |
| API-16-032 | POST | `/manual-values` | Tạo số liệu nhập tay |
| API-16-033 | GET | `/manual-values/{manualId}` | Chi tiết số liệu nhập tay |
| API-16-034 | PATCH | `/manual-values/{manualId}` | Sửa số liệu nhập tay nháp |
| API-16-035 | POST | `/manual-values/{manualId}/evidence` | Đính kèm bằng chứng |
| API-16-036 | GET | `/manual-values/template` | Tải tệp mẫu nhập số liệu |
| API-16-037 | POST | `/manual-values:import` | Tải tệp nhập số liệu lên xem trước |
| API-16-038 | POST | `/manual-values/imports/{importId}:commit` | Chốt nhập tệp đã xem trước |
| API-16-039 | POST | `/manual-values/{manualId}:submit` | Gửi số liệu nhập tay chờ xác nhận |
| API-16-040 | POST | `/manual-values/{manualId}:accept` | Xác nhận số liệu nhập tay |
| API-16-041 | POST | `/manual-values/{manualId}:reject` | Từ chối số liệu nhập tay |
| API-16-042 | GET | `/sources/{sourceCode}/ingest-logs` | Nhật ký tiếp nhận của nguồn |
| API-16-043 | GET | `/observations` | Danh sách quan sát |
| API-16-044 | GET | `/rejected-observations` | Danh sách quan sát bị loại |
| API-16-045 | POST | `/rejected-observations:reprocess` | Xử lý lại quan sát bị loại |
| API-16-046 | GET | `/periods` | Danh sách kỳ báo cáo |
| API-16-047 | POST | `/periods` | Tạo kỳ báo cáo |
| API-16-048 | GET | `/periods/{periodCode}` | Chi tiết kỳ báo cáo |
| API-16-049 | GET | `/runs` | Danh sách lần tổng hợp |
| API-16-050 | POST | `/periods/{periodCode}/runs` | Chạy tổng hợp kỳ |
| API-16-051 | GET | `/runs/{runId}` | Chi tiết lần tổng hợp |
| API-16-052 | POST | `/runs/{runId}:cancel` | Hủy lần tổng hợp |
| API-16-053 | GET | `/runs/{runId}/values` | Giá trị chỉ tiêu của lần tổng hợp |
| API-16-054 | GET | `/values/{valueId}/lineage` | Dòng truy nguồn của giá trị |
| API-16-055 | POST | `/periods/{periodCode}:recompute` | Tính lại kỳ chưa chốt |
| API-16-056 | GET | `/periods/{periodCode}/status-changes` | Lịch sử đổi trạng thái chỉ tiêu trong kỳ |
| API-16-057 | POST | `/periods/{periodCode}:close` | Chốt kỳ |
| API-16-058 | POST | `/periods/{periodCode}:reopen` | Mở lại kỳ đã chốt |
| API-16-059 | GET | `/report-templates` | Danh sách mẫu báo cáo |
| API-16-060 | POST | `/report-templates` | Tạo mẫu báo cáo |
| API-16-061 | GET | `/report-templates/{templateCode}` | Chi tiết mẫu báo cáo |
| API-16-062 | PATCH | `/report-templates/{templateCode}` | Sửa mẫu báo cáo |
| API-16-063 | POST | `/report-templates/{templateCode}:preview` | Xem trước mẫu báo cáo |
| API-16-064 | GET | `/reports` | Danh sách báo cáo |
| API-16-065 | POST | `/reports` | Lập bản nháp báo cáo |
| API-16-066 | GET | `/reports/{reportCode}` | Chi tiết báo cáo |
| API-16-067 | PATCH | `/reports/{reportCode}` | Sửa tiêu đề, thuyết minh báo cáo nháp |
| API-16-068 | PUT | `/reports/{reportCode}/explanations/{indicatorCode}` | Lưu giải trình chỉ tiêu chệch |
| API-16-069 | POST | `/reports/{reportCode}:refresh` | Làm mới số liệu của bản nháp |
| API-16-070 | GET | `/reports/{reportCode}/preview` | Xem trước báo cáo |
| API-16-071 | POST | `/reports/{reportCode}:submit` | Gửi duyệt báo cáo |
| API-16-072 | POST | `/reports/{reportCode}:approve` | Duyệt báo cáo |
| API-16-073 | POST | `/reports/{reportCode}:request-changes` | Yêu cầu sửa báo cáo |
| API-16-074 | POST | `/reports/{reportCode}:publish` | Công bố báo cáo chính thức |
| API-16-075 | POST | `/reports/{reportCode}:correct` | Đính chính báo cáo đã công bố |
| API-16-076 | POST | `/reports/{reportCode}:withdraw` | Rút báo cáo đã công bố |
| API-16-077 | GET | `/reports/{reportCode}/versions` | Lịch sử phiên bản báo cáo |
| API-16-078 | GET | `/review-queue` | Hàng đợi chờ duyệt, chờ xác nhận |
| API-16-079 | POST | `/exports` | Yêu cầu xuất tệp |
| API-16-080 | GET | `/exports/{exportId}` | Trạng thái việc xuất |
| API-16-081 | GET | `/exports/{exportId}/file` | Tải tệp đã xuất |
| API-16-082 | GET | `/distributions` | Danh sách phân phối |
| API-16-083 | POST | `/distributions` | Tạo danh sách phân phối |
| API-16-084 | PATCH | `/distributions/{distributionCode}` | Sửa danh sách phân phối |
| API-16-085 | GET | `/distributions/{distributionCode}/deliveries` | Lịch sử gửi của danh sách phân phối |
| API-16-086 | GET | `/feed/indicator-values` | Đọc giá trị chỉ tiêu cho hệ khác |
| API-16-087 | GET | `/feed/reports` | Đọc báo cáo đã công bố cho hệ khác |
| API-16-088 | GET | `/reports/{reportCode}/evidence` | Bằng chứng công bố báo cáo |
| API-16-089 | GET | `/cards` | Thẻ chỉ tiêu cho trang Tổng quan |
| API-16-090 | GET | `/dashboard` | Bảng điều khiển năm nhóm |
| API-16-091 | GET | `/indicators/{indicatorCode}/series` | Chuỗi thời gian của chỉ tiêu |
| API-16-092 | GET | `/cross-tenant/comparison` | So sánh liên tenant ẩn danh |
| API-16-093 | GET | `/ops/overview` | Tình trạng thu thập, tính toán |
| API-16-094 | GET | `/arch/components` | Danh sách thành phần kiến trúc |
| API-16-095 | POST | `/arch/components` | Khai báo thành phần kiến trúc |
| API-16-096 | GET | `/arch/components/{componentCode}` | Chi tiết thành phần kiến trúc |
| API-16-097 | PATCH | `/arch/components/{componentCode}` | Sửa thành phần kiến trúc |
| API-16-098 | POST | `/arch/components/{componentCode}/versions` | Thêm phiên bản thành phần |
| API-16-099 | PUT | `/arch/components/{componentCode}/dependencies` | Đặt phụ thuộc của thành phần |
| API-16-100 | POST | `/arch/components/{componentCode}:change-lifecycle` | Chuyển vòng đời thành phần |
| API-16-101 | POST | `/ingest/arch-components` | Tự đăng ký thành phần qua API |
| API-16-102 | GET | `/compliance/criteria-sets` | Danh sách bộ tiêu chí tuân thủ |
| API-16-103 | POST | `/compliance/criteria-sets` | Tạo phiên bản bộ tiêu chí |
| API-16-104 | POST | `/compliance/criteria-sets/{version}:activate` | Kích hoạt phiên bản bộ tiêu chí |
| API-16-105 | POST | `/arch/components/{componentCode}/assessments` | Lập đánh giá tuân thủ |
| API-16-106 | PATCH | `/arch/assessments/{assessmentId}` | Sửa đánh giá nháp |
| API-16-107 | POST | `/arch/assessments/{assessmentId}:submit` | Gửi đánh giá chờ xác nhận |
| API-16-108 | POST | `/arch/assessments/{assessmentId}:confirm` | Xác nhận đánh giá |
| API-16-109 | POST | `/arch/assessments/{assessmentId}:reject` | Từ chối đánh giá |
| API-16-110 | POST | `/arch/components/{componentCode}/waivers` | Cấp miễn trừ có hạn |
| API-16-111 | POST | `/arch/reconciliations` | Đối chiếu sổ kiến trúc với phân hệ nguồn |
| API-16-112 | GET | `/arch/reconciliations/{reconId}` | Kết quả đối chiếu sổ kiến trúc |
| API-16-113 | POST | `/arch/reconciliations/{reconId}/items/{itemId}:resolve` | Xử lý một mục lệch |
| API-16-114 | GET | `/national/templates` | Danh sách mẫu gói quốc gia |
| API-16-115 | POST | `/national/templates` | Tạo phiên bản mẫu gói quốc gia |
| API-16-116 | GET | `/national/templates/{templateCode}` | Chi tiết mẫu gói quốc gia |
| API-16-117 | POST | `/national/templates/{templateCode}/versions/{version}:activate` | Kích hoạt phiên bản mẫu gói |
| API-16-118 | POST | `/national/submissions` | Lập gói quốc gia |
| API-16-119 | GET | `/national/submissions` | Danh sách gói quốc gia |
| API-16-120 | GET | `/national/submissions/{submissionId}` | Chi tiết gói quốc gia |
| API-16-121 | POST | `/national/submissions/{submissionId}:send` | Gửi gói quốc gia |
| API-16-122 | POST | `/national/submissions/{submissionId}:retry` | Gửi lại gói quốc gia |
| API-16-123 | GET | `/national/submissions/{submissionId}/logs` | Nhật ký nộp của gói |
| API-16-124 | POST | `/internal/national/receipts` | Nhận biên nhận từ PH-14 |
| API-16-125 | POST | `/national/reconciliations` | Đối soát sổ kiến trúc, gói đã nộp, chỉ tiêu |
| API-16-126 | GET | `/national/reconciliations/{reconId}` | Kết quả đối soát quốc gia |
| API-16-127 | GET | `/settings` | Đọc tham số 16.* |
| API-16-128 | PATCH | `/settings` | Sửa tham số 16.* |
| API-16-129 | GET | `/audit-events` | Nhật ký kiểm toán PH-16 |
| API-16-130 | GET | `/retention/status` | Tình trạng lưu giữ, dọn dữ liệu |

</details>

### PH-17 · Trợ lý AI

<details><summary>openapi-assist.yaml · 194 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-17-001 | GET | `/status` | Trạng thái trợ lý cho người gọi: bật hay tắt, năng lực khả dụng, điều khoản cần xác nhận, lượt còn lại |
| API-17-002 | GET | `/policy` | Chính sách hiện hành của tenant |
| API-17-003 | POST | `/policy/changes` | Đề nghị đổi chính sách cần bốn mắt (`ENABLE`, `EXTERNAL_ON`, `RESUME`, `SENSITIVE_PARAM`) |
| API-17-004 | GET | `/policy/changes` | Danh sách đề nghị đổi chính sách |
| API-17-005 | GET | `/policy/changes/{changeId}` | Chi tiết đề nghị |
| API-17-006 | POST | `/policy/changes/{changeId}:approve` | Duyệt đề nghị (người thứ hai) |
| API-17-007 | POST | `/policy/changes/{changeId}:reject` | Từ chối đề nghị, kèm lý do |
| API-17-008 | POST | `/policy:disable` | Tắt trợ lý cho tenant |
| API-17-009 | PUT | `/policy/capabilities` | Đặt năng lực bật và nhóm vai trò được dùng |
| API-17-010 | GET | `/policy/provider-grants` | Liệt kê nhà cung cấp ngoài trong danh sách trắng của tenant |
| API-17-011 | POST | `/policy/provider-grants` | Thêm nhà cung cấp vào danh sách trắng (cần đề nghị `EXTERNAL_ON` đã duyệt) |
| API-17-012 | DELETE | `/policy/provider-grants/{grantId}` | Gỡ nhà cung cấp khỏi danh sách trắng |
| API-17-013 | GET | `/policy/quotas` | Xem hạn mức và giới hạn độ dài |
| API-17-014 | PUT | `/policy/quotas` | Đặt hạn mức lượt, token, độ dài |
| API-17-015 | GET | `/usage/me` | Lượt và hạn mức còn lại của tôi hôm nay |
| API-17-016 | GET | `/notices/current` | Điều khoản dùng AI hiện hành và trạng thái xác nhận của tôi |
| API-17-017 | POST | `/notices/current:accept` | Xác nhận điều khoản |
| API-17-018 | GET | `/notices` | Liệt kê các phiên bản điều khoản |
| API-17-019 | POST | `/notices` | Soạn và công bố phiên bản điều khoản mới |
| API-17-020 | POST | `/kill-switch:activate` | Tắt khẩn cấp trợ lý của tenant |
| API-17-021 | GET | `/kill-switch` | Trạng thái tắt khẩn của tenant và nền tảng |
| API-17-022 | POST | `/platform/kill-switch:activate` | PA tắt khẩn toàn nền tảng hoặc một nhóm tenant |
| API-17-023 | POST | `/platform/kill-switch:release` | PA đề nghị gỡ tắt khẩn nền tảng |
| API-17-024 | POST | `/platform/kill-switch:approve-release` | PA thứ hai duyệt gỡ |
| API-17-025 | GET | `/platform/kill-switch` | Trạng thái tắt khẩn nền tảng |
| API-17-026 | GET | `/model-providers` | Liệt kê nhà cung cấp mô hình |
| API-17-027 | POST | `/model-providers` | Khai báo nhà cung cấp (nội bộ hoặc ngoài) |
| API-17-028 | GET | `/model-providers/{providerId}` | Chi tiết nhà cung cấp |
| API-17-029 | PATCH | `/model-providers/{providerId}` | Sửa điểm cuối, vùng lưu dữ liệu, `secret_ref` |
| API-17-030 | POST | `/model-providers/{providerId}:test-connection` | Kiểm tra kết nối tới nhà cung cấp |
| API-17-031 | POST | `/model-providers/{providerId}:suspend` | Đình chỉ nhà cung cấp |
| API-17-032 | POST | `/model-providers/{providerId}/commitments` | Đăng ký cam kết lưu trong nước, không huấn luyện (kèm tệp) |
| API-17-033 | GET | `/models` | Liệt kê mô hình |
| API-17-034 | POST | `/models` | Khai báo mô hình |
| API-17-035 | GET | `/models/{modelId}` | Chi tiết mô hình và các phiên bản |
| API-17-036 | PATCH | `/models/{modelId}` | Sửa mô tả, năng lực |
| API-17-037 | POST | `/models/{modelId}/versions` | Thêm phiên bản mô hình ở trạng thái `DRAFT` |
| API-17-038 | GET | `/model-versions/{versionId}` | Chi tiết phiên bản, kết quả đánh giá, cổng phát hành |
| API-17-039 | PATCH | `/model-versions/{versionId}` | Sửa giới hạn ngữ cảnh, đơn giá, tham số sinh |
| API-17-040 | POST | `/model-versions/{versionId}:submit-eval` | Chuyển sang `EVALUATING` và chạy bộ đánh giá, bộ ca đỏ |
| API-17-041 | POST | `/model-versions/{versionId}:approve` | Duyệt bốn mắt, chuyển `APPROVED` |
| API-17-042 | POST | `/model-versions/{versionId}:reject` | Từ chối, về `DRAFT`, kèm lý do |
| API-17-043 | POST | `/model-versions/{versionId}:retire` | Ngừng phiên bản (`RETIRED`) |
| API-17-044 | GET | `/tenant-models` | Mô hình tenant đã bật và mô hình mặc định |
| API-17-045 | PUT | `/tenant-models/defaults` | Chọn mô hình mặc định và dự phòng theo loại |
| API-17-046 | POST | `/tenant-models/{versionId}:enable` | Bật phiên bản đã duyệt cho tenant |
| API-17-047 | POST | `/tenant-models/{versionId}:disable` | Tắt phiên bản cho tenant |
| API-17-048 | GET | `/routes` | Liệt kê tuyến mô hình và trạng thái đồng bộ |
| API-17-049 | POST | `/routes:sync` | Yêu cầu đồng bộ tuyến `ai-proxy` qua PH-03 |
| API-17-050 | GET | `/routes/sync-runs` | Lịch sử đồng bộ |
| API-17-051 | GET | `/routes/sync-runs/{runId}` | Chi tiết một lượt đồng bộ |
| API-17-052 | GET | `/gateway/limits` | Xem giới hạn tần suất của cổng mô hình |
| API-17-053 | PUT | `/gateway/limits` | Đặt giới hạn tần suất và ngưỡng cầu dao |
| API-17-054 | GET | `/gateway/breakers` | Trạng thái cầu dao theo mô hình |
| API-17-055 | POST | `/gateway/breakers/{breakerId}:reset` | Đóng cầu dao thủ công |
| API-17-056 | GET | `/invocations` | Tra vết lời gọi mô hình (không nội dung) |
| API-17-057 | GET | `/invocations/{invocationId}` | Chi tiết một lời gọi |
| API-17-058 | GET | `/invocations/stats` | Thống kê lời gọi theo mô hình, năng lực, kết quả |
| API-17-059 | GET | `/model-health` | Trạng thái sức khỏe các mô hình |
| API-17-060 | POST | `/model-health/{versionId}:probe` | Thăm dò ngay |
| API-17-061 | GET | `/model-health/{versionId}/history` | Lịch sử sức khỏe |
| API-17-062 | GET | `/knowledge/sources` | Liệt kê nguồn tri thức |
| API-17-063 | POST | `/knowledge/sources` | Khai báo nguồn tri thức |
| API-17-064 | GET | `/knowledge/sources/{sourceId}` | Chi tiết nguồn |
| API-17-065 | PATCH | `/knowledge/sources/{sourceId}` | Sửa phạm vi, lịch lập chỉ mục |
| API-17-066 | POST | `/knowledge/sources/{sourceId}:pause` | Tạm dừng nguồn |
| API-17-067 | POST | `/knowledge/sources/{sourceId}:resume` | Tiếp tục nguồn |
| API-17-068 | POST | `/knowledge/sources/{sourceId}:retire` | Ngừng nguồn và xóa đoạn liên quan |
| API-17-069 | POST | `/knowledge/sources/{sourceId}:reindex` | Lập lại chỉ mục một nguồn |
| API-17-070 | POST | `/knowledge/sources/{sourceId}:check-class` | Kiểm tra trước mức phân loại của đối tượng trong nguồn |
| API-17-071 | GET | `/knowledge/classification-skips` | Danh sách đối tượng bị bỏ qua do mức phân loại |
| API-17-072 | GET | `/knowledge/index-jobs` | Liệt kê lượt lập chỉ mục |
| API-17-073 | GET | `/knowledge/index-jobs/{jobId}` | Chi tiết lượt lập chỉ mục |
| API-17-074 | POST | `/knowledge/index-jobs:full-reindex` | Lập lại toàn bộ chỉ mục của tenant |
| API-17-075 | POST | `/knowledge/index-jobs/{jobId}:cancel` | Hủy lượt đang chạy |
| API-17-076 | GET | `/knowledge/documents` | Liệt kê tài liệu và số đoạn |
| API-17-077 | GET | `/knowledge/documents/{documentId}` | Chi tiết tài liệu, các đoạn (không hiện vector) |
| API-17-078 | POST | `/knowledge/documents/{documentId}:reindex` | Lập lại chỉ mục một tài liệu |
| API-17-079 | DELETE | `/knowledge/documents/{documentId}` | Xóa tài liệu khỏi chỉ mục |
| API-17-080 | GET | `/knowledge/deletions` | Nhật ký xóa lan truyền |
| API-17-081 | POST | `/knowledge/uploads` | Tạo tài liệu tải lên (tệp và mức dữ liệu khai) |
| API-17-082 | GET | `/knowledge/uploads` | Liệt kê tài liệu tải lên |
| API-17-083 | GET | `/knowledge/uploads/{uploadId}` | Chi tiết tài liệu tải lên |
| API-17-084 | POST | `/knowledge/uploads/{uploadId}:submit` | Gửi duyệt |
| API-17-085 | POST | `/knowledge/uploads/{uploadId}:approve` | Duyệt (người thứ hai) và lập chỉ mục |
| API-17-086 | POST | `/knowledge/uploads/{uploadId}:reject` | Từ chối, kèm lý do |
| API-17-087 | POST | `/knowledge/uploads/{uploadId}:retire` | Ngừng và xóa khỏi chỉ mục |
| API-17-088 | GET | `/knowledge/status` | Tổng hợp số đoạn, độ tươi, lỗi của chỉ mục |
| API-17-089 | GET | `/knowledge/sources/{sourceId}/health` | Sức khỏe chỉ mục của một nguồn |
| API-17-090 | POST | `/conversations` | Mở hội thoại, kèm ngữ cảnh màn hình |
| API-17-091 | GET | `/conversations` | Lịch sử hội thoại của tôi |
| API-17-092 | GET | `/conversations/{conversationId}` | Chi tiết hội thoại của tôi |
| API-17-093 | DELETE | `/conversations/{conversationId}` | Xóa một hội thoại khỏi lịch sử của tôi |
| API-17-094 | DELETE | `/conversations` | Xóa toàn bộ lịch sử của tôi |
| API-17-095 | POST | `/conversations/{conversationId}/messages` | Gửi câu hỏi, nhận câu trả lời đầy đủ |
| API-17-096 | POST | `/conversations/{conversationId}/messages:stream` | Gửi câu hỏi, nhận câu trả lời phát trực tuyến (SSE `text/event-stream`) |
| API-17-097 | POST | `/conversations/{conversationId}/messages/{messageId}:cancel` | Hủy câu trả lời đang phát |
| API-17-098 | GET | `/conversations/{conversationId}/messages` | Các tin nhắn của hội thoại |
| API-17-099 | POST | `/search` | Tìm dịch vụ (truy hồi lai, kết quả có trích dẫn, không sinh văn bản) |
| API-17-100 | GET | `/suggested-questions` | Gợi ý câu hỏi theo màn và vai trò |
| API-17-101 | POST | `/suggested-questions` | Thêm câu hỏi mẫu |
| API-17-102 | PUT | `/suggested-questions/{questionId}` | Sửa, ngừng câu hỏi mẫu |
| API-17-103 | POST | `/screen-contexts:resolve` | Kiểm tra ngữ cảnh màn hình, trả năng lực và nút hiển thị |
| API-17-104 | POST | `/mapping-suggestions` | Gợi ý ánh xạ trường nguồn sang đích (biểu thức JQ đề xuất) |
| API-17-105 | POST | `/mapping-suggestions:validate-expression` | Kiểm cú pháp và chạy thử biểu thức JQ trên mẫu tổng hợp |
| API-17-106 | POST | `/code-mapping-suggestions` | Gợi ý ánh xạ mã cục bộ sang danh mục chuẩn |
| API-17-107 | GET | `/suggestions` | Gợi ý của tôi và trạng thái |
| API-17-108 | GET | `/suggestions/{suggestionId}` | Chi tiết gợi ý, điểm tin cậy, lý do |
| API-17-109 | GET | `/suggestions/{suggestionId}/preview` | Xem trước thay đổi sẽ ghi vào bản nháp |
| API-17-110 | POST | `/suggestions/{suggestionId}:apply` | Áp dụng vào bản nháp bằng quyền người dùng |
| API-17-111 | POST | `/suggestions/{suggestionId}:record-edit` | Ghi nhận người dùng sửa gợi ý rồi áp dụng |
| API-17-112 | POST | `/suggestions/{suggestionId}:reject` | Từ chối gợi ý |
| API-17-113 | POST | `/explanations/error-codes` | Giải thích mã lỗi đang hiển thị |
| API-17-114 | POST | `/explanations/traces` | Giải thích lỗi theo `trace_id` |
| API-17-115 | POST | `/explanations/dlq-messages` | Giải thích bản tin DLQ |
| API-17-116 | GET | `/explanations/{explanationId}` | Lấy lại một lần giải thích |
| API-17-117 | POST | `/remediation-checklists` | Sinh danh sách kiểm khắc phục |
| API-17-118 | POST | `/incident-summaries` | Tóm tắt sự cố cho báo cáo |
| API-17-119 | POST | `/redaction:preview` | Xem trước nội dung log sau khi che |
| API-17-120 | GET | `/tools` | Danh mục công cụ và trạng thái bật |
| API-17-121 | GET | `/tools/{toolCode}` | Chi tiết công cụ (API đích, scope, giới hạn) |
| API-17-122 | PUT | `/tools/{toolCode}/enablement` | Bật hoặc tắt công cụ cho tenant |
| API-17-123 | GET | `/tools/calls` | Nhật ký gọi công cụ (đã che) |
| API-17-124 | PUT | `/tools/limits` | Đặt giới hạn lần gọi, thời gian, độ sâu |
| API-17-125 | GET | `/guardrails` | Liệt kê quy tắc lọc vào, ra |
| API-17-126 | POST | `/guardrails` | Thêm quy tắc lọc |
| API-17-127 | PATCH | `/guardrails/{ruleId}` | Sửa, ngừng quy tắc lọc |
| API-17-128 | POST | `/guardrails/{ruleId}:test` | Thử quy tắc trên mẫu |
| API-17-129 | GET | `/guardrails/link-allowlist` | Danh sách trắng liên kết |
| API-17-130 | PUT | `/guardrails/link-allowlist` | Đặt danh sách trắng liên kết |
| API-17-131 | GET | `/prompt-templates` | Liệt kê mẫu chỉ dẫn hệ thống |
| API-17-132 | POST | `/prompt-templates` | Tạo mẫu |
| API-17-133 | GET | `/prompt-templates/{templateId}` | Chi tiết mẫu và các phiên bản |
| API-17-134 | POST | `/prompt-templates/{templateId}/versions` | Soạn phiên bản mới |
| API-17-135 | POST | `/prompt-versions/{versionId}:submit` | Gửi duyệt sau khi đánh giá đạt |
| API-17-136 | POST | `/prompt-versions/{versionId}:approve` | Duyệt bốn mắt, kích hoạt |
| API-17-137 | POST | `/prompt-versions/{versionId}:reject` | Từ chối, kèm lý do |
| API-17-138 | POST | `/prompt-versions/{versionId}:retire` | Ngừng phiên bản |
| API-17-139 | GET | `/eval-sets` | Liệt kê bộ đánh giá |
| API-17-140 | POST | `/eval-sets` | Tạo bộ đánh giá |
| API-17-141 | GET | `/eval-sets/{setId}` | Chi tiết bộ và các ca |
| API-17-142 | POST | `/eval-sets/{setId}/cases` | Thêm ca đánh giá |
| API-17-143 | PATCH | `/eval-cases/{caseId}` | Sửa ca đánh giá |
| API-17-144 | DELETE | `/eval-cases/{caseId}` | Ngừng ca đánh giá |
| API-17-145 | POST | `/eval-runs` | Chạy bộ đánh giá cho một đối tượng |
| API-17-146 | GET | `/eval-runs` | Liệt kê lượt đánh giá |
| API-17-147 | GET | `/eval-runs/{runId}` | Chi tiết lượt đánh giá |
| API-17-148 | GET | `/eval-runs/{runId}/results` | Kết quả từng ca |
| API-17-149 | GET | `/redteam-cases` | Liệt kê ca đỏ |
| API-17-150 | POST | `/redteam-cases` | Thêm ca đỏ |
| API-17-151 | PATCH | `/redteam-cases/{caseId}` | Sửa, ngừng ca đỏ |
| API-17-152 | POST | `/redteam-runs` | Chạy bộ ca đỏ |
| API-17-153 | GET | `/redteam-runs/{runId}` | Kết quả lượt chạy ca đỏ |
| API-17-154 | GET | `/release-gates/{subjectType}/{subjectId}` | Trạng thái cổng phát hành của mô hình hoặc prompt |
| API-17-155 | POST | `/feedback` | Gửi phản hồi cho một câu trả lời |
| API-17-156 | GET | `/feedback` | Hàng xử lý phản hồi |
| API-17-157 | GET | `/feedback/{feedbackId}` | Chi tiết phản hồi |
| API-17-158 | POST | `/feedback/{feedbackId}:triage` | Phân loại, giao xử lý |
| API-17-159 | POST | `/feedback/{feedbackId}:resolve` | Đóng phản hồi kèm kết luận |
| API-17-160 | POST | `/feedback/{feedbackId}:promote-to-redteam` | Đưa phản hồi thành ca đỏ ứng viên |
| API-17-161 | GET | `/quality/metrics` | Chỉ số chất lượng theo thời gian |
| API-17-162 | GET | `/quality/alerts` | Cảnh báo suy giảm |
| API-17-163 | PUT | `/quality/thresholds` | Đặt ngưỡng cảnh báo |
| API-17-164 | GET | `/ai-system-records` | Sổ đăng ký hệ thống AI của tenant |
| API-17-165 | POST | `/ai-system-records` | Lập hồ sơ hệ thống AI |
| API-17-166 | PATCH | `/ai-system-records/{recordId}` | Cập nhật hồ sơ |
| API-17-167 | POST | `/ai-system-records/{recordId}:review` | Ghi nhận rà soát định kỳ |
| API-17-168 | GET | `/logs/conversations` | Tìm hội thoại trong nhật ký (siêu dữ liệu, chưa xem nội dung) |
| API-17-169 | POST | `/logs/access-grants` | Khai báo lý do để xem nhật ký, cấp phiếu 60 phút |
| API-17-170 | GET | `/logs/access-grants` | Phiếu truy cập đã cấp |
| API-17-171 | GET | `/logs/conversations/{conversationId}` | Xem nội dung đã che của một hội thoại (cần phiếu) |
| API-17-172 | GET | `/logs/retention` | Hạn lưu và kết quả xóa gần nhất |
| API-17-173 | POST | `/compliance-exports` | Yêu cầu gói bằng chứng tuân thủ |
| API-17-174 | GET | `/compliance-exports` | Liệt kê gói đã tạo |
| API-17-175 | GET | `/compliance-exports/{exportId}` | Trạng thái gói |
| API-17-176 | GET | `/compliance-exports/{exportId}/download` | Tải gói đã ký |
| API-17-177 | GET | `/reports/usage` | Báo cáo sử dụng theo lượt, token, chi phí ước tính |
| API-17-178 | GET | `/reports/usage/export` | Xuất báo cáo sử dụng |
| API-17-179 | GET | `/reports/usage:feed` | Số liệu sử dụng cho PH-16 |
| API-17-180 | GET | `/settings` | Danh sách tham số `17.*` và giá trị hiệu lực |
| API-17-181 | GET | `/settings/schema` | Khóa, miền, mặc định, trần, sàn |
| API-17-182 | PUT | `/settings/{key}` | Đặt giá trị tham số |
| API-17-183 | POST | `/settings/{key}:reset` | Đưa tham số về mặc định |
| API-17-184 | GET | `/eval-datasets` | Tập ẩn danh PH-09 đã gắn cho đánh giá |
| API-17-185 | POST | `/eval-datasets` | Gắn tập ẩn danh đã phát hành vào bộ đánh giá |
| API-17-186 | DELETE | `/eval-datasets/{linkId}` | Gỡ tập khỏi bộ đánh giá và xóa kết quả liên quan |
| API-17-187 | POST | `/assist/v1/inference/classify` | Phân loại văn bản cho bước luồng PH-04 |
| API-17-188 | POST | `/assist/v1/inference/extract` | Trích thông tin có cấu trúc từ văn bản cho bước luồng PH-04 |
| API-17-189 | GET | `/assist/v1/inference/tasks` | Danh sách nhiệm vụ hỗ trợ và phiên bản lược đồ |
| API-17-190 | POST | `/assist/v1/process-suggestions` | Gợi ý cho bước quy trình PH-11 |
| API-17-191 | POST | `/assist/v1/process-suggestions/{suggestionId}:record-decision` | PH-11 báo quyết định cuối của người |
| API-17-192 | GET | `/assist/v1/config/effective` | Cấu hình hiệu lực của tenant (bật, năng lực, mô hình) cho DU gọi |
| API-17-193 | GET | `/assist/v1/health/ready` | Kiểm tra sẵn sàng của data plane |
| API-17-194 | PUT | `/feedback/{feedbackId}` | Sửa phản hồi của chính mình trong 10 phút (chốt 27/11/2026) |

</details>

### PH-18 · Vận hành và xử lý lỗi

<details><summary>openapi-ops.yaml · 188 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-18-001 | GET | `/api/ops/v1/param-namespaces` | Danh sách không gian tên tham số đã đăng ký, PH chủ sở hữu, số khóa, nhóm hiển thị |
| API-18-002 | GET | `/api/ops/v1/param-definitions` | Lược đồ khóa theo `ns`, `nhom`, cờ ★, mức `PLATFORM`/`TENANT`; dùng dựng màn tham số chung |
| API-18-003 | GET | `/api/ops/v1/param-definitions/{key}` | Lược đồ một khóa: kiểu, mặc định, miền, trần, `approvalOwner`, mô tả |
| API-18-004 | GET | `/api/ops/v1/params` | Giá trị hiệu lực của tenant theo `ns`, `nhom`, kèm nguồn giá trị (mặc định, tenant, trần) |
| API-18-005 | GET | `/api/ops/v1/params/{key}` | Giá trị hiệu lực của một khóa kèm `ETag` và phiên bản |
| API-18-006 | PUT | `/api/ops/v1/params/{key}` | Ghi giá trị theo tenant có `If-Match`, lý do; khóa ★ tạo đề nghị chờ duyệt |
| API-18-007 | POST | `/api/ops/v1/params:validate` | Kiểm kiểu, miền, trần của một hoặc nhiều giá trị mà không ghi |
| API-18-008 | GET | `/api/ops/v1/param-change-requests` | Danh sách đề nghị đổi tham số ★ theo trạng thái |
| API-18-009 | GET | `/api/ops/v1/param-change-requests/{requestId}` | Chi tiết đề nghị: giá trị trước, sau, lý do, người đề nghị |
| API-18-010 | POST | `/api/ops/v1/param-change-requests/{requestId}:approve` | Duyệt đề nghị (người thứ hai), giá trị thành `ACTIVE` |
| API-18-011 | POST | `/api/ops/v1/param-change-requests/{requestId}:reject` | Từ chối đề nghị kèm lý do |
| API-18-012 | POST | `/api/ops/v1/param-change-requests/{requestId}:withdraw` | Người đề nghị rút đề nghị chưa duyệt |
| API-18-013 | GET | `/api/ops/v1/params/{key}/versions` | Lịch sử phiên bản giá trị của khóa theo tenant |
| API-18-014 | GET | `/api/ops/v1/params/{key}/versions:compare` | So sánh hai phiên bản (`from`, `to`) hoặc so với mặc định |
| API-18-015 | POST | `/api/ops/v1/params/{key}/versions/{versionNo}:restore` | Khôi phục giá trị của phiên bản cũ thành phiên bản mới |
| API-18-016 | GET | `/api/ops/v1/param-changes` | Nhật ký đổi tham số của tenant theo thời gian, không gian tên, người đổi |
| API-18-017 | POST | `/api/ops/v1/param-bundles:export` | Xuất gói tham số của tenant theo không gian tên, có chữ ký và tổng kiểm tra |
| API-18-018 | POST | `/api/ops/v1/param-bundles:import` | Nạp gói và chạy so khớp với lược đồ đích (`dryRun` mặc định `true`) |
| API-18-019 | POST | `/api/ops/v1/param-bundles/{bundleId}:apply` | Áp gói đã so khớp; khóa ★ trong gói tạo đề nghị chờ duyệt |
| API-18-020 | GET | `/api/ops/v1/feature-flags` | Danh sách cờ tính năng `ff.*`, chủ sở hữu, ngày gỡ, giá trị theo tenant |
| API-18-021 | POST | `/api/ops/v1/feature-flags` | Khai báo cờ tính năng mới có chủ sở hữu, ngày gỡ dự kiến |
| API-18-022 | PATCH | `/api/ops/v1/feature-flags/{flagKey}` | Bật, tắt cờ cho tenant hoặc đổi ngày gỡ (`If-Match`) |
| API-18-023 | POST | `/api/ops/v1/feature-flags/{flagKey}:retire` | Gỡ cờ sau khi mã đã bỏ nhánh cờ |
| API-18-024 | GET | `/api/ops/v1/egress-allowlist` | Danh sách đích egress cho phép của tenant theo mục đích |
| API-18-025 | POST | `/api/ops/v1/egress-allowlist` | Thêm đích egress (FQDN, cổng, mục đích, hạn dùng) |
| API-18-026 | DELETE | `/api/ops/v1/egress-allowlist/{entryId}` | Gỡ đích egress kèm lý do |
| API-18-027 | PUT | `/ops/internal/v1/param-namespaces/{ns}/schema` | PH chủ đăng ký hoặc cập nhật lược đồ khóa của không gian tên khi khởi động |
| API-18-028 | POST | `/ops/internal/v1/params:batch-get` | Đọc lô giá trị hiệu lực của nhiều khóa, cờ, egress cho một tenant; hỗ trợ `If-None-Match` |
| API-18-029 | GET | `/ops/internal/v1/params/{tenant}/{ns}` | Ảnh chụp toàn bộ không gian tên của tenant kèm `ETag` để làm bộ đệm |
| API-18-030 | POST | `/ops/internal/v1/tenants/{tenant}/params:seed-defaults` | PH-20 ghi mặc định khi khởi tạo tenant, chỉ thêm khóa chưa có |
| API-18-031 | GET | `/api/ops/v1/dlq-sources` | Danh sách nguồn DLQ đã đăng ký, kiểu cổng phát lại, trạng thái |
| API-18-032 | POST | `/api/ops/v1/dlq-sources` | Khai báo nguồn DLQ thủ công (nguồn không tự đăng ký) |
| API-18-033 | PATCH | `/api/ops/v1/dlq-sources/{sourceCode}` | Sửa cổng phát lại, tạm ngừng hoặc bật lại nguồn (`If-Match`) |
| API-18-034 | POST | `/ops/internal/v1/dlq-sources:register` | Nguồn tự đăng ký hoặc cập nhật cổng phát lại khi khởi động |
| API-18-035 | POST | `/ops/internal/v1/dlq/messages` | PH khác ghi một mục DLQ kèm ngữ cảnh chuẩn (PH-01, PH-06, PH-08, PH-19) |
| API-18-036 | POST | `/ops/internal/v1/dlq/messages:batch` | Ghi lô tới 500 mục DLQ, kết quả theo từng mục |
| API-18-037 | GET | `/api/ops/v1/dlq/reconciliation` | Kết quả đối soát chỉ mục và Kafka gần nhất theo phân vùng |
| API-18-038 | POST | `/api/ops/v1/dlq/reconciliation:run` | Chạy đối soát ngay ngoài lịch |
| API-18-039 | GET | `/api/ops/v1/dlq/event-dead-letters` | Siêu dữ liệu DLQ tầng sự kiện của PH-10 hiển thị chung (gọi API-10-060) |
| API-18-040 | POST | `/api/ops/v1/dlq/event-dead-letters/{entryRef}:request-replay` | Đề nghị PH-10 phát lại mục DLQ tầng sự kiện (gọi API-10-064) |
| API-18-041 | GET | `/api/ops/v1/dlq/messages` | Danh sách mục DLQ: lọc, tìm, sắp xếp, phân trang, khối `facets` (siêu dữ liệu, thao tác cần `PERM-18-dlq`) |
| API-18-042 | GET | `/api/ops/v1/dlq/messages:export` | Xuất danh sách đang lọc ra CSV (chỉ siêu dữ liệu, tối đa 50.000 dòng) |
| API-18-043 | GET | `/api/ops/v1/dlq/groups` | Nhóm mục DLQ theo dấu hiệu lỗi, số mục, tuổi, nguồn |
| API-18-044 | POST | `/api/ops/v1/dlq/groups/{groupId}:assign` | Gán người xử lý, ưu tiên cho cả nhóm |
| API-18-045 | GET | `/api/ops/v1/dlq/messages/{dlqId}` | Chi tiết mục: ngữ cảnh, phân loại, lịch sử trạng thái, bản sửa, lượt phát lại (không payload) |
| API-18-046 | GET | `/api/ops/v1/dlq/messages/{dlqId}/diagnostics` | Ngữ cảnh chẩn đoán từ PH-13 (API-13-069), trả một phần khi PH-13 vắng |
| API-18-047 | POST | `/api/ops/v1/dlq/messages/{dlqId}/payload:reveal` | Mở xem payload có lý do, trả phiếu xem 15 phút và nội dung đã che trường mã hóa |
| API-18-048 | GET | `/api/ops/v1/dlq/messages/{dlqId}/payload/skeleton` | Khung cấu trúc payload không có giá trị (tên trường, kiểu) |
| API-18-049 | POST | `/api/ops/v1/dlq/messages/{dlqId}:triage` | Gán lớp lỗi, ưu tiên, ghi chú; `NEW` sang `TRIAGED` |
| API-18-050 | POST | `/api/ops/v1/dlq/messages/{dlqId}:assign` | Gán hoặc nhận người xử lý |
| API-18-051 | POST | `/api/ops/v1/dlq/messages:bulk-triage` | Phân loại, gán hàng loạt theo danh sách tới 1.000 mục |
| API-18-052 | GET | `/api/ops/v1/dlq/messages/{dlqId}/revisions` | Danh sách bản sửa payload và trạng thái duyệt |
| API-18-053 | POST | `/api/ops/v1/dlq/messages/{dlqId}/revisions` | Tạo bản sửa payload (nội dung mới, lý do), kiểm lược đồ |
| API-18-054 | GET | `/api/ops/v1/dlq/messages/{dlqId}/revisions/{revisionNo}/diff` | Khác biệt giữa bản gốc và bản sửa, trường nhạy cảm che |
| API-18-055 | POST | `/api/ops/v1/dlq/messages/{dlqId}/revisions/{revisionNo}:approve` | Duyệt bản sửa có dữ liệu Hạn chế (người thứ hai) |
| API-18-056 | POST | `/api/ops/v1/dlq/messages/{dlqId}/revisions/{revisionNo}:reject` | Từ chối bản sửa kèm lý do |
| API-18-057 | GET | `/api/ops/v1/error-guides` | Sổ tay xử lý theo mã lỗi: tìm theo mã, PH, lớp lỗi |
| API-18-058 | GET | `/api/ops/v1/error-guides/{errCode}` | Hướng dẫn của một mã lỗi: nguyên nhân, bước xử lý, có phát lại được không |
| API-18-059 | PUT | `/api/ops/v1/error-guides/{errCode}` | Soạn, sửa hướng dẫn của một mã (`If-Match`), phát EVT-18-11 |
| API-18-060 | GET | `/ops/internal/v1/dlq/messages` | PH-17, PH-13 đọc danh sách siêu dữ liệu DLQ bằng token đổi từ người dùng |
| API-18-061 | GET | `/ops/internal/v1/dlq/messages/{dlqId}` | PH-17 đọc siêu dữ liệu một mục; payload chỉ khi người dùng có `PERM-18-dlq-payload` |
| API-18-062 | GET | `/ops/internal/v1/error-guides:feed` | Nguồn tri thức sổ tay ERR cho PH-17 lập chỉ mục, theo `updatedSince` |
| API-18-063 | GET | `/api/ops/v1/dlq/messages/{dlqId}/audit` | Nhật ký thao tác trên một mục DLQ |
| API-18-064 | POST | `/api/ops/v1/dlq/messages/{dlqId}:replay` | Phát lại một mục (bản gốc hoặc bản sửa đã duyệt) |
| API-18-065 | POST | `/api/ops/v1/replay-jobs` | Tạo lượt phát lại loạt theo bộ lọc hoặc danh sách (`DRAFT`) |
| API-18-066 | GET | `/api/ops/v1/replay-jobs` | Danh sách lượt phát lại, tiến độ, trạng thái |
| API-18-067 | GET | `/api/ops/v1/replay-jobs/{jobId}` | Chi tiết lượt: tổng, thành công, thất bại, tốc độ, người duyệt |
| API-18-068 | GET | `/api/ops/v1/replay-jobs/{jobId}/items` | Kết quả từng mục trong lượt |
| API-18-069 | POST | `/api/ops/v1/replay-jobs/{jobId}:submit` | Gửi lượt; dưới ngưỡng chạy ngay, trên ngưỡng chuyển chờ duyệt |
| API-18-070 | POST | `/api/ops/v1/replay-jobs/{jobId}:approve` | Duyệt lượt loạt lớn (người thứ hai) |
| API-18-071 | POST | `/api/ops/v1/replay-jobs/{jobId}:reject` | Từ chối lượt kèm lý do |
| API-18-072 | POST | `/api/ops/v1/replay-jobs/{jobId}:pause` | Tạm dừng lượt đang chạy |
| API-18-073 | POST | `/api/ops/v1/replay-jobs/{jobId}:resume` | Tiếp tục lượt đã tạm dừng |
| API-18-074 | POST | `/api/ops/v1/replay-jobs/{jobId}:cancel` | Hủy lượt, mục chưa chạy trở về `TRIAGED` |
| API-18-075 | PATCH | `/api/ops/v1/replay-jobs/{jobId}` | Đổi tốc độ phát lại của lượt (`If-Match`) |
| API-18-076 | POST | `/ops/internal/v1/replay-results` | Nguồn báo kết quả phát lại theo khóa lũy đẳng `dlqId:revision` |
| API-18-077 | POST | `/api/ops/v1/dlq/messages/{dlqId}:discard` | Bỏ qua một mục kèm lý do ≥ 10 ký tự |
| API-18-078 | POST | `/api/ops/v1/dlq/messages:bulk-discard` | Bỏ qua hàng loạt tới 1.000 mục kèm một lý do chung |
| API-18-079 | POST | `/api/ops/v1/dlq/messages/{dlqId}:reopen` | Mở lại mục đã bỏ qua trong hạn lưu giữ |
| API-18-080 | GET | `/api/ops/v1/dlq/retention` | Số mục sắp hết hạn, lần dọn gần nhất, dung lượng Garage của DLQ |
| API-18-081 | GET | `/api/ops/v1/dlq/stats` | Thống kê DLQ theo nguồn, luồng, lớp lỗi, trạng thái, tuổi, xu hướng theo `khoang` |
| API-18-082 | GET | `/api/ops/v1/notification-templates` | Danh sách mẫu thông báo theo kênh, PH, trạng thái |
| API-18-083 | POST | `/api/ops/v1/notification-templates` | Tạo mẫu mới (mã, kênh, PH chủ, biến khai báo) |
| API-18-084 | GET | `/api/ops/v1/notification-templates/{templateCode}` | Chi tiết mẫu và các phiên bản |
| API-18-085 | POST | `/api/ops/v1/notification-templates/{templateCode}/versions` | Tạo phiên bản nháp nội dung mẫu |
| API-18-086 | POST | `/api/ops/v1/notification-templates/{templateCode}/versions/{versionNo}:preview` | Dựng thử với dữ liệu mẫu, chạy kiểm trường cấm |
| API-18-087 | POST | `/api/ops/v1/notification-templates/{templateCode}/versions/{versionNo}:submit` | Gửi duyệt phiên bản (`DRAFT` sang `IN_REVIEW`) |
| API-18-088 | POST | `/api/ops/v1/notification-templates/{templateCode}/versions/{versionNo}:approve` | Duyệt phiên bản thành `ACTIVE` (người thứ hai) |
| API-18-089 | POST | `/api/ops/v1/notification-templates/{templateCode}/versions/{versionNo}:reject` | Trả phiên bản về `DRAFT` kèm lý do |
| API-18-090 | POST | `/api/ops/v1/notification-templates/{templateCode}:retire` | Ngừng mẫu (`RETIRED`) |
| API-18-091 | POST | `/ops/internal/v1/notifications` | Gửi thông báo bất đồng bộ (outbox), lũy đẳng theo `Idempotency-Key` |
| API-18-092 | POST | `/ops/internal/v1/notifications:send-sync` | Gửi thư mang liên kết ở chế độ đồng bộ, chờ máy chủ thư nhận |
| API-18-093 | GET | `/ops/internal/v1/notifications/{messageId}` | Trạng thái một thông báo đã gửi cho bên gọi |
| API-18-094 | POST | `/ops/internal/v1/recipients:resolve` | Phân giải `recipientRef` thành danh sách người nhận (không trả địa chỉ cho bên gọi) |
| API-18-095 | GET | `/api/ops/v1/me/notification-preferences` | Tùy chọn nhận thông báo của người dùng theo loại, kênh, giờ yên lặng |
| API-18-096 | PUT | `/api/ops/v1/me/notification-preferences` | Lưu tùy chọn nhận thông báo (`If-Match`) |
| API-18-097 | GET | `/api/ops/v1/me/notifications` | Thông báo trong ứng dụng của người dùng, số chưa đọc |
| API-18-098 | POST | `/api/ops/v1/me/notifications/{notificationId}:read` | Đánh dấu đã đọc một hoặc tất cả thông báo |
| API-18-099 | GET | `/api/ops/v1/notification-rules` | Quy tắc sự kiện sang mẫu và người nhận |
| API-18-100 | POST | `/api/ops/v1/notification-rules` | Tạo quy tắc (sự kiện, điều kiện, mẫu, người nhận, mức) |
| API-18-101 | PATCH | `/api/ops/v1/notification-rules/{ruleId}` | Sửa, bật, tắt quy tắc (`If-Match`) |
| API-18-102 | GET | `/api/ops/v1/notification-deliveries` | Nhật ký gửi theo người nhận đã che, kênh, trạng thái, nguồn |
| API-18-103 | POST | `/api/ops/v1/notification-deliveries/{deliveryId}:resend` | Gửi lại một thông báo `FAILED` hoặc `BOUNCED` sau khi sửa đầu mối |
| API-18-104 | GET | `/api/ops/v1/suppressions` | Danh sách chặn do thư trả lại cứng hoặc người dùng hủy nhận |
| API-18-105 | DELETE | `/api/ops/v1/suppressions/{suppressionId}` | Gỡ địa chỉ khỏi danh sách chặn kèm lý do |
| API-18-106 | POST | `/ops/internal/v1/notifications/bounces` | Máy chủ thư hoặc SMS gateway báo thư trả lại, báo nhận |
| API-18-107 | POST | `/ops/internal/v1/task-types` | PH đăng ký loại việc (mã, tên, quyền xem, hạn mặc định, liên kết màn) |
| API-18-108 | GET | `/api/ops/v1/task-types` | Danh sách loại việc đã đăng ký theo PH |
| API-18-109 | PUT | `/ops/internal/v1/tasks/{sourceRef}` | Tạo hoặc cập nhật việc lũy đẳng theo `sourceRef` |
| API-18-110 | POST | `/ops/internal/v1/tasks/{sourceRef}:close` | Đóng việc (`DONE`, `CANCELLED`) lũy đẳng |
| API-18-111 | GET | `/api/ops/v1/me/tasks` | Việc của tôi: lọc theo loại, hạn, trạng thái; `?summary=true` cho thẻ trang chủ |
| API-18-112 | GET | `/api/ops/v1/me/tasks/{taskId}` | Chi tiết việc và liên kết sang màn của PH nguồn |
| API-18-113 | GET | `/api/ops/v1/calendars` | Lịch năm của tenant: ngày nghỉ cuối tuần, ngày lễ, ngày làm bù |
| API-18-114 | PUT | `/api/ops/v1/calendars/{year}` | Ghi lịch năm của tenant (`If-Match`) |
| API-18-115 | POST | `/api/ops/v1/calendars/{year}/holidays` | Thêm ngày lễ hoặc ngày làm bù |
| API-18-116 | GET | `/ops/internal/v1/calendar/{tenant}:working-days` | Số ngày làm việc, danh sách ngày làm việc trong khoảng |
| API-18-117 | POST | `/ops/internal/v1/calendar/{tenant}:add-working-days` | Tính hạn: mốc cộng n ngày làm việc |
| API-18-118 | GET | `/api/ops/v1/maintenance-windows` | Cửa sổ bảo trì và đóng băng theo môi trường, thời gian |
| API-18-119 | POST | `/api/ops/v1/maintenance-windows` | Tạo cửa sổ bảo trì hoặc đóng băng |
| API-18-120 | PATCH | `/api/ops/v1/maintenance-windows/{windowId}` | Sửa cửa sổ chưa bắt đầu (`If-Match`) |
| API-18-121 | POST | `/api/ops/v1/maintenance-windows/{windowId}:cancel` | Hủy cửa sổ kèm lý do |
| API-18-122 | GET | `/ops/internal/v1/freeze-status/{tenant}` | Trạng thái đóng băng, bảo trì hiện hành theo môi trường cho PH-02, PH-04 |
| API-18-123 | GET | `/api/ops/v1/incidents` | Danh sách sự cố vận hành theo mức, trạng thái, người xử lý |
| API-18-124 | POST | `/api/ops/v1/incidents` | Tạo sự cố thủ công |
| API-18-125 | GET | `/api/ops/v1/incidents/{incidentCode}` | Chi tiết sự cố, mốc thời gian, liên kết |
| API-18-126 | PATCH | `/api/ops/v1/incidents/{incidentCode}` | Đổi mức độ, người xử lý, tóm tắt (`If-Match`) |
| API-18-127 | POST | `/api/ops/v1/incidents/{incidentCode}:transition` | Chuyển trạng thái sự cố theo vòng đời |
| API-18-128 | POST | `/api/ops/v1/incidents/{incidentCode}/timeline` | Thêm mốc thời gian, ghi chú, hành động |
| API-18-129 | POST | `/api/ops/v1/incidents/{incidentCode}/links` | Liên kết mục DLQ, nhóm lỗi, cảnh báo, lượt phát lại, sao lưu |
| API-18-130 | POST | `/api/ops/v1/incidents/{incidentCode}:escalate-privacy` | Chuyển sự cố có DLCN sang PH-09 (`INCIDENT_PH18`) |
| API-18-131 | POST | `/api/ops/v1/incidents/{incidentCode}:close` | Đóng sự cố với nguyên nhân gốc, bài học, việc khắc phục |
| API-18-132 | POST | `/ops/internal/v1/incidents` | PH-13, PH-09 mở hoặc cập nhật sự cố theo `sourceRef` lũy đẳng |
| API-18-133 | GET | `/api/ops/v1/backup/objects` | Bảng đối tượng sao lưu, lần chạy gần nhất, độ tươi, kiểm tra khôi phục |
| API-18-134 | GET | `/api/ops/v1/backup/runs` | Lịch sử bản sao lưu theo đối tượng, kết quả, dung lượng |
| API-18-135 | POST | `/ops/internal/v1/backup/runs` | Tác vụ thu thập hoặc CronJob báo một bản sao lưu |
| API-18-136 | GET | `/api/ops/v1/backup/verifications` | Kết quả kiểm tra khôi phục tự động theo đối tượng |
| API-18-137 | POST | `/ops/internal/v1/backup/verifications` | CronJob kiểm tra khôi phục báo kết quả |
| API-18-138 | POST | `/api/ops/v1/tenant-restores` | Tạo yêu cầu khôi phục tenant (thời điểm đích, phạm vi) ở `DRAFT` |
| API-18-139 | GET | `/api/ops/v1/tenant-restores` | Danh sách yêu cầu khôi phục |
| API-18-140 | GET | `/api/ops/v1/tenant-restores/{requestId}` | Chi tiết yêu cầu, ước tính, bước đang chạy |
| API-18-141 | POST | `/api/ops/v1/tenant-restores/{requestId}:submit` | Gửi duyệt yêu cầu |
| API-18-142 | POST | `/api/ops/v1/tenant-restores/{requestId}:approve` | PA duyệt, tạo Job `dh-tenant-restore` |
| API-18-143 | POST | `/api/ops/v1/tenant-restores/{requestId}:reject` | Từ chối kèm lý do |
| API-18-144 | POST | `/api/ops/v1/tenant-restores/{requestId}:cancel` | Hủy yêu cầu chưa chạy |
| API-18-145 | GET | `/api/ops/v1/tenant-restores/{requestId}/steps` | Tám bước, thời gian, số dòng thay thế theo bảng |
| API-18-146 | POST | `/api/ops/v1/tenant-restores/{requestId}:rollback` | Quay lui khi bước 5 đến 8 lỗi (từ bản trích trước khi thay) |
| API-18-147 | POST | `/api/ops/v1/tenant-exports` | Tạo lệnh xuất dữ liệu tenant (bàn giao, chuyển ô) |
| API-18-148 | GET | `/api/ops/v1/tenant-exports/{exportId}` | Chi tiết lệnh xuất, kích thước, tổng kiểm tra |
| API-18-149 | POST | `/api/ops/v1/tenant-exports/{exportId}:download-link` | Cấp liên kết tải có hạn 24 giờ, ghi kiểm toán |
| API-18-150 | POST | `/api/ops/v1/merge-transfers` | PH-20 yêu cầu chuyển dữ liệu một phân hệ khi sáp nhập tenant (`mergePlanId`, `module`, `dryRun`) |
| API-18-151 | GET | `/api/ops/v1/merge-transfers` | Danh sách chuyển sáp nhập theo `mergePlanId` |
| API-18-152 | GET | `/api/ops/v1/merge-transfers/{transferId}` | Tiến độ, số bản ghi, lỗi của một chuyển |
| API-18-153 | POST | `/api/ops/v1/merge-transfers/{transferId}:cancel` | PH-20 hủy chuyển chưa xong |
| API-18-154 | GET | `/api/ops/v1/dr-drills` | Danh sách diễn tập DR, PITR toàn cụm đã ghi nhận |
| API-18-155 | POST | `/api/ops/v1/dr-drills` | Ghi nhận diễn tập: loại, thời điểm, RTO, RPO đo được, biên bản |
| API-18-156 | GET | `/api/ops/v1/legacy-sources` | Danh sách nguồn hệ cũ và trạng thái kết nối |
| API-18-157 | POST | `/api/ops/v1/legacy-sources` | Khai báo nguồn hệ cũ (JDBC chỉ đọc, tham chiếu OpenBao) |
| API-18-158 | POST | `/api/ops/v1/legacy-sources/{sourceCode}:test-connection` | Thử kết nối, kiểm quyền chỉ đọc, đếm bảng |
| API-18-159 | GET | `/api/ops/v1/migration-plans` | Danh sách kế hoạch di trú |
| API-18-160 | POST | `/api/ops/v1/migration-plans` | Tạo kế hoạch di trú cho nguồn |
| API-18-161 | GET | `/api/ops/v1/migration-plans/{planCode}` | Chi tiết kế hoạch, thứ tự đối tượng, lần chạy |
| API-18-162 | PUT | `/api/ops/v1/migration-plans/{planCode}/items` | Ghi danh sách loại đối tượng, bộ chuyển, PH đích, thứ tự (`If-Match`) |
| API-18-163 | POST | `/api/ops/v1/migration-plans/{planCode}:mark-ready` | Kiểm thứ tự phụ thuộc, chuyển `READY` |
| API-18-164 | POST | `/api/ops/v1/migration-runs` | Tạo lần chạy `DRY_RUN` hoặc `REAL`, hoặc chạy lại bản ghi lỗi |
| API-18-165 | GET | `/api/ops/v1/migration-runs` | Danh sách lần chạy theo kế hoạch |
| API-18-166 | GET | `/api/ops/v1/migration-runs/{runId}` | Tiến độ, số bản ghi theo đối tượng, trạng thái |
| API-18-167 | POST | `/api/ops/v1/migration-runs/{runId}:approve` | Duyệt chạy thật (người thứ hai) |
| API-18-168 | POST | `/api/ops/v1/migration-runs/{runId}:reject` | Từ chối chạy thật kèm lý do |
| API-18-169 | POST | `/api/ops/v1/migration-runs/{runId}:cancel` | Hủy lần chạy, dừng sau lô hiện hành |
| API-18-170 | GET | `/api/ops/v1/migration-runs/{runId}/errors` | Danh sách bản ghi lỗi, lý do, xuất CSV |
| API-18-171 | GET | `/api/ops/v1/migration-runs/{runId}/reconciliation` | Báo cáo đối chiếu số lượng, tổng kiểm tra; tải PDF, CSV |
| API-18-172 | GET | `/api/ops/v1/credential-reissues` | Danh sách thông tin xác thực cần cấp lại theo HTTT, trạng thái |
| API-18-173 | GET | `/api/ops/v1/parallel-groups` | Nhóm dịch vụ chạy song song, trạng thái cầu nối, tỷ lệ khớp |
| API-18-174 | GET | `/api/ops/v1/parallel-groups/{groupCode}` | Chi tiết nhóm, mẫu so sánh lệch, danh sách kiểm tra cắt chuyển, sổ cắt chuyển |
| API-18-175 | POST | `/api/ops/v1/parallel-groups/{groupCode}:transition` | Cắt chuyển theo `action`: `REQUEST` đề nghị cắt chuyển một phần hoặc toàn phần, `APPROVE`, `REJECT` (bốn mắt,  |
| API-18-176 | POST | `/ops/internal/v1/shadow-samples` | Bộ so sánh nhận cặp phản hồi cũ và mới đã băm |
| API-18-177 | GET | `/api/ops/v1/audit-log` | Nhật ký thao tác vận hành của PH-18 (chỉ đọc, từ PH-13) |
| API-18-178 | GET | `/api/ops/v1/reports` | Danh sách báo cáo vận hành định kỳ |
| API-18-179 | POST | `/api/ops/v1/reports:generate` | Dựng báo cáo vận hành cho kỳ chọn |
| API-18-180 | GET | `/api/ops/v1/health` | Sức khỏe các mô-đun PH-18, chế độ suy giảm, độ trễ tiêu thụ |
| API-18-181 | POST | `/api/ops/v1/me/tasks/{taskId}:claim` | Nhận việc: chuyển `IN_PROGRESS`, ghi người nhận, báo người cùng nhận (EVT-18-14) |
| API-18-182 | PATCH | `/api/ops/v1/migration-runs/{runId}/errors` | Đánh dấu cách xử lý một hoặc nhiều bản ghi lỗi (`FIXED_AT_SOURCE`, `RULE_ADDED`, `WONT_MIGRATE` kèm lý do) |
| API-18-183 | POST | `/api/ops/v1/credential-reissues/{markerId}:waive` | Đánh dấu thông tin xác thực không cần cấp lại (`WAIVED`) kèm lý do |
| API-18-184 | PUT | `/api/ops/v1/parallel-groups/{groupCode}/normalization-rules` | Thay bộ quy tắc chuẩn hóa so sánh của nhóm; mẫu trong cửa sổ được tính lại |
| API-18-185 | POST | `/api/ops/v1/parallel-groups/{groupCode}/checklist/{itemCode}:confirm` | Xác nhận một mục kiểm tay của danh sách cắt chuyển kèm bằng chứng |
| API-18-186 | GET | `/api/ops/v1/inbox-failures` | Danh sách sự kiện inbox `FAILED` theo mô-đun, lỗi cuối, số lần thử |
| API-18-187 | POST | `/api/ops/v1/degraded-mode` | Bật, tắt chế độ chỉ đọc kèm lý do; là API ghi duy nhất không bị chặn bởi chế độ chỉ đọc |
| API-18-188 | GET | `/ops/internal/v1/replay-payloads/{dlqId}/{revision}` | Nguồn có cổng `KAFKA_TOPIC` lấy nội dung cần phát lại theo `payloadRef` của EVT-18-09 (bản gốc khi `revision = |

</details>

### PH-19 · Thanh toán

<details><summary>openapi-payment-admin.yaml · 92 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-19-001 | GET | `/providers` | Danh sách NCC, lọc trạng thái, sức khỏe, từ khóa |
| API-19-002 | POST | `/providers` | Khai báo NCC (`DRAFT`) |
| API-19-003 | GET | `/providers/{providerId}` | Chi tiết NCC kèm sức khỏe, mạch ngắt, hạn chứng thư, số dịch vụ |
| API-19-004 | PATCH | `/providers/{providerId}` | Sửa NCC (BR-19-026) |
| API-19-005 | DELETE | `/providers/{providerId}` | Xóa cứng NCC `DRAFT` |
| API-19-006 | GET | `/providers/{providerId}/credentials` | Danh sách tham chiếu bí mật (chỉ siêu dữ liệu) |
| API-19-007 | PUT | `/providers/{providerId}/credentials/{environment}` | Gắn tham chiếu bí mật của một môi trường |
| API-19-008 | POST | `/providers/{providerId}/credentials/{environment}/rotations` | Xoay khóa, chứng thư (tạo bản `NEXT`, chuyển tiếp) |
| API-19-009 | POST | `/providers/{providerId}/connection-tests` | Chạy kiểm tra kết nối |
| API-19-010 | POST | `/providers/{providerId}/test-transactions` | Tạo giao dịch thử |
| API-19-011 | GET | `/providers/{providerId}/check-runs` | Kết quả kiểm tra, giao dịch thử, trạng thái checklist |
| API-19-012 | POST | `/providers/{providerId}/lifecycle-requests` | Đề nghị `ACTIVATE` hoặc `RETIRE` (tạo `approval_request`) |
| API-19-013 | POST | `/providers/{providerId}/suspensions` | Tạm dừng NCC |
| API-19-014 | POST | `/providers/{providerId}/resumptions` | Mở lại NCC |
| API-19-015 | GET | `/service-groups` | Danh sách nhóm dịch vụ |
| API-19-016 | POST | `/service-groups` | Thêm nhóm dịch vụ |
| API-19-017 | GET | `/service-groups/{groupId}` | Chi tiết nhóm dịch vụ |
| API-19-018 | PATCH | `/service-groups/{groupId}` | Sửa nhóm dịch vụ |
| API-19-019 | DELETE | `/service-groups/{groupId}` | Xóa mềm nhóm (không còn dịch vụ) |
| API-19-020 | GET | `/services` | Danh sách, tìm dịch vụ |
| API-19-021 | POST | `/services` | Thêm dịch vụ |
| API-19-022 | GET | `/services/{serviceId}` | Chi tiết dịch vụ |
| API-19-023 | PATCH | `/services/{serviceId}` | Sửa dịch vụ |
| API-19-024 | DELETE | `/services/{serviceId}` | Xóa cứng dịch vụ `DRAFT` chưa có giao dịch |
| API-19-025 | POST | `/services/{serviceId}/activations` | Kích hoạt hoặc mở lại dịch vụ |
| API-19-026 | POST | `/services/{serviceId}/suspensions` | Tạm dừng dịch vụ |
| API-19-027 | POST | `/services/{serviceId}/retirements` | Ngừng hẳn dịch vụ |
| API-19-028 | GET | `/catalog-lookups/{catalogCode}/items` | Tra mục danh mục PH-07 cho biểu mẫu (có đệm, chỉ các danh mục ở mục 1.5) |
| API-19-029 | GET | `/partners` | Danh sách, tìm đối tác |
| API-19-030 | POST | `/partners` | Đăng ký đối tác (`DRAFT`) |
| API-19-031 | GET | `/partners/{partnerId}` | Chi tiết đối tác |
| API-19-032 | PATCH | `/partners/{partnerId}` | Sửa hồ sơ đối tác |
| API-19-033 | POST | `/partners/{partnerId}/lifecycle-requests` | Đề nghị `ONBOARD` hoặc `TERMINATE` |
| API-19-034 | POST | `/partners/{partnerId}/suspensions` | Tạm dừng đối tác |
| API-19-035 | POST | `/partners/{partnerId}/resumptions` | Mở lại đối tác |
| API-19-036 | GET | `/partners/{partnerId}/clients` | Danh sách client của đối tác |
| API-19-037 | POST | `/partners/{partnerId}/clients` | Cấp client tại PH-12 |
| API-19-038 | DELETE | `/partners/{partnerId}/clients/{clientId}` | Thu hồi client |
| API-19-039 | GET | `/partners/{partnerId}/service-grants` | Dịch vụ được gán và hạn mức |
| API-19-040 | PUT | `/partners/{partnerId}/service-grants/{serviceId}` | Gán dịch vụ, đặt hạn mức |
| API-19-041 | DELETE | `/partners/{partnerId}/service-grants/{serviceId}` | Bỏ gán dịch vụ |
| API-19-042 | GET | `/partners/{partnerId}/webhook-endpoints` | Danh sách đầu nhận webhook |
| API-19-043 | POST | `/partners/{partnerId}/webhook-endpoints` | Thêm đầu nhận |
| API-19-044 | PATCH | `/partners/{partnerId}/webhook-endpoints/{endpointId}` | Sửa, vô hiệu đầu nhận |
| API-19-045 | POST | `/partners/{partnerId}/webhook-endpoints/{endpointId}/test-deliveries` | Gửi thử webhook |
| API-19-046 | POST | `/partners/{partnerId}/webhook-endpoints/{endpointId}/secret-rotations` | Xoay bí mật ký |
| API-19-047 | POST | `/partners/{partnerId}/routing-mode-requests` | Đề nghị đổi chế độ định tuyến |
| API-19-048 | GET | `/approval-requests` | Hộp phê duyệt: đề nghị người dùng lập hoặc có quyền quyết định |
| API-19-049 | GET | `/approval-requests/{approvalId}` | Chi tiết đề nghị kèm bằng chứng |
| API-19-050 | POST | `/approval-requests/{approvalId}/decisions` | Duyệt, từ chối, hoặc người lập rút đề nghị |
| API-19-051 | GET | `/transactions` | Danh sách, tìm từ khóa, tra cứu nâng cao |
| API-19-052 | GET | `/transactions/{transactionId}` | Chi tiết giao dịch (PII che theo quyền) |
| API-19-053 | POST | `/transactions/{transactionId}/status-syncs` | Đồng bộ trạng thái thủ công |
| API-19-054 | GET | `/transactions/{transactionId}/events` | Dòng thời gian trạng thái |
| API-19-055 | POST | `/transactions/{transactionId}/cancellations` | Cán bộ hủy giao dịch |
| API-19-056 | GET | `/callbacks` | Danh sách IPN theo trạng thái xử lý, kết quả xác minh |
| API-19-057 | GET | `/callbacks/{callbackId}` | Chi tiết IPN (nguyên văn đã che) |
| API-19-058 | POST | `/callbacks/{callbackId}/replays` | Xử lý lại IPN |
| API-19-059 | POST | `/refunds` | Kế toán lập yêu cầu hoàn |
| API-19-060 | GET | `/refunds` | Danh sách yêu cầu hoàn |
| API-19-061 | GET | `/refunds/{refundId}` | Chi tiết, lịch sử yêu cầu hoàn |
| API-19-062 | POST | `/refunds/{refundId}/executions` | Thực thi lại, chuyển thủ công, hoặc ghi nhận chứng từ hoàn thủ công |
| API-19-063 | POST | `/reconciliation-sessions` | Tạo phiên thủ công cho một ngày |
| API-19-064 | GET | `/reconciliation-sessions` | Danh sách phiên |
| API-19-065 | POST | `/reconciliation-sessions/{sessionId}/files` | Tải file đối soát lên |
| API-19-066 | POST | `/reconciliation-sessions/{sessionId}/runs` | Thu thập lại, chạy lại so khớp |
| API-19-067 | GET | `/reconciliation-sessions/{sessionId}` | Chi tiết phiên, tổng hợp hai phía |
| API-19-068 | POST | `/reconciliation-sessions/{sessionId}/closures` | Chốt phiên |
| API-19-069 | POST | `/reconciliation-sessions/{sessionId}/reopen-requests` | Đề nghị mở lại phiên |
| API-19-070 | GET | `/reconciliation-sessions/{sessionId}/items` | Dòng đối soát của lần chạy |
| API-19-071 | GET | `/discrepancies` | Danh sách chênh lệch, lọc loại, tuổi, người phụ trách |
| API-19-072 | PATCH | `/discrepancies/{discrepancyId}` | Giao việc, nhận việc, chuyển cấp NCC, ghi chú |
| API-19-073 | POST | `/discrepancies/{discrepancyId}/resolution-proposals` | Đề xuất cách xử lý (tạo đề nghị phê duyệt) |
| API-19-074 | GET | `/discrepancies/{discrepancyId}` | Chi tiết chênh lệch |
| API-19-075 | GET | `/integration-logs` | Danh sách nhật ký tích hợp |
| API-19-076 | GET | `/integration-logs/{logId}` | Chi tiết một lượt trao đổi, liên kết vết PH-13 |
| API-19-077 | GET | `/webhook-deliveries` | Danh sách lượt gửi webhook |
| API-19-078 | POST | `/webhook-deliveries/{deliveryId}/resends` | Gửi lại thủ công |
| API-19-079 | GET | `/webhook-deliveries/{deliveryId}` | Chi tiết lượt gửi và các lần thử |
| API-19-080 | GET | `/dashboards/overview` | Số liệu dashboard tổng quan |
| API-19-081 | GET | `/dashboards/channels` | Số liệu dashboard kênh thanh toán 30 ngày |
| API-19-082 | GET | `/reports/{reportCode}` | Dữ liệu một báo cáo định kỳ theo kỳ |
| API-19-083 | POST | `/export-jobs` | Tạo tác vụ xuất: danh sách giao dịch, báo cáo, biên bản đối soát |
| API-19-084 | GET | `/export-jobs/{jobId}` | Tiến độ và đường tải kết quả (chỉ người tạo) |
| API-19-085 | GET | `/config` | Cấu hình hiện hành và lịch sử phiên bản |
| API-19-086 | POST | `/config/versions` | Tạo phiên bản cấu hình mới có ngày hiệu lực |
| API-19-087 | POST | `/files` | Tải lên tệp đính kèm (chứng từ, tài liệu hoàn tiền, chênh lệch) |
| API-19-088 | GET | `/files/{fileId}` | Siêu dữ liệu và đường tải có hạn của tệp |
| API-19-089 | POST | `/migration-runs` | Chạy lô nhập dữ liệu hệ cũ hoặc đối chiếu sau di trú |
| API-19-090 | GET | `/migration-runs` | Danh sách lần chạy di trú, kết quả đối chiếu, đường tải báo cáo lỗi |
| API-19-091 | GET | `/providers/{providerId}/result-mappings` | Xem bảng ánh xạ mã kết quả hiện hành, lịch sử, mã chưa ánh xạ (đề xuất) |
| API-19-092 | POST | `/providers/{providerId}/result-mapping-changes` | Lập đề nghị đổi bảng ánh xạ mã kết quả (đề xuất) |

</details>

<details><summary>openapi-payment-callback.yaml · 5 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-19-201 | POST | `/paygov/{connectionKey}/ipn` | Nhận IPN kết quả thanh toán |
| API-19-202 | GET | `/paygov/{connectionKey}/return` | Người nộp quay về: xác minh tham số, hiển thị UI-19-28, chuyển về đối tác |
| API-19-203 | POST | `/paygov/{connectionKey}/refund-ipn` | Nhận kết quả hoàn tiền (nếu PayGov hỗ trợ, OQ-19-06) |
| API-19-204 | POST | `/paygov/{connectionKey}/reconciliation-notices` | Nhận thông báo dữ liệu đối soát sẵn sàng (nếu PayGov hỗ trợ, OQ-19-07) |
| API-19-205 | GET | `/result-status` | Trạng thái rút gọn cho trang UI-19-28 thăm dò (bổ sung 0.2) |

</details>

<details><summary>openapi-payment-partner.yaml · 10 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-19-101 | POST | `/payments` | Tạo giao dịch, trả `transactionCode`, `paymentUrl`, `expiresAt` |
| API-19-102 | GET | `/payments/{transactionCode}` | Truy vấn trạng thái theo mã giao dịch |
| API-19-103 | GET | `/payments` | Truy vấn theo mã đơn hàng (mọi lượt giao dịch của mã đó) |
| API-19-104 | POST | `/payments/{transactionCode}/cancellations` | Đối tác hủy giao dịch chưa thanh toán |
| API-19-105 | POST | `/refunds` | Đối tác lập yêu cầu hoàn |
| API-19-106 | GET | `/refunds/{refundCode}` | Truy vấn yêu cầu hoàn |
| API-19-107 | GET | `/reconciliation-reports` | Tải kết quả đối soát phần của đối tác cho phiên đã chốt |
| API-19-108 | GET | `/services` | Danh sách dịch vụ được gán và hạn mức còn lại trong ngày |
| API-19-109 | GET | `/notifications` | Kéo các thông báo đã phát (dự phòng khi webhook lỡ), theo con trỏ |
| API-19-110 | POST | `/legacy-compat/{operation}` | Mặt nạ tương thích hợp đồng API hệ cũ, ánh xạ sang API-19-101…103 (đường dẫn thật theo hợp đồng cũ, OQ-19-17) |

</details>

### PH-20 · Quản trị tenant

<details><summary>openapi-internal.yaml · 10 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-20-162 | GET | `/internal/tenant/v1/tenants` | Registry tenant (`?status=ACTIVE` cho tác vụ nền |
| API-20-163 | GET | `/internal/tenant/v1/tenants/{tenantCode}` | Bản ghi registry của một tenant kèm phân hệ đang bật |
| API-20-164 | GET | `/internal/tenant/v1/tenants/{tenantCode}/enforcement` | Hạn mức hiệu lực, host, tiền tố, ánh xạ chuyển tiếp cho PH-03, PH-04, PH-10 |
| API-20-165 | GET | `/internal/tenant/v1/tenants/{tenantCode}/cross-tenant-policy` | Chính sách tiếp nhận cho PH-12 |
| API-20-166 | POST | `/internal/tenant/v1/provisioning-runs/{runId}/steps/{stepCode}:report` | Phân hệ báo tiến độ bước saga bất đồng bộ |
| API-20-167 | POST | `/internal/tenant/v1/merge-plans/{mergePlanId}/participants/{module}:report` | PH-18, phân hệ tham gia báo tiến độ chuyển sáp nhập |
| API-20-168 | POST | `/internal/tenant/v1/export-packages/{packageId}/items/{module}:report` | Phân hệ báo đã xuất phần dữ liệu của mình |
| API-20-169 | GET | `/internal/tenant/v1/organizations` | Đọc tổ chức của tenant ngữ cảnh |
| API-20-170 | GET | `/internal/tenant/v1/organizations/{orgCode}` | Đọc một tổ chức, kể cả đã giải thể |
| API-20-171 | POST | `/internal/tenant/v1/organizations:lookup` | Tra hàng loạt tối đa 500 mã |

</details>

<details><summary>openapi-platform.yaml · 134 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-20-001 | GET | `/api/platform/v1/tenants` | Liệt kê, tìm, lọc tenant toàn nền tảng |
| API-20-002 | POST | `/api/platform/v1/tenants` | Khai báo tenant mới ở `PROVISIONING` (chưa chạy saga) |
| API-20-003 | GET | `/api/platform/v1/tenants/{tenantCode}` | Chi tiết tenant, khối tóm tắt |
| API-20-004 | PATCH | `/api/platform/v1/tenants/{tenantCode}` | Sửa hồ sơ hành chính (`If-Match`) |
| API-20-005 | POST | `/api/platform/v1/tenants:check-readiness` | Kiểm tra sẵn sàng cho hồ sơ chưa lưu |
| API-20-006 | POST | `/api/platform/v1/tenants/{tenantCode}:check-readiness` | Kiểm tra lại sẵn sàng trước khi chạy saga |
| API-20-007 | GET | `/api/platform/v1/tenants/{tenantCode}/contacts` | Danh sách đầu mối |
| API-20-008 | POST | `/api/platform/v1/tenants/{tenantCode}/contacts` | Thêm đầu mối |
| API-20-009 | PATCH | `/api/platform/v1/tenants/{tenantCode}/contacts/{contactId}` | Sửa, ngừng đầu mối |
| API-20-010 | GET | `/api/platform/v1/tenants/{tenantCode}/contracts` | Danh sách hợp đồng dịch vụ |
| API-20-011 | POST | `/api/platform/v1/tenants/{tenantCode}/contracts` | Thêm hợp đồng dịch vụ |
| API-20-012 | PATCH | `/api/platform/v1/tenants/{tenantCode}/contracts/{contractId}` | Sửa, gia hạn hợp đồng |
| API-20-013 | POST | `/api/platform/v1/tenants/{tenantCode}/provisioning-runs` | Chạy saga (`INITIAL`, `SUPPLEMENT`) |
| API-20-014 | GET | `/api/platform/v1/tenants/{tenantCode}/provisioning-runs` | Các lần chạy saga của tenant |
| API-20-015 | GET | `/api/platform/v1/provisioning-runs/{runId}` | Chi tiết lần chạy kèm sổ bước, kết quả kiểm tra khói |
| API-20-016 | GET | `/api/platform/v1/provisioning-runs/{runId}/stream` | Luồng SSE tiến độ thời gian thực |
| API-20-017 | POST | `/api/platform/v1/provisioning-runs/{runId}:retry` | Thử lại từ bước lỗi đầu tiên |
| API-20-018 | POST | `/api/platform/v1/provisioning-runs/{runId}/steps/{stepCode}:retry` | Thử lại một bước |
| API-20-019 | POST | `/api/platform/v1/provisioning-runs/{runId}/steps/{stepCode}:skip` | Bỏ qua bước không bắt buộc có lý do |
| API-20-020 | POST | `/api/platform/v1/provisioning-runs/{runId}:compensate` | Bù trừ ngược các bước đã xong |
| API-20-021 | POST | `/api/platform/v1/provisioning-runs/{runId}:cancel` | Hủy khởi tạo (bù trừ rồi `CANCELLED`) |
| API-20-022 | POST | `/api/platform/v1/tenants/{tenantCode}/smoke-tests` | Chạy lại kiểm tra khói |
| API-20-023 | POST | `/api/platform/v1/tenants/{tenantCode}:activate` | Kích hoạt và bàn giao |
| API-20-024 | GET | `/api/platform/v1/provisioning-metrics` | Thời gian khởi tạo theo tenant, theo bước |
| API-20-025 | GET | `/api/platform/v1/provisioning-templates` | Danh sách mẫu khởi tạo |
| API-20-026 | POST | `/api/platform/v1/provisioning-templates` | Tạo mẫu khởi tạo, phiên bản 1 `DRAFT` |
| API-20-027 | GET | `/api/platform/v1/provisioning-templates/{templateCode}` | Chi tiết mẫu và các phiên bản |
| API-20-028 | POST | `/api/platform/v1/provisioning-templates/{templateCode}/versions` | Mở phiên bản mới từ bản đang dùng |
| API-20-029 | GET | `/api/platform/v1/provisioning-templates/{templateCode}/versions/{version}` | Nội dung một phiên bản, so sánh (`compareTo`) |
| API-20-030 | PATCH | `/api/platform/v1/provisioning-templates/{templateCode}/versions/{version}` | Sửa phiên bản `DRAFT` |
| API-20-031 | POST | `/api/platform/v1/provisioning-templates/{templateCode}/versions/{version}:publish` | Phát hành phiên bản mẫu |
| API-20-032 | POST | `/api/platform/v1/provisioning-templates/{templateCode}/versions/{version}:retire` | Ngừng phiên bản mẫu |
| API-20-033 | POST | `/api/platform/v1/supplement-plans:preview` | Xem trước tenant cần khởi tạo bổ sung |
| API-20-034 | POST | `/api/platform/v1/supplement-plans` | Lập đợt khởi tạo bổ sung hàng loạt |
| API-20-035 | GET | `/api/platform/v1/clusters` | Danh sách cụm đích `DEDICATED_CLUSTER` |
| API-20-036 | POST | `/api/platform/v1/clusters` | Đăng ký cụm đích |
| API-20-037 | POST | `/api/platform/v1/clusters/{clusterCode}:verify` | Kiểm tra cụm đạt yêu cầu |
| API-20-038 | POST | `/api/platform/v1/tenants/{tenantCode}/dedicated-bundle` | Sinh gói cấu hình cho cụm riêng |
| API-20-039 | GET | `/api/platform/v1/tenants/{tenantCode}/platform-config` | Cấu hình nền tảng của tenant kèm trạng thái ghi Git, áp Argo CD |
| API-20-040 | PUT | `/api/platform/v1/tenants/{tenantCode}/platform-config` | Sửa cấu hình nền tảng (`If-Match`) |
| API-20-041 | GET | `/api/platform/v1/tenants/{tenantCode}/config-versions` | Lịch sử phiên bản cấu hình |
| API-20-042 | GET | `/api/platform/v1/tenants/{tenantCode}/config-versions/{versionNo}` | Nội dung phiên bản, so sánh (`compareTo`) |
| API-20-043 | POST | `/api/platform/v1/tenants/{tenantCode}/config-versions/{versionNo}:restore` | Khôi phục phiên bản cấu hình |
| API-20-044 | GET | `/api/platform/v1/tenants/{tenantCode}/config-drifts` | Lệch cấu hình của tenant |
| API-20-045 | POST | `/api/platform/v1/tenants/{tenantCode}/config:reconcile` | Đối chiếu ngay |
| API-20-046 | POST | `/api/platform/v1/tenants/{tenantCode}/config-drifts/{driftId}:resolve` | Xử lý một lệch (áp lại hoặc nhận vào Git) |
| API-20-047 | POST | `/api/platform/v1/tenants/{tenantCode}/isolation-changes` | Đề nghị chuyển chế độ cách ly |
| API-20-048 | GET | `/api/platform/v1/tenants/{tenantCode}/quotas` | Hạn mức hợp đồng, ghi đè, hiệu lực |
| API-20-049 | PUT | `/api/platform/v1/tenants/{tenantCode}/quotas` | Đặt hạn mức hợp đồng ban đầu hoặc tăng trong trần |
| API-20-050 | POST | `/api/platform/v1/tenants/{tenantCode}/quota-change-requests` | Đề nghị đổi hạn mức có duyệt |
| API-20-051 | GET | `/api/platform/v1/tenants/{tenantCode}/quota-change-requests` | Các đề nghị đổi hạn mức |
| API-20-052 | POST | `/api/platform/v1/quota-change-requests/{requestId}:approve` | Duyệt đề nghị đổi hạn mức |
| API-20-053 | POST | `/api/platform/v1/quota-change-requests/{requestId}:reject` | Từ chối đề nghị đổi hạn mức |
| API-20-054 | POST | `/api/platform/v1/tenants/{tenantCode}/quota-overrides` | Ghi đè hạn mức tạm thời |
| API-20-055 | POST | `/api/platform/v1/tenants/{tenantCode}/quota-overrides/{overrideId}:revoke` | Thu hồi ghi đè trước hạn |
| API-20-056 | GET | `/api/platform/v1/usage` | Sử dụng tài nguyên toàn nền tảng |
| API-20-057 | GET | `/api/platform/v1/tenants/{tenantCode}/usage` | Sử dụng tài nguyên của một tenant |
| API-20-058 | GET | `/api/platform/v1/quota-alerts` | Cảnh báo hạn mức toàn nền tảng |
| API-20-059 | POST | `/api/platform/v1/quota-alerts/{alertId}:acknowledge` | Xác nhận đã xử lý cảnh báo |
| API-20-060 | POST | `/api/platform/v1/usage-reports` | Lập báo cáo sử dụng theo kỳ |
| API-20-061 | GET | `/api/platform/v1/usage-reports` | Danh sách báo cáo sử dụng |
| API-20-062 | GET | `/api/platform/v1/usage-reports/{reportId}/file` | Tải tệp báo cáo |
| API-20-063 | GET | `/api/platform/v1/modules` | Danh mục phân hệ và ma trận phụ thuộc |
| API-20-064 | GET | `/api/platform/v1/tenants/{tenantCode}/modules` | Phân hệ theo tenant |
| API-20-065 | POST | `/api/platform/v1/tenants/{tenantCode}/modules/{moduleCode}:enable` | Bật phân hệ |
| API-20-066 | POST | `/api/platform/v1/tenants/{tenantCode}/modules/{moduleCode}:disable` | Tắt phân hệ |
| API-20-067 | POST | `/api/platform/v1/tenants/{tenantCode}/modules/{moduleCode}:suspend` | Tạm ngừng phân hệ |
| API-20-068 | POST | `/api/platform/v1/tenants/{tenantCode}/modules/{moduleCode}:resume` | Tiếp tục phân hệ tạm ngừng |
| API-20-069 | GET | `/api/platform/v1/tenants/{tenantCode}/feature-flags` | Cờ tính năng của tenant |
| API-20-070 | PUT | `/api/platform/v1/tenants/{tenantCode}/feature-flags/{flagCode}` | Đặt cờ tính năng |
| API-20-071 | POST | `/api/platform/v1/tenants/{tenantCode}/lifecycle-requests` | Lập đề nghị vòng đời (`SUSPEND`, `RESUME`, `TERMINATE`) |
| API-20-072 | GET | `/api/platform/v1/tenants/{tenantCode}/lifecycle-requests` | Đề nghị vòng đời của tenant |
| API-20-073 | GET | `/api/platform/v1/lifecycle-requests` | Hộp duyệt đề nghị toàn nền tảng |
| API-20-074 | GET | `/api/platform/v1/lifecycle-requests/{requestId}` | Chi tiết đề nghị |
| API-20-075 | POST | `/api/platform/v1/lifecycle-requests/{requestId}:submit` | Gửi duyệt đề nghị |
| API-20-076 | POST | `/api/platform/v1/lifecycle-requests/{requestId}:approve` | Duyệt đề nghị (bốn mắt) |
| API-20-077 | POST | `/api/platform/v1/lifecycle-requests/{requestId}:reject` | Từ chối đề nghị |
| API-20-078 | POST | `/api/platform/v1/lifecycle-requests/{requestId}:cancel` | Rút đề nghị |
| API-20-079 | POST | `/api/platform/v1/lifecycle-requests/{requestId}:execute` | Thực hiện đề nghị đã duyệt |
| API-20-080 | POST | `/api/platform/v1/tenants/{tenantCode}/export-packages` | Yêu cầu gói bàn giao dữ liệu |
| API-20-081 | GET | `/api/platform/v1/tenants/{tenantCode}/export-packages` | Danh sách gói bàn giao |
| API-20-082 | GET | `/api/platform/v1/export-packages/{packageId}` | Chi tiết gói, tiến độ theo phân hệ |
| API-20-083 | POST | `/api/platform/v1/export-packages/{packageId}:issue-link` | Cấp liên kết tải có thời hạn |
| API-20-084 | POST | `/api/platform/v1/export-packages/{packageId}:confirm-delivery` | Ghi nhận đã bàn giao, biên bản |
| API-20-085 | GET | `/api/platform/v1/tenants/{tenantCode}/status-history` | Lịch sử trạng thái và quyết định |
| API-20-086 | POST | `/api/platform/v1/merge-plans` | Lập kế hoạch sáp nhập `DRAFT` |
| API-20-087 | GET | `/api/platform/v1/merge-plans` | Danh sách sáp nhập |
| API-20-088 | GET | `/api/platform/v1/merge-plans/{mergePlanId}` | Chi tiết kế hoạch, tiến độ |
| API-20-089 | PATCH | `/api/platform/v1/merge-plans/{mergePlanId}` | Sửa kế hoạch `DRAFT` |
| API-20-090 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:submit` | Gửi duyệt kế hoạch |
| API-20-091 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:approve` | Duyệt kế hoạch (bốn mắt) |
| API-20-092 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:reject` | Từ chối kế hoạch |
| API-20-093 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:cancel` | Hủy kế hoạch trước cutover |
| API-20-094 | GET | `/api/platform/v1/merge-plans/{mergePlanId}/mappings` | Bảng ánh xạ |
| API-20-095 | POST | `/api/platform/v1/merge-plans/{mergePlanId}/mappings:suggest` | Sinh gợi ý ánh xạ tự động |
| API-20-096 | PUT | `/api/platform/v1/merge-plans/{mergePlanId}/mappings/{mappingId}` | Sửa một dòng ánh xạ |
| API-20-097 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:dry-run` | Chạy thử sáp nhập |
| API-20-098 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:start` | Bắt đầu chuyển dữ liệu |
| API-20-099 | GET | `/api/platform/v1/merge-plans/{mergePlanId}/participants` | Tiến độ theo phân hệ |
| API-20-100 | POST | `/api/platform/v1/merge-plans/{mergePlanId}/participants/{module}:retry` | Chạy lại chuyển của một phân hệ |
| API-20-101 | GET | `/api/platform/v1/merge-plans/{mergePlanId}/conflicts` | Danh sách xung đột |
| API-20-102 | POST | `/api/platform/v1/merge-plans/{mergePlanId}/conflicts/{conflictId}:resolve` | Quyết định một xung đột |
| API-20-103 | POST | `/api/platform/v1/merge-plans/{mergePlanId}/conflicts:resolve-batch` | Quyết định hàng loạt |
| API-20-104 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:transfer-identity` | Chuyển định danh, cấp song song thông tin xác thực |
| API-20-105 | GET | `/api/platform/v1/merge-plans/{mergePlanId}/credentials` | Trạng thái thông tin xác thực song song của HTTT |
| API-20-106 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:cutover` | Chuyển tiếp, nguồn sang `MERGED` |
| API-20-107 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:extend-transition` | Gia hạn thời gian chuyển tiếp |
| API-20-108 | POST | `/api/platform/v1/merge-plans/{mergePlanId}:complete` | Kết thúc sáp nhập |
| API-20-109 | GET | `/api/platform/v1/releases` | Danh mục phiên bản sản phẩm |
| API-20-110 | POST | `/api/platform/v1/releases` | Đăng ký phiên bản `DRAFT` |
| API-20-111 | GET | `/api/platform/v1/releases/{releaseVersion}` | Chi tiết phiên bản, thành phần, tenant đang chạy |
| API-20-112 | PATCH | `/api/platform/v1/releases/{releaseVersion}` | Sửa ghi chú phát hành |
| API-20-113 | POST | `/api/platform/v1/releases/{releaseVersion}:preview` | Đưa phiên bản lên kênh `PREVIEW` |
| API-20-114 | POST | `/api/platform/v1/releases/{releaseVersion}:promote` | Nâng phiên bản lên `STABLE` |
| API-20-115 | POST | `/api/platform/v1/releases/{releaseVersion}:deprecate` | Đánh dấu ngoài hỗ trợ |
| API-20-116 | POST | `/api/platform/v1/releases/{releaseVersion}:withdraw` | Rút phiên bản lỗi |
| API-20-117 | PUT | `/api/platform/v1/tenants/{tenantCode}/release-subscription` | Đổi kênh, môi trường đăng ký của tenant |
| API-20-118 | POST | `/api/platform/v1/releases/{releaseVersion}/upgrade-plans` | Lập kế hoạch nâng cấp theo sóng |
| API-20-119 | GET | `/api/platform/v1/upgrade-plans/{planId}` | Chi tiết kế hoạch, sóng, tiến độ |
| API-20-120 | PATCH | `/api/platform/v1/upgrade-plans/{planId}` | Sửa kế hoạch `DRAFT` |
| API-20-121 | POST | `/api/platform/v1/upgrade-plans/{planId}:schedule` | Lên lịch kế hoạch |
| API-20-122 | POST | `/api/platform/v1/upgrade-plans/{planId}:pause` | Dừng sóng |
| API-20-123 | POST | `/api/platform/v1/upgrade-plans/{planId}:resume` | Tiếp tục sóng |
| API-20-124 | POST | `/api/platform/v1/upgrade-plans/{planId}:rollback` | Quay lui tenant đã nâng cấp |
| API-20-125 | POST | `/api/platform/v1/upgrade-plans/{planId}:cancel` | Hủy kế hoạch chưa chạy |
| API-20-126 | GET | `/api/platform/v1/upgrade-plans/{planId}/tenant-upgrades` | Nâng cấp theo tenant |
| API-20-127 | POST | `/api/platform/v1/upgrade-plans/{planId}/tenant-upgrades/{tenantCode}:retry` | Thử lại nâng cấp một tenant |
| API-20-128 | POST | `/api/platform/v1/releases/{releaseVersion}:announce` | Gửi thông báo phát hành, lịch bảo trì |
| API-20-129 | GET | `/api/platform/v1/dashboard` | Bảng điều khiển nền tảng đa tenant |
| API-20-130 | GET | `/api/platform/v1/audit-events` | Nhật ký kiểm toán PH-20 toàn nền tảng |
| API-20-131 | GET | `/api/platform/v1/parameters` | Giá trị hiệu lực của tham số `20.*` |
| API-20-132 | POST | `/api/platform/v1/leak-tests` | Chạy kiểm thử rò rỉ chéo tenant ngay |
| API-20-133 | GET | `/api/platform/v1/leak-tests` | Danh sách lần kiểm thử rò rỉ |
| API-20-134 | GET | `/api/platform/v1/leak-tests/{testRunId}` | Kết quả từng ca kiểm thử rò rỉ |

</details>

<details><summary>openapi-tenant.yaml · 27 operation</summary>

| Mã | Phương thức | Đường dẫn | Tóm tắt |
|---|---|---|---|
| API-20-135 | GET | `/api/tenant/v1/settings` | Cài đặt tỉnh |
| API-20-136 | PUT | `/api/tenant/v1/settings` | Sửa cài đặt tỉnh (`If-Match`) |
| API-20-137 | GET | `/api/tenant/v1/cross-tenant-policy` | Chính sách tiếp nhận liên tenant |
| API-20-138 | PUT | `/api/tenant/v1/cross-tenant-policy` | Sửa chính sách tiếp nhận liên tenant |
| API-20-139 | GET | `/api/tenant/v1/cross-tenant-access-log` | Nhật ký truy cập liên tenant vào tỉnh |
| API-20-140 | GET | `/api/tenant/v1/usage` | Sử dụng tài nguyên của tỉnh |
| API-20-141 | GET | `/api/tenant/v1/quotas` | Hạn mức hiệu lực và cảnh báo của tỉnh |
| API-20-142 | GET | `/api/tenant/v1/context` | Trạng thái tenant, phân hệ đang bật, dải cảnh báo cho `dh-console` |
| API-20-143 | GET | `/api/tenant/v1/organizations` | Danh mục tổ chức (cây, bảng) |
| API-20-144 | POST | `/api/tenant/v1/organizations` | Tạo tổ chức |
| API-20-145 | GET | `/api/tenant/v1/organizations/{orgCode}` | Chi tiết tổ chức |
| API-20-146 | PATCH | `/api/tenant/v1/organizations/{orgCode}` | Sửa tổ chức (`If-Match`) |
| API-20-147 | POST | `/api/tenant/v1/organizations/{orgCode}:deactivate` | Ngừng tổ chức |
| API-20-148 | POST | `/api/tenant/v1/organizations/{orgCode}:reactivate` | Hoạt động lại tổ chức |
| API-20-149 | POST | `/api/tenant/v1/organizations/{orgCode}:dissolve` | Giải thể tổ chức có kế thừa |
| API-20-150 | POST | `/api/tenant/v1/organizations:merge` | Sáp nhập nhiều tổ chức vào một tổ chức |
| API-20-151 | GET | `/api/tenant/v1/organizations/{orgCode}/history` | Lịch sử hiệu lực, kế thừa |
| API-20-152 | PUT | `/api/tenant/v1/organizations/{orgCode}/data-owner` | Đánh dấu, bỏ đánh dấu chủ quản dữ liệu |
| API-20-153 | POST | `/api/tenant/v1/organization-imports` | Tải tệp nhập, sinh xem trước |
| API-20-154 | GET | `/api/tenant/v1/organization-imports/{importId}` | Kết quả kiểm từng dòng |
| API-20-155 | POST | `/api/tenant/v1/organization-imports/{importId}:confirm` | Xác nhận nhập |
| API-20-156 | GET | `/api/tenant/v1/organizations:export` | Xuất danh mục tổ chức, tải tệp mẫu |
| API-20-157 | GET | `/api/tenant/v1/organization-sync-proposals` | Đề xuất đồng bộ do sắp xếp ĐVHC |
| API-20-158 | POST | `/api/tenant/v1/organization-sync-proposals/{proposalId}:decide` | Áp hoặc bỏ đề xuất đồng bộ |
| API-20-159 | GET | `/api/tenant/v1/release-info` | Phiên bản đang chạy, ghi chú phát hành, lịch bảo trì |
| API-20-160 | PUT | `/api/tenant/v1/maintenance-window` | Đặt cửa sổ bảo trì ưa thích của tỉnh |
| API-20-161 | GET | `/api/tenant/v1/audit-events` | Nhật ký kiểm toán PH-20 của tỉnh |

</details>

