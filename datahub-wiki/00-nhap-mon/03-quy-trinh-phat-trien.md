# Quy trình phát triển: hợp đồng trước, miền ở giữa, kiểm thử dẫn đường

Trang này nối wiki với kế hoạch phát triển [D04-03](../../datahub-docs/04-lap-trinh/D04-03-ke-hoach-phat-trien-theo-lane.md) (phase PD0…PD8, lane, task `TK-*`), quy trình kỹ thuật D04-02 (cổng CI-1…9) và quy ước mã D04-01. Nó trả lời câu hỏi: nhận một tính năng (một FR) thì làm theo thứ tự nào.

## 1. Vòng đời một tính năng

```mermaid
flowchart LR
  A["1 · Hiểu miền<br/>trang bc, trang luồng"] --> B["2 · Khóa hợp đồng<br/>OpenAPI, AsyncAPI, gói đặc tả"]
  B --> C["3 · Đặc tả hành vi<br/>Gherkin aggregate và tính năng"]
  C --> D["4 · Mô hình miền<br/>aggregate, VO, sự kiện, test tầng 1"]
  D --> E["5 · Ứng dụng và hạ tầng<br/>REST, JPA, outbox, test tầng 2–3"]
  E --> F["6 · Ranh giới<br/>Pact, Apicurio, test tầng 4"]
  F --> G["7 · Luồng<br/>kịch bản Lnn, test tầng 5"]
```

Hình là thứ tự công việc, không phải thác nước: bước 2 và 3 có thể đi song song, giao diện (lane FE) chạy song song từ bước 2 nhờ máy chủ giả MSW sinh từ hợp đồng.

| Bước | Việc | Đầu vào | Đầu ra | Lane D04-03 | Cổng |
|---|---|---|---|---|---|
| 1 | Đọc §2–§5 trang bounded context, trang luồng có liên quan | FRS, wiki | Hiểu bất biến, sự kiện, bên liên quan | Mọi lane | — |
| 2 | Dựng hoặc cập nhật gói đặc tả `datahub/spec/PHnn/`, lint hợp đồng, chạy DDL | Hợp đồng nguồn | Lát cắt OpenAPI, `features.json`, `san-sang.md` | SPEC | G1, CI-5 |
| 3 | Viết Gherkin chạy được cho FR, kèm kịch bản `@bo-sung` an toàn | TC D05-02, §7.1 trang bc | `gherkin/F-nn-nnn.feature` | SPEC, QA | G1 |
| 4 | Viết test aggregate rồi viết aggregate | §3 trang bc, BR | Lớp miền trong `internal`, test tầng 1 xanh | BE | CI-3 |
| 5 | Nối REST, JPA, outbox, kiểm toán; chính sách OPA | Lát cắt OpenAPI, DDL | API chạy, Gherkin tầng 3 xanh | BE, DB, SEC | CI-3, CI-4 |
| 6 | Kỳ vọng Pact cho cặp liên quan, đăng ký schema sự kiện | [Kiểm thử hợp đồng](../03-hop-dong/04-kiem-thu-hop-dong.md) | Pact xanh, `can-i-deploy` | BE, INT | CI-5 |
| 7 | Kịch bản luồng trên môi trường TEST | §6 trang luồng | E2E xanh | QA, INT | RG-1, RG-2 |

: Bảy bước của một tính năng, lane và cổng

## 2. Cấu trúc module theo DDD

Mỗi bounded context là một module Spring Modulith (D04-01 CC-MOD-01…05). Bên trong, mã chia theo vai trò DDD:

```text
vn.datahub.{du}.{module}
├── api/            # giao diện công khai cho module khác trong DU (interface, DTO record)
├── events/         # sự kiện công khai giữa module (record), khớp EVT nếu ra ngoài DU
└── internal/
    ├── domain/     # aggregate, entity, value object, sự kiện miền, lỗi nghiệp vụ mang mã BR; không phụ thuộc Spring Web
    ├── application/# dịch vụ ứng dụng: một lệnh = một giao dịch = một aggregate; kiểm quyền, idempotency
    ├── web/        # controller sinh từ OpenAPI, ánh xạ DTO <-> lệnh, lỗi RFC 9457
    ├── persistence/# repository, ánh xạ JPA, RLS SET LOCAL tenant (CC-TX-02)
    └── messaging/  # ghi outbox, consumer sự kiện có inbox chống trùng
```

**Ba luật kiểm bằng ArchUnit** (gợi ý bổ sung vào CC-MOD-05): `domain` không phụ thuộc `web`, `persistence`, `messaging`; `web` không gọi `persistence` trực tiếp; module khác chỉ thấy `api` và `events`.

Luồng Camel (PH-04, PH-05, PH-14 trên `dh-runtime`) theo D04-01 CC-CAMEL-01…14; mô hình miền của chúng nằm ở control plane `dh-integration`, còn runtime chỉ thực thi.

## 3. Khi nào cần sửa thiết kế trước

Dừng viết mã và mở PR sửa tài liệu gốc (rồi wiki) khi:

1. Một lệnh cần đổi hai aggregate trong một giao dịch (thiếu sự kiện miền hoặc saga).
2. Cần gọi đồng bộ một bounded context mà bản đồ ngữ cảnh không có cạnh đó.
3. Cần thêm trường vào sự kiện công bố hoặc đổi nghĩa trường (PR `contract-change`).
4. Gherkin không viết được vì FRS, hợp đồng, DDL, D02-08 nói khác nhau: ghi quyết định `SS-nn-nn` ở `san-sang.md` theo thứ tự ưu tiên của K-GOI-DAC-TA §4 (D02-08 cho quyền, DDL cho dữ liệu, FRS cho nghiệp vụ, TC cho chi tiết).

## 4. Phase và bounded context

| Phase | Bounded context | Luồng nên chạy được ở cuối phase |
|---|---|---|
| PD1 | PH-12, PH-20 và nhân dùng chung | [L01](../02-luong/L01-khoi-tao-tenant.md) |
| PD2 | PH-01, 02, 03, 04, 05, 13 | [L02](../02-luong/L02-ket-nap-httt.md), [L03](../02-luong/L03-cong-bo-va-dang-ky-api.md), [L04](../02-luong/L04-tra-cuu-dong-bo-qua-cong.md), [L06](../02-luong/L06-thiet-ke-phat-hanh-luong.md) |
| PD3 | PH-07, 10, 14, 18 | [L05](../02-luong/L05-tra-cuu-csdl-quoc-gia.md), [L07](../02-luong/L07-phat-nhan-su-kien.md), [L08](../02-luong/L08-dong-bo-danh-muc.md), [L11](../02-luong/L11-xu-ly-ban-tin-loi.md), bắt đầu [L13](../02-luong/L13-di-tru-he-cu.md) |
| PD4 | PH-09, 11, 15, 19 | [L10](../02-luong/L10-thanh-toan-doi-soat.md), [L12](../02-luong/L12-yeu-cau-chu-the-du-lieu.md) |
| PD5 | PH-06, 08, 16, 17 | [L09](../02-luong/L09-du-lieu-chu-va-chat-luong.md), [L14](../02-luong/L14-bao-cao-chi-tieu.md) |

: Phase của D04-03 và luồng đích

Bảng cho thấy luồng là thước đo xong của một phase: phase PD2 xong khi bốn luồng của nó chạy E2E, không chỉ khi các FR riêng lẻ xanh.
