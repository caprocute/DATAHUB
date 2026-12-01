# Khuôn trang bounded context (K-BC)

Khuôn cho 20 trang `01-mien/bc/PHnn-{slug}.md`. Mỗi trang là **lớp điều hướng cho lập trình viên**: tóm mô hình miền của một phân hệ theo Domain-Driven Design và chỉ tới nguồn sự thật. Trang không định nghĩa mã mới, không chép lại hợp đồng. Khi lệch với tài liệu gốc trong `datahub-docs/`, tài liệu gốc đúng.

## Quy tắc viết

1. Tiếng Việt có dấu, câu đầy đủ, ngắn. Tên trong mã (lớp, bảng, trường, topic) để trong dấu `code`.
2. Chỉ dùng mã đã có trong `datahub-docs/` (FR, BR, API, EVT, ERR, EN, ADR, SEC, PERM, TS, TC, UI, DD, TK…). Script `tools/kiem_tra_wiki.py` báo "mã lạ" nếu dùng mã không có.
3. Không liệt kê hết mọi API: bảng lệnh chọn 10 đến 20 lệnh đổi trạng thái aggregate; danh mục đầy đủ ở `03-hop-dong/02-danh-muc-openapi.md`.
4. Mermaid: `stateDiagram-v2` cho vòng đời; mỗi sơ đồ có một câu thuyết minh ngay sau. Không dùng `;` trong thông điệp sequence.
5. Liên kết tương đối, tính từ `datahub-wiki/01-mien/bc/` (ví dụ `../../../datahub-docs/03-thiet-ke/api/ph07/openapi-rdm.yaml`).
6. Gherkin tiếng Việt (`# language: vi`, `Tính năng`, `Kịch bản`, `Biết`, `Khi`, `Thì`, `Và`), dữ liệu ví dụ là giả lập, tenant mẫu `T68`, tenant kiểm thử `T90…T99`.
7. Thiếu thông tin thì ghi "Giả định wiki:" kèm cơ sở, không bịa mã.
8. Độ dài mục tiêu 250 đến 450 dòng.

## Cấu trúc bắt buộc

```markdown
---
trang: bc/PHnn
ten: <Tên phân hệ>
phan_he: PH-nn
ngu_canh: <tên ngắn tiếng Anh của bounded context, ví dụ ReferenceData>
nguon: <FRS, SDD, CSDL, D03-04 và tệp hợp đồng đã đọc>
cap_nhat: 2026-12-01
---

# PH-nn · <Tên> (bounded context `<Tên>`)

> Trang điều hướng. Nguồn sự thật: [FRS](...) · [SDD](...) · [CSDL](...) · [API](...) · [OpenAPI](...) · [AsyncAPI](...). Khi lệch, tài liệu gốc đúng.

## 1. Tóm tắt
Sứ mệnh 2–3 câu. Bảng một dòng: Miền con (Lõi / Hỗ trợ / Chung) · Nhóm DFD (1.0…6.0) · DU · Module Modulith / package `vn.datahub.{du}.{module}` · Schema · Nhóm REST `/api/{nhóm}/v1` · Miền topic · Đợt.

## 2. Ngôn ngữ chung
Bảng 8–15 thuật ngữ: Thuật ngữ | Tên trong mã | Nghĩa trong ngữ cảnh này | Không nhầm với.

## 3. Mô hình miền
### 3.1. Aggregate
Bảng: Aggregate (gốc) | Thực thể, value object bên trong (mã EN) | Bất biến (mã BR) | Ranh giới nhất quán, khóa đồng thời (`version`, `If-Match`).
Sơ đồ classDiagram hoặc flowchart nhỏ cho quan hệ aggregate (tham chiếu chéo aggregate bằng ID, không bằng đối tượng).
### 3.2. Vòng đời
stateDiagram-v2 cho aggregate chính (rút từ SDD, ghi mục nguồn).
### 3.3. Value object và kiểu chuẩn
Các VO quan trọng (mã, khoảng thời gian, tiền, phân loại dữ liệu…) và kiểu chuẩn T-* của D00-01 §5.

## 4. Hành vi
### 4.1. Lệnh
Bảng: Lệnh | API | Aggregate | Bất biến kiểm tra | Sự kiện phát | Lỗi chính (ERR).
### 4.2. Truy vấn và mô hình đọc
Đoạn ngắn: các mô hình đọc, bản sao chỉ đọc giữ từ sự kiện của BC khác, bộ đệm.
### 4.3. Sự kiện miền
Bảng: EVT | Topic | Phát khi | Khóa phân vùng | Bên nghe (PH).
### 4.4. Chính sách phản ứng
Bảng: Khi nghe (EVT của BC khác) | Thì làm (lệnh nội bộ) | Ghi chú (chống trùng `ce_id`, thứ tự).

## 5. Quan hệ ngữ cảnh
Bảng: BC liên quan | Hướng (thượng nguồn / hạ nguồn) | Kiểu quan hệ DDD (Open Host Service + Published Language, Customer–Supplier, Conformist, Anticorruption Layer, Shared Kernel, Separate Ways) | Qua (mã API/EVT) | Ghi chú.
Kèm liên kết về [bản đồ ngữ cảnh](../02-ban-do-ngu-canh.md).

## 6. Hợp đồng
Danh sách tệp hợp đồng, máy chủ/đường gốc, dải ERR, quy tắc riêng (idempotency, If-Match, webhook, phân trang con trỏ). Chỉ dẫn link, không chép schema.

## 7. Kiểm thử hướng miền
### 7.1. Đặc tả aggregate
4–6 kịch bản Gherkin tiếng Việt ở mức aggregate (Biết trạng thái / sự kiện trước → Khi lệnh → Thì sự kiện phát hoặc lỗi), mỗi kịch bản có tag mã BR/FR.
### 7.2. Kiểm thử hợp đồng
Bảng: Cặp (bên dùng → bên cung cấp) | Kiểu (Pact HTTP, Pact message, Apicurio BACKWARD, Microcks) | Điều kiện đạt.
### 7.3. Kịch bản sẵn có
Link thư mục Gherkin của phân hệ, số TS, TS tiêu biểu.

## 8. Bắt đầu phát triển
Cấu trúc module gợi ý (domain, application, api, infra), ADR liên quan, lane và task đầu tiên trong D04-03 (mã TK-*), cổng CI áp dụng.

## 9. Giả định và điểm cần đồng bộ
Các "Giả định wiki" đã dùng và điểm lệch phát hiện giữa các tài liệu gốc (ghi mã tài liệu, mục).
```
