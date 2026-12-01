# Luồng end-to-end

Một luồng là một hành trình nghiệp vụ đi qua nhiều bounded context. Trang luồng là **hợp đồng hành vi giữa các đội**: ai làm bước nào, qua API hay sự kiện nào, bất biến nào phải giữ xuyên ngữ cảnh, hỏng giữa chừng thì bù trừ ra sao và kiểm thử thế nào. Mỗi trang theo [khuôn K-LUONG](../khuon/K-LUONG.md).

## Danh sách

| Mã | Luồng | Kiểu phối hợp | Nguồn chính | Phase |
|---|---|---|---|---|
| L01 | [Khởi tạo tenant tỉnh](L01-khoi-tao-tenant.md) | Saga điều phối ở PH-20, phân hệ phản ứng sự kiện | FRS, SDD PH-20, D03-10 | PD1 |
| L02 | [Kết nạp HTTT thành viên](L02-ket-nap-httt.md) | Saga điều phối ở PH-01 có bước người duyệt | D02-06 §6.7, SAD §7.3 | PD2 |
| L03 | [Công bố dịch vụ và đăng ký sử dụng API](L03-cong-bo-va-dang-ky-api.md) | Lệnh và sự kiện | FRS PH-02, PH-03 | PD2 |
| L04 | [Tra cứu đồng bộ giữa hai HTTT qua cổng](L04-tra-cuu-dong-bo-qua-cong.md) | Yêu cầu và phản hồi đồng bộ | D02-06 §6.1, SAD §7.4.1 | PD2 |
| L05 | [Tra cứu CSDL quốc gia](L05-tra-cuu-csdl-quoc-gia.md) | Đồng bộ qua lớp chống hỏng | D02-06 §6.2 | PD3 |
| L06 | [Thiết kế, duyệt và phát hành luồng tích hợp](L06-thiet-ke-phat-hanh-luong.md) | Lệnh, quy trình duyệt, lệnh xuống runtime | SAD §7.4.2 | PD2 |
| L07 | [Phát và nhận sự kiện](L07-phat-nhan-su-kien.md) | Choreography qua Kafka | D02-06 §6.3, SAD §7.4.3 | PD3 |
| L08 | [Quản lý và đồng bộ danh mục dùng chung](L08-dong-bo-danh-muc.md) | Lệnh có duyệt, sự kiện công bố | D02-06 §6.4 | PD3 |
| L09 | [Dữ liệu chủ và chất lượng dữ liệu](L09-du-lieu-chu-va-chat-luong.md) | Xử lý lô, sự kiện | FRS PH-06, PH-08 | PD5 |
| L10 | [Thanh toán và đối soát](L10-thanh-toan-doi-soat.md) | Đồng bộ, callback, đối soát lô | D02-06 §6.5 | PD4 |
| L11 | [Xử lý bản tin lỗi](L11-xu-ly-ban-tin-loi.md) | DLQ, xử lý lại có kiểm soát | D02-06 §6.6 | PD3 |
| L12 | [Yêu cầu của chủ thể dữ liệu](L12-yeu-cau-chu-the-du-lieu.md) | Quy trình có hạn, nhiều bên | FRS PH-09 | PD4 |
| L13 | [Di trú từ hệ cũ](L13-di-tru-he-cu.md) | Chạy song song, thay dần | D02-06 §6.8 | PD3, PD6 |
| L14 | [Báo cáo chỉ tiêu](L14-bao-cao-chi-tieu.md) | Thu sự kiện, tổng hợp định kỳ | FRS PH-16 | PD5 |

: Mười bốn luồng end-to-end

## Quy tắc chung của mọi luồng

1. **Tenant đi theo token, không theo tham số.** Mỗi bước kiểm tenant của ngữ cảnh xác thực; sự kiện mang `ce_dhtenant`.
2. **Không ghi chéo CSDL.** Mỗi bước chỉ đổi aggregate của bounded context mình; phần còn lại qua API hoặc sự kiện (SAD §7.3).
3. **Mỗi bước ghi kiểm toán** qua outbox tới PH-13.
4. **Lỗi không mất.** Bản tin không xử lý được vào DLQ `{tenant}.ops.dlq.v1` và đi theo [L11](L11-xu-ly-ban-tin-loi.md).
5. **Bước người duyệt** đi qua PH-11 hoặc trạng thái chờ duyệt trong aggregate, có hạn xử lý.
6. **Truy vết** `traceparent` xuyên suốt, để PH-13 dựng lại toàn luồng.
