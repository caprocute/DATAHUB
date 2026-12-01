# Khuôn trang luồng end-to-end (K-LUONG)

Khuôn cho trang `02-luong/Lnn-{slug}.md`. Một luồng là một hành trình nghiệp vụ đi qua nhiều bounded context. Mục đích: mọi đội hiểu giống nhau ai làm bước nào, qua hợp đồng nào, bất biến nào phải giữ xuyên ngữ cảnh và kiểm thử ra sao. Quy tắc viết như [K-BC](K-BC.md) (mã có sẵn, Gherkin tiếng Việt, không `;` trong sequence, liên kết tương đối tính từ `datahub-wiki/02-luong/`). Độ dài mục tiêu 200 đến 380 dòng.

## Cấu trúc bắt buộc

```markdown
---
trang: luong/Lnn
ten: <Tên luồng>
phan_he: <PH-xx, PH-yy…>
nguon: <D02-06 §6.x, SAD §7.4.x, FRS, SDD đã đọc>
cap_nhat: 2026-12-01
---

# Lnn · <Tên luồng>

> Trang điều hướng. Nguồn sự thật: … Khi lệch, tài liệu gốc đúng.

## 1. Mục tiêu và phạm vi
Kích hoạt, kết quả mong đợi, tác nhân (vai ROLE-*), bounded context tham gia (link trang bc), đợt phát hành, yêu cầu phi chức năng then chốt (NFR).

## 2. Sơ đồ trình tự
Mermaid sequenceDiagram. Participant là bounded context hoặc hệ ngoài. Nhãn thông điệp ghi mã API/EVT. Một câu thuyết minh sau sơ đồ.

## 3. Các bước
Bảng: Bước | BC | Lệnh hoặc sự kiện (mã) | Dữ liệu chính | Bất biến (BR) | Lỗi và cách xử lý (ERR).

## 4. Nhất quán, bù trừ và thời gian
Saga hay choreography, outbox, idempotency, thứ tự, hết hạn, bước bù trừ cho từng điểm hỏng.

## 5. Ranh giới tenant và an toàn thông tin
Tenant lấy từ đâu, kiểm cách ly ở bước nào, nhóm dữ liệu (D02-06), biện pháp SEC áp dụng, ghi kiểm toán.

## 6. Kịch bản chấp nhận
4–7 kịch bản Gherkin tiếng Việt end-to-end: đường chính, lỗi nghiệp vụ, hỏng giữa chừng và bù trừ, cách ly tenant. Tag `@Lnn` và mã FR/BR.

## 7. Kiểm thử hợp đồng của luồng
Bảng: Cặp (bên dùng → bên cung cấp) | Hợp đồng (tệp, mã) | Công cụ | Ai giữ.

## 8. Nguồn và trang liên quan
Danh sách link tài liệu gốc và trang bc.
```
