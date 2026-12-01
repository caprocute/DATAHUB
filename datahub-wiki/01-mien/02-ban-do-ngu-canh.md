# Bản đồ ngữ cảnh

Bản đồ ngữ cảnh (context map) cho biết các bounded context phụ thuộc nhau ra sao: ai là **thượng nguồn** (quyết định mô hình, hợp đồng), ai là **hạ nguồn** (chịu ảnh hưởng khi thượng nguồn đổi), và hai bên hợp tác theo kiểu nào. Đây là bản đồ để quyết định đặt lớp chống hỏng ở đâu, ai phải viết kiểm thử hợp đồng Pact cho ai, và thay đổi hợp đồng nào cần báo bên nào.

Trang có hai phần. Mục 1 đến 3 viết tay, là quan hệ đã đối chiếu với SAD và SDD. Mục 4 sinh tự động bằng script từ tham chiếu chéo mã API, EVT trong tài liệu, dùng để phát hiện phụ thuộc bị sót.

## 1. Kiểu quan hệ dùng ở Datahub

| Kiểu | Khi nào dùng ở Datahub | Hệ quả cho mã và kiểm thử |
|---|---|---|
| Open Host Service + Published Language (OHS/PL) | Thượng nguồn phục vụ nhiều bên dùng bằng một hợp đồng công bố (OpenAPI, AsyncAPI, CloudEvents) | Thượng nguồn giữ tương thích ngược (oasdiff, Apicurio BACKWARD), bên dùng không cần thương lượng riêng |
| Customer–Supplier | Hạ nguồn có nhu cầu riêng mà thượng nguồn cam kết đáp ứng | Bên dùng viết kỳ vọng Pact, bên cung cấp chạy kiểm chứng và `can-i-deploy` trước khi triển khai |
| Conformist | Hạ nguồn chấp nhận nguyên mô hình thượng nguồn | Dùng thẳng kiểu sinh từ hợp đồng, không tầng dịch |
| Anticorruption Layer (ACL) | Thượng nguồn là hệ ngoài hoặc hệ cũ có mô hình khác (NDXP, CSDL quốc gia, PayGov, hệ cũ) | Lớp dịch riêng trong bounded context; kiểm thử bằng giả lập Microcks, WireMock sinh từ đặc tả bên ngoài |
| Shared Kernel | Mô hình dùng chung có kiểm soát: thực thể DD-01…DD-14 và nhân `dh-kernel-*` | Đổi phải có duyệt kiến trúc, mọi bên dùng chạy lại kiểm thử |
| Separate Ways | Hai ngữ cảnh trùng từ nhưng không cần tích hợp (ví dụ danh mục dịch vụ PH-02 và danh mục dùng chung PH-07) | Không chia sẻ mã hay bảng; đặt tên rõ để không nhầm |

: Kiểu quan hệ DDD và hệ quả kiểm thử ở Datahub

## 2. Sơ đồ tổng quát

```mermaid
flowchart LR
  subgraph NEN["Nền tảng, thượng nguồn của mọi phân hệ"]
    T20["PH-20 Tenant<br/>OHS/PL platform.tenant.*"]
    I12["PH-12 IAM<br/>OHS token, chính sách"]
    O18["PH-18 Vận hành<br/>OHS tham số, DLQ, thông báo"]
  end
  subgraph NGOAI["Hệ ngoài"]
    NDXP["NDXP, CSDL quốc gia"]
    PG["PayGov, kênh thanh toán"]
    CU["Hệ cũ LGSP"]
  end
  C01["PH-01 Kết nạp"] -->|"EVT-01-03 OHS/PL"| C02["PH-02 Danh mục DV"]
  C01 -->|"EVT-01-03, EVT-01-05"| C03["PH-03 Cổng"]
  C01 -->|"EVT-01-03"| C10["PH-10 Sự kiện"]
  C01 -->|"EVT-01-03"| C04["PH-04 Tích hợp"]
  C01 -->|"saga: tạo client"| I12
  C02 -->|"API, gói, đăng ký C/S"| C03
  C02 -->|"sự kiện công bố, Conformist"| C15["PH-15 Cổng NPT"]
  C05["PH-05 Bộ điều hợp"] -->|"kết nối, Kamelet C/S"| C04
  C14["PH-14 Kết nối QG"] -->|"ACL"| NDXP
  C14 -->|"danh mục quốc gia C/S"| C07["PH-07 Danh mục DC"]
  C07 -->|"EVT-07-* OHS/PL"| C08["PH-08 Chất lượng"]
  C06["PH-06 Dữ liệu chủ"] -->|"sự kiện bản ghi vàng"| C08
  C09["PH-09 Riêng tư"] -->|"chính sách che, mục đích OHS"| C04
  C09 -->|"OHS"| C14
  C09 -->|"OHS"| C17["PH-17 Trợ lý AI"]
  C11["PH-11 Quy trình"] -.->|"việc đã duyệt, đợt 2"| C04
  C19["PH-19 Thanh toán"] -->|"ACL"| PG
  C18M["PH-18 công cụ di trú"] -->|"ACL"| CU
  C04 -->|"bản tin lỗi, Conformist"| O18
  ALL["mọi phân hệ"] -->|"kiểm toán PL"| A13["PH-13 Giám sát kiểm toán"]
  ALL -->|"sự kiện nghiệp vụ, Conformist"| K16["PH-16 Chỉ tiêu"]
```

Hình chỉ vẽ quan hệ chính; ba phân hệ nền (PH-20, PH-12, PH-18) là thượng nguồn của mọi phân hệ nên không vẽ từng cạnh. Hai phân hệ PH-13 và PH-16 là hạ nguồn của gần như mọi phân hệ: chúng đặt ngôn ngữ công bố (định dạng sự kiện kiểm toán, hợp đồng nguồn chỉ tiêu `kpi_source_contract`) để bên phát tuân theo.

## 3. Quan hệ đã đối chiếu

| Thượng nguồn | Hạ nguồn | Kiểu | Qua | Ghi chú |
|---|---|---|---|---|
| PH-20 | Mọi phân hệ | OHS/PL, hạ nguồn Conformist | `platform.tenant.created.v1`, `platform.tenant.module-enabled.v1` (EVT-20-07) | Mỗi phân hệ tự chuẩn bị dữ liệu nền khi được bật cho tenant ([L01](../02-luong/L01-khoi-tao-tenant.md)) |
| PH-12 | Mọi phân hệ | OHS, Conformist | JWT (claim tenant, `perms`), gói chính sách OPA | Mọi API kiểm `PERM-{PH}-*`; không phân hệ nào tự quản mật khẩu |
| PH-18 | Mọi phân hệ | OHS | Kho tham số (ADR-180), DLQ `{tenant}.ops.dlq.v1`, thông báo DD-13 | Bộ đệm tham số tối đa 60 giây |
| Mọi phân hệ | PH-13 | PL do PH-13 đặt, bên phát Conformist | Sự kiện kiểm toán qua outbox | Chuỗi băm, ký số, WORM 5 năm |
| PH-01 | PH-02, PH-03, PH-04, PH-05, PH-10, PH-13 | OHS/PL | EVT-01-03 trạng thái HTTT, EVT-01-04 thay đổi thuộc tính | Bên nhận giữ bản sao chỉ đọc, có hiệu lực ≤ 60 giây (NFR-01-008) |
| PH-01 | PH-12, PH-03 | PH-01 là khách hàng (Customer–Supplier) | API tạo client, consumer trong saga kết nạp | Saga có bù trừ, trạng thái ở `provisioning_saga` ([L02](../02-luong/L02-ket-nap-httt.md)) |
| PH-02 | PH-03 | Customer–Supplier, PH-02 thượng nguồn | API đã công bố, gói, đăng ký sử dụng | PH-03 dịch thành route, consumer, plugin APISIX ([L03](../02-luong/L03-cong-bo-va-dang-ky-api.md)) |
| PH-02 | PH-15 | OHS/PL, PH-15 Conformist | Sự kiện công bố API, phiên bản, gói | PH-15 là mô hình đọc cho nhà phát triển |
| PH-05 | PH-04 | Customer–Supplier | Kết nối, Kamelet được duyệt | Luồng chỉ ra ngoài qua Kamelet đã duyệt (D04-01 CC-CAMEL-07) |
| PH-11 | PH-04, PH-01 | OHS | Khởi động quy trình, sự kiện việc đã quyết | Chỉ từ đợt 2. MVP: PH-01 tự điều phối duyệt bằng máy trạng thái (Q01-14), PH-04 duyệt bốn mắt bằng dịch vụ duyệt của mình; xem [L02](../02-luong/L02-ket-nap-httt.md), [L06](../02-luong/L06-thiet-ke-phat-hanh-luong.md) |
| PH-09 | PH-04, PH-14, PH-17, PH-08 | OHS, bên dùng Conformist | Chính sách che, mục đích khai thác, nhãn phân loại | Bên dùng thực thi chính sách, PH-09 không nằm trên đường dữ liệu |
| NDXP, CSDL quốc gia | PH-14 | ACL | SOAP, REST của bên ngoài | Giả lập Microcks trong CI ([L05](../02-luong/L05-tra-cuu-csdl-quoc-gia.md)) |
| PH-14 | PH-07, PH-03, PH-05 | Customer–Supplier | Dịch vụ quốc gia đóng gói lại | PH-07 đồng bộ danh mục quốc gia qua PH-14 ([L08](../02-luong/L08-dong-bo-danh-muc.md)) |
| PH-07 | PH-08, PH-16, HTTT | OHS/PL | EVT-07-* | Sự kiện không mang dữ liệu bản ghi; HTTT lấy dữ liệu qua API |
| PH-06 | PH-08 | OHS/PL | Sự kiện bản ghi vàng | PH-08 đo chất lượng dữ liệu chủ |
| PayGov, kênh thanh toán | PH-19 | ACL | Callback ký số, tệp đối soát | `openapi-payment-callback.yaml` ([L10](../02-luong/L10-thanh-toan-doi-soat.md)) |
| Hệ cũ LGSP | PH-18, PH-01, PH-02, PH-07, PH-10 | ACL | Công cụ di trú, bảng ánh xạ `LGC-*` | Chạy song song, thay dần ([L13](../02-luong/L13-di-tru-he-cu.md)) |
| Nhiều phân hệ | PH-16 | PL do PH-16 đặt (`kpi_source_contract`), bên phát Conformist | Sự kiện nghiệp vụ | ([L14](../02-luong/L14-bao-cao-chi-tieu.md)) |
| PH-02 | PH-07 | Separate Ways | — | Cùng từ "danh mục", khác mô hình |

: Quan hệ giữa bounded context đã đối chiếu với SAD, SDD và D03-04

## 4. Phụ thuộc phát hiện bằng script

Khối dưới sinh bằng `tools/sinh_wiki.py`: một cạnh "PH-a → PH-b" nghĩa là tài liệu của PH-b nhắc từ hai mã API hoặc EVT trở lên của PH-a, tức PH-b nhiều khả năng gọi API hoặc nghe sự kiện của PH-a. Cạnh có ở đây mà không có ở mục 3 là ứng viên bị sót, cần kiểm tra khi viết trang bounded context; một số cạnh là nhắc để so sánh hoặc tham chiếu ngược, không phải phụ thuộc thật.

<!-- sinh:ban-do:bat-dau (sinh bằng datahub-wiki/tools/sinh_wiki.py, không sửa tay) -->
```mermaid
flowchart LR
  subgraph G0["1.0 Kết nối và API"]
    P01["PH-01"]
    P02["PH-02"]
    P03["PH-03"]
    P15["PH-15"]
  end
  subgraph G1["2.0 Tích hợp và sự kiện"]
    P04["PH-04"]
    P05["PH-05"]
    P10["PH-10"]
    P14["PH-14"]
  end
  subgraph G2["3.0 Dữ liệu dùng chung"]
    P06["PH-06"]
    P07["PH-07"]
    P08["PH-08"]
    P09["PH-09"]
  end
  subgraph G3["4.0 Nền tảng và vận hành"]
    P11["PH-11"]
    P12["PH-12"]
    P13["PH-13"]
    P16["PH-16"]
    P18["PH-18"]
    P20["PH-20"]
  end
  subgraph G4["5.0 Thanh toán"]
    P19["PH-19"]
  end
  subgraph G5["6.0 Trợ lý AI"]
    P17["PH-17"]
  end
  P11 -->|2| P01
  P12 -->|5| P01
  P01 -->|3| P02
  P03 -->|4| P02
  P04 -->|3| P02
  P10 -->|3| P02
  P02 -->|2| P03
  P14 -->|2| P03
  P01 -->|5| P04
  P05 -->|2| P04
  P09 -->|3| P04
  P11 -->|3| P04
  P18 -->|2| P04
  P01 -->|4| P05
  P06 -->|2| P05
  P14 -->|2| P05
  P14 -->|5| P07
  P06 -->|6| P08
  P07 -->|3| P08
  P01 -->|3| P10
  P04 -->|2| P10
  P20 -->|3| P10
  P17 -->|2| P11
  P20 -->|3| P12
  P01 -->|3| P13
  P12 -->|2| P13
  P14 -->|2| P13
  P05 -->|2| P14
  P09 -->|4| P14
  P16 -->|2| P14
  P01 -->|2| P15
  P02 -->|13| P15
  P02 -->|5| P16
  P04 -->|3| P16
  P05 -->|2| P16
  P07 -->|2| P16
  P08 -->|2| P16
  P10 -->|3| P16
  P14 -->|3| P16
  P09 -->|6| P17
  P18 -->|3| P17
  P01 -->|8| P18
  P02 -->|7| P18
  P04 -->|6| P18
  P08 -->|2| P18
  P09 -->|6| P18
  P10 -->|16| P18
  P12 -->|2| P18
  P13 -->|12| P18
  P16 -->|6| P18
  P19 -->|3| P18
  P20 -->|2| P18
  P03 -->|2| P20
  P07 -->|2| P20
  P09 -->|4| P20
  P12 -->|10| P20
  P13 -->|3| P20
  P18 -->|6| P20
```

| Thượng nguồn | Hạ nguồn | Số mã API, EVT được nhắc | Ví dụ |
|---|---|---|---|
| PH-10 | PH-18 | 16 | API-10-060, API-10-061, API-10-062, API-10-063 |
| PH-02 | PH-15 | 13 | API-02-006, API-02-058, API-02-081, EVT-02-01 |
| PH-13 | PH-18 | 12 | API-13-069, EVT-13-01, EVT-13-02, EVT-13-03 |
| PH-12 | PH-20 | 10 | API-12-003, API-12-045, API-12-046, API-12-080 |
| PH-01 | PH-18 | 8 | API-01-080, EVT-01-01, EVT-01-02, EVT-01-05 |
| PH-02 | PH-18 | 7 | EVT-02-04, EVT-02-06, EVT-02-07, EVT-02-09 |
| PH-04 | PH-18 | 6 | EVT-04-01, EVT-04-03, EVT-04-04, EVT-04-05 |
| PH-06 | PH-08 | 6 | API-06-126, EVT-06-01, EVT-06-02, EVT-06-03 |
| PH-09 | PH-17 | 6 | API-09-137, API-09-231, API-09-232, EVT-09-01 |
| PH-09 | PH-18 | 6 | EVT-09-13, EVT-09-14, EVT-09-16, EVT-09-19 |
| PH-16 | PH-18 | 6 | EVT-16-03, EVT-16-04, EVT-16-05, EVT-16-07 |
| PH-18 | PH-20 | 6 | API-18-030, API-18-150, API-18-152, EVT-18-01 |
| PH-01 | PH-04 | 5 | API-01-063, API-01-064, EVT-01-03, EVT-01-04 |
| PH-02 | PH-16 | 5 | API-02-079, API-02-097, EVT-02-05, EVT-02-06 |
| PH-12 | PH-01 | 5 | API-12-058, API-12-059, API-12-060, API-12-064 |
| PH-14 | PH-07 | 5 | API-14-079, API-14-080, API-14-081, API-14-082 |
| PH-01 | PH-05 | 4 | API-01-063, API-01-064, EVT-01-03, EVT-01-04 |
| PH-03 | PH-02 | 4 | EVT-03-01, EVT-03-03, EVT-03-07, EVT-03-12 |
| PH-09 | PH-14 | 4 | API-09-227, API-09-231, API-09-237, EVT-09-07 |
| PH-09 | PH-20 | 4 | API-09-159, API-09-160, API-09-161, EVT-09-21 |
| PH-01 | PH-02 | 3 | API-01-060, EVT-01-03, EVT-01-11 |
| PH-01 | PH-10 | 3 | API-01-063, EVT-01-03, EVT-01-04 |
| PH-01 | PH-13 | 3 | API-01-089, EVT-01-03, EVT-01-15 |
| PH-04 | PH-02 | 3 | EVT-04-02, EVT-04-04, EVT-04-07 |
| PH-04 | PH-16 | 3 | EVT-04-01, EVT-04-07, EVT-04-09 |
| PH-07 | PH-08 | 3 | EVT-07-03, EVT-07-05, EVT-07-10 |
| PH-09 | PH-04 | 3 | EVT-09-07, EVT-09-08, EVT-09-12 |
| PH-10 | PH-02 | 3 | EVT-10-01, EVT-10-03, EVT-10-04 |
| PH-10 | PH-16 | 3 | EVT-10-01, EVT-10-04, EVT-10-06 |
| PH-11 | PH-04 | 3 | EVT-11-17, EVT-11-18, EVT-11-19 |
| PH-13 | PH-20 | 3 | API-13-072, API-13-073, EVT-13-14 |
| PH-14 | PH-16 | 3 | EVT-14-01, EVT-14-11, EVT-14-12 |
| PH-18 | PH-17 | 3 | API-18-061, API-18-062, EVT-18-11 |
| PH-19 | PH-18 | 3 | EVT-19-01, EVT-19-02, EVT-19-17 |
| PH-20 | PH-10 | 3 | API-20-166, EVT-20-01, EVT-20-04 |
| PH-20 | PH-12 | 3 | API-20-165, EVT-20-04, EVT-20-11 |
| PH-01 | PH-15 | 2 | API-01-063, EVT-01-03 |
| PH-02 | PH-03 | 2 | API-02-080, API-02-082 |
| PH-03 | PH-20 | 2 | EVT-03-10, EVT-03-11 |
| PH-04 | PH-10 | 2 | API-04-016, EVT-04-09 |
| PH-05 | PH-04 | 2 | API-05-014, API-05-031 |
| PH-05 | PH-14 | 2 | API-05-012, API-05-020 |
| PH-05 | PH-16 | 2 | API-05-092, EVT-05-08 |
| PH-06 | PH-05 | 2 | API-06-022, API-06-071 |
| PH-07 | PH-16 | 2 | EVT-07-05, EVT-07-09 |
| PH-07 | PH-20 | 2 | API-07-073, EVT-07-10 |
| PH-08 | PH-16 | 2 | API-08-122, EVT-08-14 |
| PH-08 | PH-18 | 2 | EVT-08-02, EVT-08-03 |
| PH-11 | PH-01 | 2 | API-11-049, EVT-11-05 |
| PH-12 | PH-13 | 2 | API-12-038, EVT-12-01 |
| PH-12 | PH-18 | 2 | API-12-045, API-12-046 |
| PH-14 | PH-03 | 2 | API-14-075, EVT-14-13 |
| PH-14 | PH-05 | 2 | API-14-075, API-14-089 |
| PH-14 | PH-13 | 2 | API-14-058, EVT-14-01 |
| PH-16 | PH-14 | 2 | API-16-124, EVT-16-12 |
| PH-17 | PH-11 | 2 | API-17-190, API-17-191 |
| PH-18 | PH-04 | 2 | API-18-188, EVT-18-09 |
| PH-20 | PH-18 | 2 | API-20-097, API-20-167 |

: Cạnh phụ thuộc phát hiện bằng script (hạ nguồn nhắc mã của thượng nguồn, từ hai mã trở lên)
<!-- sinh:ban-do:ket-thuc -->
