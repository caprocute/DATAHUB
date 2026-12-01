# Bản đồ miền

Trang này là phần **DDD chiến lược** của Datahub: hệ được chia thành những miền con nào, miền nào là lõi cần đầu tư nhiều nhất, và mỗi miền con ứng với bounded context nào. Bản đồ quan hệ giữa các bounded context ở [Bản đồ ngữ cảnh](02-ban-do-ngu-canh.md).

## 1. Miền nghiệp vụ

Datahub là nền tảng tích hợp và chia sẻ dữ liệu cấp tỉnh (LGSP thế hệ mới), đa tenant, mỗi tỉnh chủ quản tenant của mình. Nó thay hệ cũ (Bus, Tooling, Hub, APIM, Danh mục Aita, PayGov) bằng cách chạy song song và thay dần. Giá trị cốt lõi nằm ở ba việc: **kết nối HTTT với nhau và với CSDL quốc gia một cách có kiểm soát**, **chuẩn hóa dữ liệu dùng chung** (danh mục, dữ liệu chủ) và **làm bằng chứng tuân thủ** (kiểm toán, phân loại dữ liệu, cấp độ ATTT 3).

## 2. Miền con và phân loại

| Miền con | Loại | Bounded context | Vì sao xếp như vậy |
|---|---|---|---|
| Kết nối thành viên | Lõi | [PH-01 Kết nạp HTTT](bc/PH01-ket-nap-httt.md) | Quy trình kết nạp, cấp định danh và kiểm soát truy cập là thứ phân biệt LGSP với một API gateway thuần |
| Công bố và quản trị API | Lõi | [PH-02 Danh mục dịch vụ](bc/PH02-danh-muc-dich-vu.md), [PH-03 Cổng API](bc/PH03-cong-api.md) | Vòng đời API, gói, đăng ký sử dụng và thực thi ở cổng thay APIM cũ, gắn với tenant và cấp độ ATTT |
| Tích hợp và điều phối | Lõi | [PH-04 Lõi tích hợp](bc/PH04-tich-hop.md), [PH-05 Bộ điều hợp](bc/PH05-bo-dieu-hop.md) | Trình thiết kế luồng Camel và bộ Kamelet được duyệt thay Bus và Tooling cũ |
| Trao đổi sự kiện | Lõi | [PH-10 Sự kiện](bc/PH10-su-kien.md) | Quản trị publisher, subscriber, schema giữa HTTT, thay Hub cũ |
| Kết nối quốc gia | Lõi | [PH-14 Kết nối quốc gia](bc/PH14-ket-noi-quoc-gia.md) | Cầu nối bắt buộc tới NDXP và CSDL quốc gia theo NĐ 278/2025 |
| Dữ liệu tham chiếu | Lõi | [PH-07 Danh mục dùng chung](bc/PH07-danh-muc.md) | Danh mục có phiên bản, đồng bộ quốc gia, là ngôn ngữ chung của mọi HTTT trong tỉnh |
| Dữ liệu chủ | Hỗ trợ | [PH-06 Dữ liệu chủ](bc/PH06-du-lieu-chu.md) | Đối sánh, hợp nhất công dân, tổ chức, địa chỉ; cần cho chất lượng nhưng đi sau (đợt 3) |
| Chất lượng dữ liệu | Hỗ trợ | [PH-08 Chất lượng dữ liệu](bc/PH08-chat-luong-du-lieu.md) | Đo và báo cáo chất lượng tài sản dữ liệu |
| Bảo vệ dữ liệu cá nhân | Hỗ trợ | [PH-09 Quyền riêng tư](bc/PH09-quyen-rieng-tu.md) | Phân loại, mục đích, che dữ liệu, sự đồng ý theo Luật BVDLCN 91/2025; chính sách được bên khác thực thi |
| Quy trình liên thông | Hỗ trợ | [PH-11 Quy trình liên thông](bc/PH11-quy-trinh.md) | BPMN có người duyệt, dùng lại cho nhiều phân hệ |
| Trải nghiệm nhà phát triển | Hỗ trợ | [PH-15 Cổng nhà phát triển](bc/PH15-cong-nha-phat-trien.md) | Tài liệu, thử API, tự lấy thông tin xác thực; mô hình đọc của PH-02 |
| Chỉ tiêu và kiến trúc | Hỗ trợ | [PH-16 Báo cáo chỉ tiêu](bc/PH16-bao-cao-chi-tieu.md) | Tổng hợp KPI chuyển đổi số từ sự kiện của phân hệ khác |
| Trợ lý thông minh | Hỗ trợ | [PH-17 Trợ lý AI](bc/PH17-tro-ly-ai.md) | Tìm dịch vụ, gợi ý ánh xạ, giải thích sự cố; có thể tắt theo tỉnh |
| Vận hành | Hỗ trợ | [PH-18 Vận hành và xử lý lỗi](bc/PH18-van-hanh.md) | DLQ, xử lý lại, tham số, thông báo, công cụ di trú |
| Thanh toán | Hỗ trợ | [PH-19 Thanh toán](bc/PH19-thanh-toan.md) | Trung gian thanh toán thay PayGov cũ; tách DU và cụm CSDL vì rủi ro tài chính |
| Quản trị tenant | Hỗ trợ | [PH-20 Quản trị tenant](bc/PH20-quan-tri-tenant.md) | Khởi tạo tỉnh, mô-đun, hạn mức, sáp nhập; nguồn của DD-01 |
| Định danh và phân quyền | Chung | [PH-12 Định danh và phân quyền](bc/PH12-dinh-danh-phan-quyen.md) | Keycloak và OPA làm phần nặng (ADR-006); Datahub chỉ viết mô hình vai trò, phân tách nhiệm vụ, chứng nhận lại |
| Giám sát và kiểm toán | Chung | [PH-13 Giám sát và kiểm toán](bc/PH13-giam-sat-kiem-toan.md) | Bộ LGTM làm giám sát; Datahub viết chuỗi kiểm toán ký số, WORM, đối soát |

: Miền con, phân loại và bounded context

**Hệ quả cho đầu tư.** Miền lõi nhận người giỏi nhất, mô hình miền giàu hành vi (aggregate có phương thức nghiệp vụ, không chỉ getter, setter, D04-01 CC-JPA-02) và kiểm thử aggregate dày. Miền hỗ trợ có thể dùng mô hình đơn giản hơn (CRUD có kiểm tra) ở phần không có bất biến phức tạp. Miền chung ưu tiên cấu hình sản phẩm sẵn, mã tự viết chỉ ở phần nghiệp vụ riêng của Datahub.

## 3. Nhóm miền theo DFD

Sáu nhóm của [D02-06 §4.1](../../datahub-docs/02-yeu-cau/D02-06-dfd-phan-loai-du-lieu.md) gom bounded context theo dòng dữ liệu, hữu ích khi xét phân loại dữ liệu và vùng mạng.

```mermaid
flowchart TB
  subgraph N1["1.0 Kết nối và API"]
    B01["PH-01 Kết nạp"]
    B02["PH-02 Danh mục dịch vụ"]
    B03["PH-03 Cổng API"]
    B15["PH-15 Cổng NPT"]
  end
  subgraph N2["2.0 Tích hợp và sự kiện"]
    B04["PH-04 Tích hợp"]
    B05["PH-05 Bộ điều hợp"]
    B10["PH-10 Sự kiện"]
    B14["PH-14 Kết nối QG"]
  end
  subgraph N3["3.0 Dữ liệu dùng chung"]
    B06["PH-06 Dữ liệu chủ"]
    B07["PH-07 Danh mục"]
    B08["PH-08 Chất lượng"]
    B09["PH-09 Riêng tư"]
  end
  subgraph N4["4.0 Nền tảng và vận hành"]
    B11["PH-11 Quy trình"]
    B12["PH-12 IAM"]
    B13["PH-13 Giám sát"]
    B16["PH-16 Chỉ tiêu"]
    B18["PH-18 Vận hành"]
    B20["PH-20 Tenant"]
  end
  subgraph N5["5.0 Thanh toán"]
    B19["PH-19 Thanh toán"]
  end
  subgraph N6["6.0 Trợ lý AI"]
    B17["PH-17 Trợ lý AI"]
  end
  N1 -->|lượt gọi đã xác thực| N2
  N2 -->|tra cứu danh mục| N3
  N3 -->|chính sách che, mục đích| N2
  N4 -->|vai trò, chính sách, tenant| N1
  N2 -->|bản tin lỗi| N4
  N5 -->|sự kiện giao dịch| N4
  N3 -->|sự kiện đã che| N6
```

Hình rút gọn từ DFD mức 1: nhóm 4.0 là nền cho mọi nhóm (tenant, quyền, kiểm toán, DLQ), nhóm 3.0 cung cấp dữ liệu tham chiếu và chính sách cho nhóm 2.0, còn nhóm 1.0 là cửa vào của HTTT.

## 4. Đơn vị triển khai và bounded context

Một bounded context không bắt buộc là một dịch vụ riêng. Datahub gom bounded context vào tám DU (ADR-001, SAD §4.2). Trong một DU, mỗi bounded context là một **module Spring Modulith** có package `vn.datahub.{du}.{module}` với ba phần công khai `api`, `events` và phần ẩn `internal` (D04-01 CC-MOD-01, CC-MOD-02). Module khác chỉ được dùng `api` và `events`, ArchUnit và Modulith kiểm trong CI. Nhờ vậy tách một bounded context ra DU riêng sau này không đổi hợp đồng (SAD §4.2).

| DU | Bounded context | Ghi chú |
|---|---|---|
| `dh-connect` | PH-01, PH-02, phần điều khiển của PH-03, phần API của PH-15 | Cửa vào HTTT |
| `apisix` | Phần thực thi của PH-03 | Data plane, cấu hình sinh từ `dh-connect` |
| `dh-integration` | PH-04, PH-05, phần điều khiển của PH-10, PH-14 | Control plane tích hợp |
| `dh-runtime` | Luồng Camel của PH-04, PH-05, PH-14, cổng sự kiện PH-10 | Camel Quarkus, scale theo lưu lượng |
| `dh-data` | PH-06, PH-07, PH-08, PH-09 | Lớp dữ liệu dùng chung |
| `dh-platform` | PH-11, phần nghiệp vụ của PH-12, PH-13, PH-16, PH-18, PH-20 | Nền tảng |
| `dh-portal` | Giao diện PH-15 | |
| `dh-payment` | PH-19 | Cụm `pg-payment` riêng, tầng phục hồi `TPH-0` |
| `dh-assist` | PH-17 | Tắt được hoàn toàn theo tỉnh |

: Bounded context trong tám đơn vị triển khai
