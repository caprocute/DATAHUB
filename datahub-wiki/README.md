# Wiki phát triển Datahub

Wiki này là **cửa vào cho người viết mã và kiểm thử** Datahub (LGSP thế hệ mới, đa tenant, 20 phân hệ PH-01…PH-20). Nó gom bộ tài liệu thiết kế `datahub-docs/` thành ba thứ mà đội phát triển cần để làm cùng một cách:

1. **Mô hình miền theo Domain-Driven Design**: mỗi phân hệ là một bounded context có ngôn ngữ chung, aggregate, bất biến, lệnh và sự kiện miền; bản đồ ngữ cảnh cho biết ai là thượng nguồn của ai.
2. **Luồng end-to-end liên phân hệ**: 14 hành trình nghiệp vụ chính, vẽ bằng sơ đồ trình tự có mã API và EVT, kèm điểm bù trừ và ranh giới tenant, để mọi đội hiểu giống nhau.
3. **Hợp đồng và kiểm thử hướng miền**: OpenAPI 3.1 cho REST, AsyncAPI 3.0 cho sự kiện, kiểm thử hợp đồng (Spectral, oasdiff, Apicurio, Pact, Microcks) và đặc tả Given/When/Then ở mức aggregate và mức luồng.

> **Wiki thống nhất trong một thư mục.** Mọi thứ để phát triển nằm trong `datahub-wiki/`: trang miền, luồng, hợp đồng, kiểm thử viết cho lập trình viên, cùng **bản chép toàn bộ bộ tài liệu thiết kế** ở [`tai-lieu-goc/`](tai-lieu-goc/README.md) (FRS, UC, SDD, CSDL và DDL, API kèm OpenAPI, AsyncAPI, màn hình kèm hi-fi, test case kèm Gherkin, D00–D05). Mọi liên kết chỉ trỏ trong wiki.
>
> **Nguồn sự thật vẫn là `datahub-docs/`.** `tai-lieu-goc/` do `tools/sinh_wiki.py` chép nguyên cấu trúc, không sửa tay; CI báo đỏ khi bản chép lệch nguồn. Wiki không định nghĩa mã mới. Khi trang wiki lệch tài liệu gốc thì tài liệu gốc đúng; chỗ lệch ghi ở mục cuối mỗi trang và ở [sổ điểm cần đồng bộ](00-nhap-mon/04-diem-can-dong-bo.md).

## Bắt đầu từ đâu

| Bạn là | Đọc trước | Rồi |
|---|---|---|
| Lập trình viên mới vào dự án | [Cách dùng wiki](00-nhap-mon/01-cach-dung.md), [Ngôn ngữ chung toàn hệ](00-nhap-mon/02-ngon-ngu-chung.md) | Trang bounded context của phân hệ mình làm |
| Người nhận một task `TK-*` | [Quy trình phát triển](00-nhap-mon/03-quy-trinh-phat-trien.md) | Trang bounded context, rồi gói đặc tả `datahub/spec/PHnn/` |
| Người thiết kế tích hợp giữa phân hệ | [Bản đồ ngữ cảnh](01-mien/02-ban-do-ngu-canh.md), [Luồng end-to-end](02-luong/README.md) | [Nguyên tắc hợp đồng](03-hop-dong/01-nguyen-tac.md) |
| Kiểm thử viên | [Chiến lược kiểm thử hướng miền](04-kiem-thu-mien/01-chien-luoc.md) | [Khuôn đặc tả](04-kiem-thu-mien/02-khuon-mau.md), [Bản đồ kịch bản](04-kiem-thu-mien/03-ban-do-kich-ban.md) |

: Lối đọc theo vai trò

## Cấu trúc

| Phần | Nội dung |
|---|---|
| [00 Nhập môn](00-nhap-mon/01-cach-dung.md) | Cách dùng wiki, ngôn ngữ chung toàn hệ, quy trình từ yêu cầu tới mã, [điểm cần đồng bộ](00-nhap-mon/04-diem-can-dong-bo.md) |
| [01 Miền](01-mien/01-ban-do-mien.md) | Bản đồ miền con, bản đồ ngữ cảnh, 20 trang bounded context trong `01-mien/bc/` |
| [02 Luồng](02-luong/README.md) | 14 luồng end-to-end L01…L14 |
| [03 Hợp đồng](03-hop-dong/01-nguyen-tac.md) | Nguyên tắc, danh mục OpenAPI và sự kiện (sinh tự động), kiểm thử hợp đồng |
| [04 Kiểm thử hướng miền](04-kiem-thu-mien/01-chien-luoc.md) | Chiến lược, khuôn đặc tả, bản đồ kịch bản sẵn có (sinh tự động) |
| [Khuôn](khuon/K-BC.md) | Khuôn trang bounded context và [khuôn trang luồng](khuon/K-LUONG.md) |
| [Tài liệu gốc](tai-lieu-goc/README.md) | Bản chép toàn bộ `datahub-docs/` (sinh, không sửa tay): D00 chung, D01 khởi tạo, D02 yêu cầu, D03 thiết kế (OpenAPI, AsyncAPI ở `03-thiet-ke/api/phNN/`), D04 lập trình, D05 kiểm thử (Gherkin ở `05-kiem-thu/test-case/phNN/gherkin/`) |
| `tools/` | `sinh_wiki.py` chép tài liệu gốc và sinh trang tra cứu, `kiem_tra_wiki.py` soát mã, liên kết (không cho trỏ ra ngoài wiki) |

: Các phần của wiki

## Bounded context

| PH | Bounded context | Miền con | Nhóm DFD | DU |
|---|---|---|---|---|
| 01 | [Kết nạp HTTT](01-mien/bc/PH01-ket-nap-httt.md) | Lõi | 1.0 | `dh-connect` |
| 02 | [Danh mục dịch vụ](01-mien/bc/PH02-danh-muc-dich-vu.md) | Lõi | 1.0 | `dh-connect` |
| 03 | [Cổng API](01-mien/bc/PH03-cong-api.md) | Lõi | 1.0 | `apisix`, `dh-connect` |
| 04 | [Lõi tích hợp và trình thiết kế luồng](01-mien/bc/PH04-tich-hop.md) | Lõi | 2.0 | `dh-integration`, `dh-runtime` |
| 05 | [Bộ điều hợp](01-mien/bc/PH05-bo-dieu-hop.md) | Lõi | 2.0 | `dh-integration`, `dh-runtime` |
| 06 | [Dữ liệu chủ](01-mien/bc/PH06-du-lieu-chu.md) | Hỗ trợ | 3.0 | `dh-data` |
| 07 | [Danh mục dùng chung](01-mien/bc/PH07-danh-muc.md) | Lõi | 3.0 | `dh-data` |
| 08 | [Chất lượng dữ liệu](01-mien/bc/PH08-chat-luong-du-lieu.md) | Hỗ trợ | 3.0 | `dh-data` |
| 09 | [Quyền riêng tư](01-mien/bc/PH09-quyen-rieng-tu.md) | Hỗ trợ | 3.0 | `dh-data` |
| 10 | [Sự kiện](01-mien/bc/PH10-su-kien.md) | Lõi | 2.0 | `dh-integration`, `dh-runtime`, `kafka` |
| 11 | [Quy trình liên thông](01-mien/bc/PH11-quy-trinh.md) | Hỗ trợ | 4.0 | `dh-platform` |
| 12 | [Định danh và phân quyền](01-mien/bc/PH12-dinh-danh-phan-quyen.md) | Chung | 4.0 | `keycloak`, `opa`, `dh-platform` |
| 13 | [Giám sát và kiểm toán](01-mien/bc/PH13-giam-sat-kiem-toan.md) | Chung | 4.0 | `dh-platform`, LGTM |
| 14 | [Kết nối quốc gia](01-mien/bc/PH14-ket-noi-quoc-gia.md) | Lõi | 2.0 | `dh-runtime`, `dh-integration` |
| 15 | [Cổng nhà phát triển](01-mien/bc/PH15-cong-nha-phat-trien.md) | Hỗ trợ | 1.0 | `dh-portal`, `dh-connect` |
| 16 | [Báo cáo chỉ tiêu và sổ kiến trúc](01-mien/bc/PH16-bao-cao-chi-tieu.md) | Hỗ trợ | 4.0 | `dh-platform` |
| 17 | [Trợ lý AI](01-mien/bc/PH17-tro-ly-ai.md) | Hỗ trợ | 6.0 | `dh-assist` |
| 18 | [Vận hành và xử lý lỗi](01-mien/bc/PH18-van-hanh.md) | Hỗ trợ | 4.0 | `dh-platform` |
| 19 | [Thanh toán](01-mien/bc/PH19-thanh-toan.md) | Hỗ trợ | 5.0 | `dh-payment` |
| 20 | [Quản trị tenant](01-mien/bc/PH20-quan-tri-tenant.md) | Hỗ trợ | 4.0 | `dh-platform` |

: Hai mươi bounded context, phân loại miền con và đơn vị triển khai

## Luồng end-to-end

| Mã | Luồng | Phân hệ chính |
|---|---|---|
| L01 | [Khởi tạo tenant tỉnh](02-luong/L01-khoi-tao-tenant.md) | 20, 12, 13, 18, 07, 03 |
| L02 | [Kết nạp HTTT thành viên](02-luong/L02-ket-nap-httt.md) | 01, 11, 12, 03, 10 |
| L03 | [Công bố dịch vụ và đăng ký sử dụng API](02-luong/L03-cong-bo-va-dang-ky-api.md) | 02, 03, 15, 01 |
| L04 | [Tra cứu đồng bộ giữa hai HTTT qua cổng](02-luong/L04-tra-cuu-dong-bo-qua-cong.md) | 03, 04, 12, 09, 13 |
| L05 | [Tra cứu CSDL quốc gia](02-luong/L05-tra-cuu-csdl-quoc-gia.md) | 14, 05, 09, 13 |
| L06 | [Thiết kế, duyệt và phát hành luồng tích hợp](02-luong/L06-thiet-ke-phat-hanh-luong.md) | 04, 05, 11, 18 |
| L07 | [Phát và nhận sự kiện](02-luong/L07-phat-nhan-su-kien.md) | 10, 04, 18, 13 |
| L08 | [Quản lý và đồng bộ danh mục dùng chung](02-luong/L08-dong-bo-danh-muc.md) | 07, 14, 10 |
| L09 | [Dữ liệu chủ và chất lượng dữ liệu](02-luong/L09-du-lieu-chu-va-chat-luong.md) | 06, 08, 07, 09 |
| L10 | [Thanh toán và đối soát](02-luong/L10-thanh-toan-doi-soat.md) | 19, 03, 13, 16 |
| L11 | [Xử lý bản tin lỗi](02-luong/L11-xu-ly-ban-tin-loi.md) | 18, 04, 10, 13 |
| L12 | [Yêu cầu của chủ thể dữ liệu](02-luong/L12-yeu-cau-chu-the-du-lieu.md) | 09, 06, 14, 13 |
| L13 | [Di trú từ hệ cũ](02-luong/L13-di-tru-he-cu.md) | 18, 01, 02, 07, 10 |
| L14 | [Báo cáo chỉ tiêu](02-luong/L14-bao-cao-chi-tieu.md) | 16 và các bên phát sự kiện |

: Mười bốn luồng end-to-end

## Giữ wiki đúng

```bash
python3 datahub-wiki/tools/sinh_wiki.py        # chép lại tai-lieu-goc/; sinh danh mục OpenAPI, sự kiện, kịch bản, bản đồ ngữ cảnh
python3 datahub-wiki/tools/kiem_tra_wiki.py    # soát mã lạ, liên kết hỏng, dấu ';' trong sequence
```

Workflow CI `datahub-wiki` chạy cả hai lệnh (bản `--kiem` cho trang sinh) khi `datahub-wiki/` hoặc hợp đồng trong `datahub-docs/03-thiet-ke/api/` đổi.
